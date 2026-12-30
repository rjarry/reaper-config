"""
Reader for the ProjectData file of Logic Pro X bundles (.logicx).

Offsets come from the format description of the LogicProFormatWriter project
(MIT license, https://github.com/jonkubis/LogicProFormatWriter).
"""

from collections.abc import Iterator
from typing import NamedTuple

MAGIC = b"\x23\x47\xc0\xab"
REGION_ORIGIN = 34560
EVENT_ORIGIN = 38400
END = 0x3FFFFFFF


class Record(NamedTuple):
    tag: str
    cls: int
    idx: int
    ordinal: int
    slot: int
    link2: int
    payload: bytes


def u16(b: bytes, o: int) -> int:
    return int.from_bytes(b[o : o + 2], "little")


def u32(b: bytes, o: int) -> int:
    return int.from_bytes(b[o : o + 4], "little")


def s8(b: bytes, o: int) -> int:
    return int.from_bytes(b[o : o + 1], "little", signed=True)


def s32(b: bytes, o: int) -> int:
    return int.from_bytes(b[o : o + 4], "little", signed=True)


def pstr(b: bytes, o: int) -> str:
    return b[o + 2 : o + 2 + u16(b, o)].decode("utf-8", "replace")


def parse(data: bytes) -> list[Record]:
    if data[:4] != MAGIC or u32(data, 0x10) != len(data) - 24:
        raise ValueError("not a Logic Pro X ProjectData file")
    records = []
    off = 24
    while off < len(data):
        end = off + 36 + u32(data, off + 0x1C)
        if end > len(data):
            raise ValueError(f"truncated record at {off:#x}")
        records.append(
            Record(
                data[off : off + 4][::-1].decode("latin-1"),
                u16(data, off + 6),
                u32(data, off + 8),
                u32(data, off + 0x0C),
                u16(data, off + 0x12),
                u16(data, off + 0x14),
                data[off + 36 : end],
            )
        )
        off = end
    return records


def events(payload: bytes) -> Iterator[bytes]:
    """
    Split an event list. An event is one 16 bytes word followed by all words
    that have the top bit of their byte 7 set.
    """
    start = 0
    while start + 16 <= len(payload) and u32(payload, start + 4) != END:
        end = start + 16
        while end + 16 <= len(payload) and payload[end + 7] & 0x80:
            end += 16
        yield payload[start:end]
        start = end
