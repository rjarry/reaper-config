"""
Translate the documentData file of .logic songs (Logic 7 to 9) into the records
of Logic Pro X.

These files are a dump of the memory of Logic, in the byte order of the computer
that saved them. They start with a directory: tables of pointers to all objects
of the song. Memory that no table points to belongs to the undo history. The
objects hold the same data as the records of Logic Pro X.
"""

import struct
from itertools import pairwise
from typing import Any, NamedTuple

from .projectdata import END, Record

BYTE_ORDERS = {
    b"\x13\x47\xc0\xab": "<",
    b"\x23\x47\xc0\xab": "<",
    b"\xab\xc0\x47\x13": ">",
}
LOGIC_7 = 0x0590  # file version

SEQUENCE = 814  # size without track rows
ROW = 60
AUDIO_FILE = 0x44A  # size without regions
AUDIO_REGION = 712
STRIPS = range(0x40, 0x4D)  # types of channel strips
DRIVERS = (1, 9)
SEND = 0  # type of the chunks that follow a channel strip
MIXER = 0x240000
ARRANGE = 1

# Tables of the directory
METER = 1
TEMPO = 3
AUDIO_FILES = 11
MIXERS = 14
OBJECTS = 20
MARKERS = 22
SEQUENCES = 23
TEXTS = 32
TABLES = 33


class Sequence(NamedTuple):
    name: bytes
    color: int
    length: int
    start: int  # of the song from its first bar, only set in the arrangement
    rows: list[tuple[int, int]]  # type, mixer object
    words: list[bytes]  # events


class Legacy:
    directory = 0xE84

    def __init__(self, data: bytes):
        self.data = data
        if data[:4] not in BYTE_ORDERS:
            raise ValueError("not a Logic song")
        self.order = BYTE_ORDERS[data[:4]]
        self.version = self.get("H", 4)
        self.wide = self.version == LOGIC_7  # later ones have 8 bit names
        self.records: list[Record] = []
        self.tracks: list[int] = []  # mixer objects of the arrangement
        self.base = self.get("I", 0x0C)  # memory address of the file
        starts = [self.pointer(self.directory + 4 * i) for i in range(TABLES + 1)]
        self.start = starts[-1]  # of the objects, a pointer there is null
        if starts != sorted(starts) or self.start > len(data):
            raise ValueError("invalid directory")
        self.tables = list(pairwise(starts))

    def fields(self, fmt: str, offset: int) -> tuple[Any, ...]:
        return struct.unpack_from(self.order + fmt, self.data, offset)

    def get(self, fmt: str, offset: int) -> Any:
        return self.fields(fmt, offset)[0]

    def pointer(self, offset: int) -> int:
        """
        Read a pointer and return it as a file offset.
        """
        return (self.get("I", offset) - self.base) & 0xFFFFFFFF

    def table(self, index: int) -> dict[int, int]:
        """
        Return the offsets of the objects of a table, by number.
        """
        first, end = self.tables[index]
        pointers = (self.pointer(offset) for offset in range(first, end, 4))
        return {
            i: offset
            for i, offset in enumerate(pointers)
            if self.start < offset < len(self.data)
        }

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

    def events(self, offset: int) -> list[bytes]:
        """
        Return the words of an event list in little endian.
        """
        words: list[bytes] = []
        while not words or int.from_bytes(words[-1][4:8], "little") != END:
            word = self.data[offset : offset + 16]
            if len(word) < 16:
                raise ValueError("truncated event list")
            if self.order == ">":
                word = word[7::-1] + word[:7:-1]
            words.append(word)
            offset += 16
        return words

    def sequence(self, offset: int) -> Sequence:
        """
        Read a sequence: a struct, optional text settings, one row per track and
        a list of events.
        """
        size = self.get("H", offset)
        rows, text = divmod(size - SEQUENCE, ROW)
        if text:
            rows = (size - SEQUENCE - self.get("H", offset + SEQUENCE)) // ROW
        end = offset + size
        return Sequence(
            self.name(offset + 0x10, self.wide),
            self.get("H", offset + 0x220) >> 8,
            self.get("I", offset + (0x250 if self.wide else 0x254)),
            self.get("i", offset + (0x2F4 if self.wide else 0x2F8)),
            [
                (self.data[row], self.get("I", row + 8))
                for row in range(end - ROW * rows, end, ROW)
            ],
            self.events(end),
        )

    def add_sequence(self, cls: int, number: int, seq: Sequence):
        name = seq.name
        payload = bytes(0x10) + struct.pack("<H", len(name)) + name
        # The first colors are the ones of the second row in Logic Pro X, in
        # reverse order. Zero is the default color.
        color = seq.color
        if 1 <= color <= 24:
            color = 49 - color
        elif color != 127:
            color = 0
        payload += bytes(len(name) % 2 + 9) + bytes([color]) + bytes(0x3C - 10)
        payload += struct.pack("<I160xi", seq.length, seq.start)
        idx = number << 18
        self.add("MSeq", idx, payload, cls)
        for row in seq.rows:
            self.add("Trak", idx, struct.pack("<B7xI8x", *row), cls)
        self.add("EvSq", idx, b"".join(seq.words), cls)

    def translate_sequences(self):
        self.add_sequence(1, 0, self.sequence(self.table(METER)[0]))
        self.add_sequence(3, 0, self.sequence(self.table(TEMPO)[0]))
        if 1 in self.table(MARKERS):
            self.add_sequence(0x16, 1, self.sequence(self.table(MARKERS)[1]))
        for number, offset in self.table(SEQUENCES).items():
            seq = self.sequence(offset)
            self.add_sequence(0x17, number, seq)
            if number == ARRANGE:
                self.tracks = [obj // 4 for _, obj in seq.rows]

    def add_audio_file(self, index: int, name: str, rate: int):
        wide = name.encode("utf-16-le")
        payload = bytes(8) + struct.pack("<H", len(wide) // 2) + wide
        payload += b"EVAW" + bytes(0x10) + struct.pack("<I", rate)
        self.add("AuFl", index << 18, payload)

    def add_audio_region(
        self,
        index: int,
        number: int,
        start: int,
        length: int,
        name: bytes,
        anchor: int = 0,
    ):
        head = struct.pack("<6xI12xI4xI40xH", start, length, anchor, len(name))
        payload = head + name
        self.add("AuRg", index << 18, payload, ordinal=number << 16)

    def add_object(self, number: int, name: bytes, strip: int, audio: bool):
        """
        Add a mixer object. The strip is a rank in all strips sorted by type.
        """
        payload = bytes(0x9E) + struct.pack("<H", len(name)) + name
        payload += bytes(len(name) % 2) + struct.pack("<H3x?", strip, audio)
        self.add("Envi", 4 * number << 16, payload)

    def add_text(self, number: int, text: bytes):
        self.add("TxSq", 4 * number << 16, bytes(0x62) + text)

    def translate_audio(self):
        for index, offset in self.table(AUDIO_FILES).items():
            offset += 8
            block = offset + 0x3D0
            name = self.name(offset + 8, True).decode()
            if not name:
                raw = self.data[offset + 0x212 : offset + 0x252].split(b"\0")[0]
                name = raw.decode("mac-roman")
            self.add_audio_file(index, name, self.get("I", block + 0x14))
            for k in range(self.get("I", block + 0x34)):
                region = offset + AUDIO_FILE + k * AUDIO_REGION
                self.add_audio_region(
                    index,
                    k,
                    self.get("I", region + 6),
                    self.get("I", region + 0x16),
                    self.name(region + 0x4A, self.wide),
                )

    def mixer_object(self, offset: int) -> tuple[bytes, int, int]:
        """
        Return the name, strip number and audio driver of a mixer object.
        """
        name = self.name(offset + 0x9E, self.wide)
        name = name or self.name(offset + 0x75, False)
        return name, self.get("H", offset + 0x29E), self.data[offset + 0x2A3]

    def translate_mixer(self):
        """
        There is one set of strips per audio driver, all tracks use the same.
        """
        objects = {i: self.mixer_object(o) for i, o in self.table(OBJECTS).items()}
        used = [objects[i][2] for i in self.tracks if i in objects]
        driver = next((d for d in used if d in DRIVERS), None)
        for number, (name, strip, kind) in objects.items():
            self.add_object(number, name, strip, kind == driver)
        if driver is not None:
            self.translate_strips(self.table(MIXERS)[8 + driver])

    def strips(self, offset: int) -> dict[tuple[int, int], list[tuple[int, int]]]:
        """
        Read a set of channel strips. Each one is followed by its plugins.
        """
        found: dict[tuple[int, int], list[tuple[int, int]]] = {}
        while offset + 12 <= len(self.data):
            size, kind, number, _, magic = struct.unpack_from(
                self.order + "IHHHH", self.data, offset
            )
            if (
                magic not in (0x1234, 0x1235)
                or kind > STRIPS[-1]
                or (kind, number) in found
            ):
                break
            if kind in STRIPS:
                chunks = found[kind, number] = []
            chunks.append((offset, size))
            offset += size
        return found

    def translate_strips(self, offset: int):
        while self.get("H", offset + 4) not in STRIPS:
            offset += self.get("I", offset)  # settings of the driver
        mixer = self.strips(offset)
        for i, chunks in enumerate(mixer.values()):
            for offset, size in chunks:
                chunk = bytearray(self.data[offset : offset + size])
                chunk[4:8] = struct.pack("<2H", *self.fields("2H", offset + 4))
                if offset == chunks[0][0]:
                    volume = self.get("I", offset + 0x74)
                    chunk[0x74:0x78] = struct.pack("<I", volume)
                    routing = self.fields("2H", offset + 0x5C)
                    chunk[0x5C:0x60] = struct.pack("<2H", *routing)
                    self.add("AuCO", MIXER, chunk, ordinal=i << 16)
                elif self.get("H", offset + 4) == SEND:
                    level = self.get("I", offset + 0x18)
                    bus = self.get("H", offset + 0x14)
                    chunk[0x14:0x1C] = struct.pack("<HxxI", bus, level)
                    self.add("AuCU", MIXER, chunk, ordinal=i << 16)
                elif self.get("H", offset + 4) in (1, 2):
                    if self.order == ">":
                        chunk[0x84:0x88] = chunk[0x84:0x88][::-1]
                    self.add("AuCU", MIXER, chunk, ordinal=i << 16)

    def translate_texts(self):
        for number, offset in self.table(TEXTS).items():
            self.add_text(number, self.data[offset + 0x62 :].split(b"\0", 1)[0])

    def translate(self) -> list[Record]:
        self.translate_sequences()
        self.translate_audio()
        self.translate_mixer()
        self.translate_texts()
        return self.records


def parse(data: bytes) -> list[Record]:
    return Legacy(data).translate()
