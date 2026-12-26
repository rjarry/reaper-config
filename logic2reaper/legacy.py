"""
Translate the documentData file of .logic songs (Logic 7 to 9) into the records
of Logic Pro X.

These files are a plain dump of C structs, in the byte order of the computer
that saved them. The structs have no type: they are recognised by their size
field and by constant values. They hold the same data as the records of
Logic Pro X.
"""

import re
import struct
from collections import Counter, defaultdict
from collections.abc import Iterator
from typing import Any

from .projectdata import END, REGION_ORIGIN, Record

BYTE_ORDERS = {b"\x23\x47\xc0\xab": "<", b"\xab\xc0\x47\x13": ">"}
UTF16_NAMES = 0x0590  # file version, later ones have 8 bit names

SEQUENCE = 814  # size without track rows
ROW = 60
AUDIO_FILE = 0x44A  # size without regions
AUDIO_REGION = 712
MIXER = 0x240000
ARRANGE = 1

# offset, end of the header and rows, number of rows, words of the events
Sequence = tuple[int, int, int, list[bytes]]
# parent sequence, track, position
Regions = defaultdict[tuple[int, int, int], list[Sequence]]


class Legacy:
    def __init__(self, data: bytes):
        self.data = data
        if data[:4] not in BYTE_ORDERS:
            raise ValueError("not a Logic song")
        self.order = BYTE_ORDERS[data[:4]]
        self.version = self.get("H", 4)
        self.records: list[Record] = []

    def fields(self, fmt: str, offset: int) -> tuple[Any, ...]:
        return struct.unpack_from(self.order + fmt, self.data, offset)

    def get(self, fmt: str, offset: int) -> Any:
        return self.fields(fmt, offset)[0]

    def name(self, offset: int, wide: bool) -> bytes:
        if wide:
            size = 2 * self.get("H", offset)
            raw = self.data[offset + 2 : offset + 2 + min(size, 0x200)]
            codec = "utf-16-le" if self.order == "<" else "utf-16-be"
            text = raw.decode(codec, "replace")
        else:
            raw = self.data[offset : offset + 0x100].split(b"\0")[0]
            text = raw.decode("utf-8", "replace")
        return text.split("\0")[0].strip().encode()

    def add(
        self,
        tag: str,
        idx: int,
        payload: bytes | bytearray,
        cls: int = 0x17,
        ordinal: int = 0,
        slot: int = 0,
    ):
        self.records.append(Record(tag, cls, idx, ordinal, slot, 0, bytes(payload)))

    def events(self, offset: int) -> tuple[list[bytes], int] | None:
        """
        Return the words of an event list in little endian and the offset of its
        end, or None if there is no valid list.
        """
        words = []
        while offset + 16 <= len(self.data):
            word = self.data[offset : offset + 16]
            if self.order == ">":
                word = word[7::-1] + word[:7:-1]
            offset += 16
            pos = int.from_bytes(word[4:8], "little")
            words.append(word)
            if pos == END:
                return words, offset
            if not pos & 0x80000000 and pos > 0x4000000:
                return None
            if pos & 0x80000000 and len(words) == 1:
                return None
        return None

    def sequences(self) -> list[Sequence]:
        """
        Find the sequences: a struct, optional text settings, one row per track
        and a list of events.
        """
        if self.order == "<":
            pattern = re.compile(rb"(?=.[\x03-\x7f][\0-\x7f]\0{13})", re.S)
        else:
            pattern = re.compile(rb"(?=[\x03-\x7f].\0[\0-\x7f]\0{12})", re.S)
        found = []
        offset = 0
        while m := pattern.search(self.data, offset):
            offset = m.start()
            size = self.get("H", offset)
            rows, text = divmod(size - SEQUENCE, ROW)
            valid = rows >= 0 and offset + size + 16 <= len(self.data)
            if valid and text:
                text = self.get("H", offset + SEQUENCE)
                rows, rest = divmod(size - SEQUENCE - text, ROW)
                valid = text >= 40 and rows >= 0 and rest == 0
            events = self.events(offset + size) if valid else None
            if events is None:
                offset += 1
                continue
            found.append((offset, offset + size, rows, events[0]))
            offset = events[1]
        return found

    def add_sequence(self, cls: int, number: int, seq: Sequence):
        offset, end, rows, words = seq
        name = self.name(offset + 0x10, self.version == UTF16_NAMES)
        payload = bytes(0x10) + struct.pack("<H", len(name)) + name
        # The first colors are the ones of the second row in Logic Pro X, in
        # reverse order. Zero is the default color.
        color = self.get("H", offset + 0x220) >> 8
        if 1 <= color <= 24:
            color = 49 - color
        elif color != 127:
            color = 0
        payload += bytes(len(name) % 2 + 9) + bytes([color]) + bytes(0x3C - 10)
        payload += struct.pack("<I", self.get("I", offset + 0x254))
        idx = number << 18
        self.add("MSeq", idx, payload, cls)
        for row in range(end - ROW * rows, end, ROW):
            slot = self.get("I", row + 8)
            self.add("Trak", idx, struct.pack("<B7xI8x", self.data[row], slot), cls)
        self.add("EvSq", idx, b"".join(words), cls)

    def translate_sequences(self):
        found = self.sequences()
        regions: Regions = defaultdict(list)
        arrange: Sequence | None = None
        tempo: Sequence | None = None
        meter: Sequence | None = None
        markers: Sequence | None = None
        for seq in found:
            offset, _, rows, words = seq
            parent = self.get("I", offset + 0x2F0)
            row = self.get("h", offset + 0x2EC)
            pos = self.get("i", offset + 0x2F8)
            status = words[0][0]
            is_list = rows and status in (0x20, 0x24, 0xF1)
            if parent == 4 * ARRANGE and row == -1 and is_list:
                # the last one is in use, others belong to the undo history
                arrange = seq
            elif parent:
                regions[parent // 4, -row, pos].append(seq)
            elif status == 0x60:
                tempo = tempo or seq
            elif status in (0x30, 0x32):
                meter = meter or seq
            elif status == 0x12:
                markers = markers or seq
        if arrange is None or tempo is None or meter is None:
            raise ValueError("arrange, tempo or signature list not found")
        self.add_sequence(3, 0, tempo)
        self.add_sequence(1, 0, meter)
        if markers:
            self.add_sequence(0x16, 1, markers)
        shift = self.start_shift(arrange, regions)
        self.add_children(ARRANGE, arrange, regions, shift, set())

    def placements(self, words: list[bytes]) -> Iterator[tuple[int, int, int]]:
        """
        Yield the position, track and number of all placed sequences.
        """
        for i, word in enumerate(words[:-2]):
            if word[0] == 0x20 and not word[7] & 0x80:
                pos = int.from_bytes(word[4:8], "little", signed=True)
                track = int.from_bytes(words[i + 1][4:6], "little")
                child = int.from_bytes(words[i + 2][:4], "little") // 4
                yield pos - REGION_ORIGIN, track, child

    def start_shift(self, arrange: Sequence, regions: Regions) -> int:
        """
        Sequences store their position relative to the start of the song and
        placements store it relative to the first bar. Find the difference that
        fits most sequences.
        """
        votes: Counter[int] = Counter()
        starts = defaultdict(set)
        for number, track, pos in regions:
            if number == ARRANGE:
                starts[track].add(pos)
        for pos, track, _ in self.placements(arrange[3]):
            votes.update(start - pos for start in starts[track])
        return max(votes, key=lambda v: (votes[v], -abs(v)), default=0)

    def add_children(
        self, number: int, seq: Sequence, regions: Regions, shift: int, done: set[int]
    ):
        done.add(number)
        self.add_sequence(0x17, number, seq)
        for pos, track, child in self.placements(seq[3]):
            matches = regions[number, track, pos + shift]
            if matches and child not in done:
                self.add_children(child, matches.pop(), regions, shift, done)

    def audio_files(self) -> dict[int, int]:
        """
        Find the audio files that are in use. Each file is stored with the index
        of the next one in the list. The indexes themselves are not stored, but
        file identifiers grow along the list. Older copies come from the undo
        history: use the longest list without gaps, starting from the end.
        """
        files = {}
        used = []
        for m in re.finditer(b"LFUA" if self.order == "<" else b"AUFL", self.data):
            offset = m.start() - 0x208
            if offset < 8 or offset + AUDIO_FILE > len(self.data):
                continue
            size = AUDIO_FILE + 8 + AUDIO_REGION * self.get("I", offset + 0x404)
            if self.get("I", offset - 4) == size:
                files[offset] = self.get("h", offset - 6) // 4
        links: dict[int, int] = {}
        for offset, following in reversed(files.items()):
            if links.setdefault(following, offset) == offset and -1 in links:
                missing = set(range(len(links))) - links.keys()
                if len(missing) == 1:
                    first = missing.pop()
                    used = list(links.values())
        for sign in (-1, 1):  # some identifiers are not unique
            found = {}
            index = first if used else -1
            for offset in sorted(
                used, key=lambda o: (self.get("I", o + 0x408), sign * o)
            ):
                found[index] = offset
                index = files[offset]
            if index == -1 and len(found) == len(used):
                return found
        return {}

    def translate_audio(self):
        for index, offset in self.audio_files().items():
            block = offset + 0x3D0
            name = self.name(offset + 8, True).decode()
            if not name:
                raw = self.data[offset + 0x212 : offset + 0x252].split(b"\0")[0]
                name = raw.decode("mac-roman")
            wide = name.encode("utf-16-le")
            payload = bytes(8) + struct.pack("<H", len(wide) // 2) + wide
            payload += b"EVAW" + bytes(0x10)
            payload += struct.pack("<I", self.get("I", block + 0x14))
            self.add("AuFl", index << 18, payload)
            for k in range(self.get("I", block + 0x34)):
                region = offset + AUDIO_FILE + k * AUDIO_REGION
                title = self.name(region + 0x4A, self.version == UTF16_NAMES)
                payload = struct.pack(
                    "<6xI12xI48xH",
                    self.get("I", region + 6),
                    self.get("I", region + 0x16),
                    len(title),
                )
                self.add("AuRg", index << 18, payload + title, ordinal=k << 16)

    def translate_objects(self):
        """
        Mixer objects of the environment.
        """
        for m in re.finditer(rb"(?=..[\0\x40]{2}\0{12}.{100}\x20)", self.data, re.S):
            offset = m.start()
            size, inner = self.get("H", offset), self.get("H", offset + 0x72)
            if size < 0x2A4 or size > 0x2000 or not 0 <= size - inner <= 16:
                continue
            name = self.name(offset + 0x9E, self.version == UTF16_NAMES)
            name = name or self.name(offset + 0x75, False)
            payload = bytes(0x9E) + struct.pack("<H", len(name)) + name
            payload += bytes(len(name) % 2)
            payload += struct.pack("<H", self.get("H", offset + 0x29E))
            payload += self.data[offset + 0x2A0 : offset + 0x2A4]
            self.add("Envi", self.get("I", offset + 0x10) << 16, payload)

    def strips(self, offset: int) -> dict[tuple[int, int], list[tuple[int, int]]]:
        """
        Read a set of channel strips. Each one is followed by its plugins.
        """
        found: dict[tuple[int, int], list[tuple[int, int]]] = {}
        while offset + 12 <= len(self.data):
            size, kind, number, _, magic = struct.unpack_from(
                self.order + "IHHHH", self.data, offset
            )
            if magic not in (0x1234, 0x1235) or kind > 0x4C or (kind, number) in found:
                break
            if kind >= 0x40:
                chunks = found[kind, number] = []
            chunks.append((offset, size))
            offset += size
        return found

    def translate_mixer(self):
        """
        There is one set of strips per audio driver, and some in the undo
        history. The largest one is used.
        """
        start = struct.pack(self.order + "H", 0)
        magic = rb"(?:\x34\x12|\x35\x12)" if self.order == "<" else rb"\x12[\x34\x35]"
        kind = rb"[\x40-\x4c]\0" if self.order == "<" else rb"\0[\x40-\x4c]"
        pattern = re.compile(
            rb"(?=.{4}" + kind + start + rb".{2}" + magic + rb")", re.S
        )
        mixer: dict[tuple[int, int], list[tuple[int, int]]] = {}
        end = 0
        for m in pattern.finditer(self.data):
            if m.start() < end:
                continue
            found = self.strips(m.start())
            end = sum(list(found.values())[-1][-1]) if found else 0
            if len(found) > len(mixer):
                mixer = found
        if not mixer:
            raise ValueError("mixer not found")
        for i, chunks in enumerate(mixer.values()):
            for offset, size in chunks:
                chunk = bytearray(self.data[offset : offset + size])
                chunk[4:8] = struct.pack("<2H", *self.fields("2H", offset + 4))
                if offset == chunks[0][0]:
                    chunk[0x74:0x78] = struct.pack("<I", self.get("I", offset + 0x74))
                    self.add("AuCO", MIXER, chunk, ordinal=i << 16)
                elif self.get("H", offset + 4) in (1, 2):
                    if self.order == ">":
                        chunk[0x84:0x88] = chunk[0x84:0x88][::-1]
                    self.add("AuCU", MIXER, chunk, ordinal=i << 16)

    def translate_texts(self):
        for i, m in enumerate(re.finditer(rb"\{\\rtf[^\0]*", self.data), 1):
            self.add("TxSq", 4 * i << 16, bytes(0x62) + m[0])


def parse(data: bytes) -> list[Record]:
    song = Legacy(data)
    song.translate_sequences()
    song.translate_audio()
    song.translate_objects()
    song.translate_mixer()
    song.translate_texts()
    return song.records
