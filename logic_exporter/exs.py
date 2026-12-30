"""
Reader for EXS24 sampler instruments (.exs).

Offsets come from the ConvertWithMoss project (LGPL v3,
https://github.com/git-moss/ConvertWithMoss).
"""

import struct
from dataclasses import dataclass, field

MAGICS = (b"TBOS", b"SOBT", b"SOBJ", b"JBOS")
HEADER = 84
ZONE, GROUP, SAMPLE, PARAMETERS = 1, 2, 3, 4

# parameters
POLYPHONY = 0x05
VOLUME = 0x07
BEND_UP = 0x03
BEND_DOWN = 0x04
COARSE_TUNE = 0x0E
FINE_TUNE = 0x0F
TRANSPOSE = 0x2D
SUSTAIN = 0x51
ATTACK = 0x52
DECAY = 0x54
RELEASE = 0x55
HOLD = 0x58
VELOCITY = 0x5A
RANDOM_PITCH = 0x62

# Conditions of the groups
ROUND_ROBIN = 2
CONTROLLER = 3


@dataclass
class Zone:
    one_shot: bool
    pitch: bool  # False: same pitch on all keys
    reverse: bool
    key: int
    tune: int  # cents
    pan: int
    volume: int  # dB
    keys: tuple[int, int]
    velocities: tuple[int, int]
    start: int  # frames, the ends are excluded
    end: int
    loop: tuple[int, int] | None  # None if not looped
    crossfade: int  # ms
    group: int  # -1 if none
    sample: int


@dataclass
class Group:
    name: str
    volume: int  # dB
    pan: int
    polyphony: int  # 0 if not limited
    exclusive: int  # 0 if none
    velocities: tuple[int, int]
    decay: int  # ms, offsets to the envelope of the instrument
    sustain: int  # %
    release: int  # ms
    release_trigger: bool
    conditions: set[int]  # to play the group: ROUND_ROBIN, CONTROLLER
    controller: tuple[int, int, int]  # number, lowest and highest value
    previous: int  # group that plays before in the round robin, -1 for the first


@dataclass
class Sample:
    name: str
    folder: str
    frames: int


@dataclass
class Instrument:
    zones: list[Zone] = field(default_factory=list)
    groups: list[Group] = field(default_factory=list)
    samples: list[Sample] = field(default_factory=list)
    params: dict[int, int] = field(default_factory=dict)


def text(raw: bytes) -> str:
    return raw.split(b"\0")[0].decode("utf-8", "replace")


def zone(b: bytes, order: str) -> Zone:
    flags, key, fine, pan, volume = struct.unpack_from("<BBbbb", b)
    start, end, loop_start, loop_end, crossfade = struct.unpack_from(
        order + "5I", b, 12
    )
    coarse = struct.unpack_from("b", b, 80)[0]
    group, sample = struct.unpack_from(order + "2i", b, 88)
    return Zone(
        one_shot=bool(flags & 1),
        pitch=not flags & 2,
        reverse=bool(flags & 4),
        key=key,
        tune=100 * coarse + fine,
        pan=pan,
        volume=volume,
        keys=(b[6], b[7]),
        velocities=(b[9], b[10]) if flags & 8 else (0, 127),
        start=start,
        end=end,
        loop=(loop_start, loop_end) if b[33] & 1 else None,
        crossfade=crossfade,
        group=group,
        sample=sample,
    )


def group(name: str, b: bytes, order: str) -> Group:
    volume, pan, polyphony, flags, exclusive = struct.unpack_from("<bbBBB", b)
    if not flags & 1 and exclusive & 1:
        # The first bit of the flags is always set. Old files have these two
        # bytes in reverse order.
        exclusive = flags
    decay, sustain, release = struct.unpack_from(order + "3i", b, 60)
    b = b.ljust(96, b"\0")
    return Group(
        name=name,
        volume=volume,
        pan=pan,
        polyphony=polyphony,
        exclusive=exclusive,
        velocities=(b[5], b[6]),
        decay=decay,
        sustain=sustain,
        release=release,
        release_trigger=bool(b[73]),
        conditions={b[84], b[92]} - {0},
        controller=(b[85], b[86], b[87]),
        previous=struct.unpack_from(order + "i", b, 80)[0],
    )


def sample(name: str, b: bytes, order: str) -> Sample:
    return Sample(
        name=text(b[336:592]) or name,
        folder=text(b[80:336]),
        frames=struct.unpack_from(order + "I", b, 4)[0],
    )


def parameters(b: bytes, order: str) -> dict[int, int]:
    count = struct.unpack_from(order + "I", b)[0]
    values = struct.unpack_from(f"{order}{count}h", b, 4 + count)
    return {key: value for key, value in zip(b[4 : 4 + count], values) if key}


def plugin_settings(data: bytes) -> tuple[str, dict[int, int]]:
    """
    Return the name of the instrument used by the EXS24 plugin of a song and its
    parameters. They replace the ones of the instrument.
    """
    order = "<"
    start = data.find(b"PMAS1MAS")
    if start < 0:
        order = ">"
        start = data.find(b"SAMPSAM1")
        if start < 0:
            raise ValueError("EXS24 settings not found")
    start += 8
    params = {}
    for offset in range(start + 64, len(data) - 7, 8):
        key, value = struct.unpack_from(order + "2i", data, offset)
        if not 0 < key < 256:
            break
        params[key] = value
    name = text(data[start : start + 64])
    if name and not name.lower().endswith(".exs"):
        name += ".exs"  # older versions do not store it
    return name, params


def parse(data: bytes) -> Instrument:
    if len(data) < HEADER or data[16:20] not in MAGICS:
        raise ValueError("not an EXS24 instrument")
    order = ">" if data[0] == 0 else "<"
    instrument = Instrument()
    offset = 0
    while offset < len(data):
        if offset + HEADER > len(data):
            raise ValueError(f"truncated block at {offset:#x}")
        # some files have the top bit set in the size of all blocks
        size = struct.unpack_from(order + "I", data, offset + 4)[0] & ~0x8000
        kind = data[offset + 3] & 0x0F
        name = text(data[offset + 20 : offset + HEADER])
        offset += HEADER
        block = data[offset : offset + size]
        if len(block) != size:
            raise ValueError(f"truncated block at {offset:#x}")
        offset += size
        if kind == ZONE:
            instrument.zones.append(zone(block, order))
        elif kind == GROUP:
            instrument.groups.append(group(name, block, order))
        elif kind == SAMPLE:
            instrument.samples.append(sample(name, block, order))
        elif kind == PARAMETERS:
            instrument.params = parameters(block, order)
    return instrument
