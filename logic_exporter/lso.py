"""
Translate .lso songs (Logic 5 and 6) into the records of Logic Pro X.

This is an older version of the format of .logic songs, with smaller structs.
Event words have 6 bytes: a 32 bits and a 16 bits number, instead of 16 bytes.
"""

import struct

from .legacy import AUDIO_FILES, METER, TEXTS, Legacy, Sequence
from .projectdata import END, REGION_ORIGIN

ROW = 20
AUDIO_FILE = 570  # size without regions
AUDIO_REGION = 116
LAST = 0x7FFFFF  # position of the last event of a list
METER_EVENTS = {0x10: 0x30, 0x20: 0x32}
ENDLESS = 0x81000000

# An event: a list of (32 bits, 16 bits) words
Event = list[tuple[int, int]]


def word(status: int, position: int, data1: int = 0, data2: int = 0) -> bytes:
    return struct.pack("<B3xI3xBB3x", status, position, data2, data1)


def follow(*values: int) -> bytes:
    """
    A word that belongs to the previous one, from three 32 bits values.
    """
    return struct.pack("<IIII", values[0], 0x88000000 | values[1], 0, values[2])


def signed(value: int, bits: int) -> int:
    value &= (1 << bits) - 1
    return value - (1 << bits) if value >> (bits - 1) else value


class Lso(Legacy):
    directory = 0x760

    def __init__(self, data: bytes):
        self.warnings: list[str] = []
        super().__init__(data)

    def table(self, index: int) -> dict[int, int]:
        return super().table(6 if index == TEXTS else index)

    def mac_name(self, offset: int) -> bytes:
        raw = self.data[offset : offset + 0x100].split(b"\0")[0]
        return raw.decode("mac-roman").strip().encode()

    def raw_events(self, offset: int) -> list[Event]:
        events: list[Event] = []
        while not events or events[-1][0][0] >> 8 != LAST:
            value, extra = self.fields("IH", offset)
            offset += 6
            if value >> 31 and events:
                events[-1].append((value, extra))
            else:
                events.append([(value, extra)])
        return events

    def translate_event(self, event: Event, meter: bool) -> list[bytes]:
        value, extra = event[0]
        status, position = value & 0xFF, value >> 8
        if position == LAST:
            return [word(status, END)]
        if meter:
            status = METER_EVENTS.get(status, status)
        high, low = extra >> 8, extra & 0xFF
        if status >> 4 == 9 and len(event) > 1:
            length = -signed(event[1][0] >> 8, 24)
            return [
                word(status, position, high & 0x7F, low),
                follow(0, 0, length),
            ]
        if status == 0x60 and len(event) > 2:
            tempo = event[2][0], event[2][1]
            if self.order == "<":
                value = tempo[0] & 0xFFFFFF
            else:
                value = (tempo[0] & 0xFF) << 16 | tempo[1]
            return [word(status, position), follow(value, 0, 0)]
        if status in (0x20, 0x24) and len(event) >= 4 and not meter:
            return self.translate_placement(status, position, event)
        if status == 0x12 and len(event) > 2:
            text = -signed(event[2][0], 32)
            return [word(status, position), follow(text, 0, 0)]
        return [word(status, position, high, low)]

    def translate_placement(
        self, status: int, position: int, event: Event
    ) -> list[bytes]:
        flags = event[0][1] & 0x201  # muted, looped
        span, (link, channel) = event[1][0], event[2]
        track, child = -signed(link >> 16, 16), link & 0xFFFF
        length = END if span == ENDLESS else -signed(span >> 8, 24)
        words = [struct.pack("<B3xI4xI", status, position, flags)]
        words += [follow(channel, track, length)]
        settings = event[3][0]
        if status == 0x20:
            words.append(follow(child, 0, 0))
            dynamics = settings >> 16 & 0xFF
            offsets = (settings & 0xFF) | (settings & 0xFF00)
            words.append(follow(dynamics << 8, offsets, 0))
            return words
        fade_in, fade_out = event[4], event[5]
        words.append(struct.pack("<iIII", -1, 0xBC000000, event[3][1], child))
        words.append(follow(0, 0, 0))
        if fade_in[0] >> 16 & 0xFF:
            tick = position - REGION_ORIGIN
            self.warnings.append(f"unknown setting of the region at tick {tick}")
        words.append(struct.pack("<IIII", 0, 0x89000000, fade_out[1], fade_in[1]))
        return words

    def sequence(self, offset: int) -> Sequence:
        size, rows = self.get("H", offset), self.get("H", offset + 0x22)
        end = offset + size
        meter = offset == self.table(METER)[0]
        words: list[bytes] = []
        for event in self.raw_events(end):
            words += self.translate_event(event, meter)
        return Sequence(
            self.mac_name(offset + 0x2D),
            self.get("H", offset + 0x20) >> 8,
            self.get("I", offset + 0x50) >> 8,
            self.get("i", offset + 0xA8) >> 8,
            [
                (self.data[row], self.get("H", row + 6))
                for row in range(end - rows, end, ROW)
            ],
            words,
        )

    def mixer_object(self, offset: int) -> tuple[bytes, int, int]:
        name = self.mac_name(offset + 0x65)
        return name, self.get("H", offset + 0x8E), self.data[offset + 0x93]

    def translate_audio(self):
        for index, offset in self.table(AUDIO_FILES).items():
            name = self.mac_name(offset + 0x1A).decode()
            self.add_audio_file(index, name, self.get("I", offset + 0x1E8))
            for k in range(self.get("I", offset + 0x1F8)):
                region = offset + AUDIO_FILE + k * AUDIO_REGION
                self.add_audio_region(
                    index,
                    k,
                    self.get("I", region + 6),
                    self.get("I", region + 0xE),
                    self.mac_name(region + 0x1F),
                    self.get("I", region + 0x16),
                )

    def translate_texts(self):
        for number, offset in self.table(TEXTS).items():
            text = self.mac_name(offset + 0x12).decode()
            self.add_text(number, text.encode("latin-1", "replace"))
