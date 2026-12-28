"""
Convert Pro Tools 7 sessions (.ptf) into the neutral song model.

The encryption, the tree of blocks and the layout of the clips come from ptformat
(LGPL-2.1-or-later, https://github.com/zamaudio/ptformat). The mixer, the plugins, the
fades and the automation are deduced from the differences between sessions, and from the
audio files that Pro Tools creates for the fades.

The settings of the plugins are the same as the ones of their Audio Unit version. They
are put in the same container so that the converters do not have to know both.
"""

import math
import plistlib
import re
import struct
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

from .song import TICKS, AudioItem, Plugin, Song, Track

MARK = 0x5A
HEADER = struct.Struct(">BHIH")  # mark, version, size, kind

# kinds of blocks
FILES = 0x1004
PLAYLISTS = 0x1015
PLUGINS = 0x1018
PATHS = 0x1022
RATE = 0x1028
CLIPS = 0x100B
FADES = 0x100D
CHANNELS = 0x1054
MIDI = 0x2000
MIXER = 0x2009
TEMPO_MAP = 0x2028
METERS = 0x2029
TEMPO = 0x2055
AUDIO_STRIP, MASTER_STRIP, AUX_STRIP = 0x101D, 0x101E, 0x101F
NAME = 0x102D
INSERTS = 0x101A
EMPTY, INSERT, MULTI_MONO = 0x1036, 0x1030, 0x1031
SETTINGS = 0x1037
OUTPUT = 0x1023
AUTOMATION = 0x1025

# kinds of audio paths
HARDWARE, BUS = 1, 2
NO_PATH = 0xFFFF

CROSSFADE, FADE_OUT, FADE_IN = 1, 2, 3
EQUAL_POWER = 7  # shape of REAPER

EMPTY_MAP = 93  # size of the map without tempo changes
QUARTER = 960000  # ticks
ORIGIN = 10**12  # position of the start of the session in ticks
MUSICAL = 1 << 62  # flag of the positions in ticks

# names expected by the converters
NAMES = {
    "RCompressor": "RCompresso",
    "URS Strip Pro": "Strip Pro",
    "VST UAD Fairchild": "UAD Fairch",
    "VST UAD Pultec-Pro": "UAD Pultec",
    "VST UAD Pultec": "UAD Pultec",
}


@dataclass
class Block:
    kind: int
    data: bytes = field(repr=False)
    own: bytes = b""  # data outside of the children
    children: list["Block"] = field(default_factory=list, repr=False)

    def all(self, kind: int) -> list["Block"]:
        return [b for b in self.children if b.kind == kind]


def u16(b: bytes, o: int) -> int:
    return int.from_bytes(b[o : o + 2], "big")


def u32(b: bytes, o: int) -> int:
    return int.from_bytes(b[o : o + 4], "big")


def s32(b: bytes, o: int) -> int:
    return int.from_bytes(b[o : o + 4], "big", signed=True)


def string(b: bytes, o: int) -> tuple[str, int]:
    """
    Return a string and the offset of its end.
    """
    end = o + 4 + u32(b, o)
    return b[o + 4 : end].decode("mac-roman"), end


def decrypt(data: bytes) -> bytes:
    """
    Combine the data with a key of 256 bytes, except the header.
    """
    if data[:1] != b"\x03" or data[0x12] != 1 or not data[0x11]:
        raise ValueError("only the sessions of Pro Tools 5 to 9 on Mac are supported")
    step = next(i for i in range(256) if i * 53 & 0xFF == data[0x13])
    key = bytes(i * step & 0xFF for i in range(256)) * (len(data) // 256 + 1)
    both = int.from_bytes(data, "big") ^ int.from_bytes(key[: len(data)], "big")
    return data[:20] + both.to_bytes(len(data), "big")[20:]


def parse(data: bytes, start: int = 0) -> tuple[list[Block], bytes]:
    """
    Return the blocks in the data, and the bytes between them.
    """
    blocks = []
    rest = b""
    done = i = start
    while (i := data.find(MARK, i)) >= 0 and i + HEADER.size <= len(data):
        _, version, size, kind = HEADER.unpack_from(data, i)
        end = i + 7 + size
        if version > 0xFF or size < 2 or end > len(data):
            i += 1
            continue
        content = data[i + HEADER.size : end]
        children, own = parse(content)
        blocks.append(Block(kind, content, own, children))
        rest += data[done:i]
        done = i = end
    return blocks, rest + data[done:]


@dataclass
class Clip:
    name: str
    offset: int
    length: int
    file: int
    start: int = 0
    mute: bool = False
    fade_in: tuple[int, tuple[int, float]] = (0, (0, 0.0))
    fade_out: tuple[int, tuple[int, float]] = (0, (0, 0.0))

    def extend(self, before: int, after: int):
        self.start -= before
        self.offset -= before
        self.length += before + after


@dataclass
class Fade:
    kind: int
    before: int  # part of a crossfade which is before the limit of the clips
    length: int
    shape: tuple[int, float]

    @property
    def reverse(self) -> tuple[int, float]:
        """
        The curvature of REAPER goes the other way at the end of an item.
        """
        return self.shape[0], -self.shape[1]


def clip_values(b: bytes) -> tuple[int, int, int]:
    """
    Return the offset, the sync point and the length. The number of bytes of each value
    comes first, then the values.
    """
    sizes = b[4] >> 4, b[3] & 15, b[3] >> 4
    values = []
    pos = 5
    for size in sizes:
        values.append(int.from_bytes(b[pos : pos + size], "little"))
        pos += size
    return values[0], values[1], values[2]


def fade_shape(curve: int, bend: int) -> tuple[int, float]:
    """
    Return the shape and the curvature for REAPER. The gain of Pro Tools is a power of
    the time. REAPER goes from the time to its fourth power, use the one that has the
    same gain in the middle.
    """
    if curve == 1:
        return EQUAL_POWER, 0.0
    power = 1 - bend / 1370 if bend < 0 else 1 / (1 + bend / 1370)
    return 0, max(-1.0, min(1.0, (0.5 - 0.5**power) / 0.4375))


def points(b: bytes) -> list[tuple[int, int]]:
    """
    Return the (sample, value) points of an automation. They are in groups, with a
    distance of 16 bits from the start of the group.
    """
    total = u32(b, 0)
    result: list[tuple[int, int]] = []
    pos = 4
    while len(result) < total:
        count = u32(b, pos)
        start = int.from_bytes(b[pos + 4 : pos + 12], "big")
        pos += 12
        for _ in range(count):
            result.append((start + u16(b, pos), s32(b, pos + 2)))
            pos += 6
    return result


def decibels(value: int) -> float:
    """
    Return the gain for tenths of dB. The lowest position of a fader is -144 dB.
    """
    return 0.0 if value <= -1440 else 10 ** (value / 200)


def pan_law(pan: float) -> float:
    """
    Mono tracks are 2.5 dB lower in the center than on the sides. The pan of REAPER
    only reduces the opposite side.
    """
    return math.cos(math.pi / 4 * (1 - abs(pan))) ** (2.5 / 3.01)


def named_values(b: bytes) -> dict[str, float]:
    """
    Settings of the plugins that give a name to them, with its type as prefix.
    """
    values = {}
    pos = 0
    while pos + 12 <= len(b):
        name = b[pos : pos + 7].split(b"\0")[0].decode("latin-1")
        kind = ">d" if name.startswith("d_") else ">i"
        (values[name[2:]],) = struct.unpack_from(kind, b, pos + 8)
        pos += 8 + struct.calcsize(kind)
    return values


def audio_unit(data: bytes) -> bytes:
    """
    Return the settings like the Audio Unit version of the plugin stores them.
    """
    vendor, product = data[16:20], data[20:24]
    plist: dict = {}
    if vendor == b"ksWV":
        setup = data[data.rfind(b"set") :][:4]
        plist["WavesData"] = bytes(16) + setup + data[data.find(b"<Preset") :]
    elif vendor == b"VSTw":
        plist["data"] = data[0x40:]
        plist["program_num"] = int.from_bytes(data[0x44:0x48], "little")
        plist["subtype"] = int.from_bytes(product, "big")
    elif data[28:32] == b"elck":
        plist["values"] = named_values(data[0x44:])
        if vendor == b"Uniq":
            values = list(plist["values"].values())
            values[5] *= 1000  # attack and release in ms
            values[6] *= 1000
            plist["data"] = struct.pack(">8xI", len(values)) + b"".join(
                struct.pack(">If", *v) for v in enumerate(values)
            )
    return plistlib.dumps(plist)


class Importer:
    def __init__(self, path: Path):
        blocks, _ = parse(decrypt(path.read_bytes())[20:])
        self.blocks = {b.kind: b for b in blocks}
        self.rate = u32(self.blocks[RATE].data, 2)
        self.song = Song(path.stem, [(0, 120.0)], [(0, 4, 4)])
        self.warnings = self.song.warnings
        self.disk: dict[str, str] = {}
        # the recordings are in "Audio Files", others can have the same name elsewhere
        for file in sorted(path.absolute().parent.rglob("*")):
            if file.parent.name == "Audio Files":
                self.disk[file.name.lower()] = str(file)
            else:
                self.disk.setdefault(file.name.lower(), str(file))

    def tempo(self):
        """
        Only the manual tempo is understood.
        """
        if len(self.blocks[TEMPO_MAP].data) != EMPTY_MAP:
            self.warnings.append("tempo changes ignored")
        (bpm,) = struct.unpack(">d", self.blocks[TEMPO].data[-8:])
        self.song.set_tempos([(0, bpm)])
        data = self.blocks[METERS].data
        meters = []
        for i in range(u32(data, 11)):
            tick, _, num, den = struct.unpack_from(">Q3I", data, 15 + 36 * i)
            meters.append(((tick - ORIGIN) * TICKS // QUARTER, num, den))
        self.song.meters = meters or self.song.meters

    def sample(self, position: int) -> int:
        """
        The clips of some tracks follow the tempo.
        """
        if position < MUSICAL:
            return position
        minutes = (position - MUSICAL - ORIGIN) / QUARTER / self.song.tempos[0][1]
        return round(minutes * 60 * self.rate)

    def files(self) -> list[str]:
        table, *files = self.blocks[FILES].children
        names = []
        pos = 9
        while pos < len(table.data):
            name, pos = string(table.data, pos)
            names.append(name)
            pos += 9  # format of the file and number of the folder
        return [names[u32(f.own, 0)] for f in files]

    def clips(self) -> list[Clip]:
        clips = []
        for block in self.blocks[CLIPS].children:
            data = block.children[0].data
            name, pos = string(data, 0)
            offset, _, length = clip_values(data[pos:])
            clips.append(Clip(name, offset, length, u32(block.data[-4:], 0)))
        return clips

    def fades(self) -> list[Fade]:
        fades = []
        for block in self.blocks[FADES].children:
            data = block.children[0].children[0].data
            _, before, length = clip_values(data[string(data, 0)[1] :])
            kind, curve = block.own[:2]
            (bend,) = struct.unpack(">h", block.own[-18:-16])
            fades.append(Fade(kind, before, length, fade_shape(curve, bend)))
        return fades

    def channel(self, block: Block) -> list[Clip]:
        """
        Return the clips of a channel of a playlist.
        """
        result: list[Clip] = []
        fades: dict[tuple[int, int], Fade] = {}
        for entry in block.children:
            data = entry.children[0].data
            number = u32(data, 2)
            start = self.sample(int.from_bytes(data[7:15], "big"))
            if entry.data[-1]:
                fade = self.all_fades[number]
                fades[start, fade.kind] = fade
                continue
            c = self.all_clips[number]
            # a clip hides the end of the previous one
            if result and result[-1].start + result[-1].length > start:
                result[-1].length = start - result[-1].start
            mute = bool(data[18])
            result.append(Clip(c.name, c.offset, c.length, c.file, start, mute))
        result = [c for c in result if c.length]
        limits = [(c.start, c.start + c.length) for c in result]
        for i, (clip, (start, end)) in enumerate(zip(result, limits)):
            if fade := fades.get((start, FADE_IN)):
                clip.fade_in = fade.length, fade.shape
            if fade := fades.get((end, FADE_OUT)):
                clip.fade_out = fade.length, fade.reverse
            fade = fades.get((end, CROSSFADE))
            if fade and i + 1 < len(result) and limits[i + 1][0] == end:
                clip.extend(0, fade.length - fade.before)
                clip.fade_out = fade.length, fade.reverse
                result[i + 1].extend(fade.before, 0)
                result[i + 1].fade_in = fade.length, fade.shape
        return result

    def items(self, track: Track, channels: list[int]):
        """
        Stereo clips are the same ones on both channels, with a file for each side.
        """
        lists = [
            self.channel(self.blocks[CHANNELS].children[number]) for number in channels
        ]
        left, right = lists[0], lists[-1]
        places = [[(c.start, c.offset, c.length) for c in x] for x in (left, right)]
        if places[0] != places[1]:
            raise ValueError(f"{track.name}: the clips of both channels are different")
        for clip, other in zip(left, right):
            sides = [
                self.disk.get(name.lower(), name)
                for name in (self.names[clip.file], self.names[other.file])
            ]
            item = AudioItem(
                self.song.ticks(clip.start / self.rate),
                clip.offset / self.rate,
                clip.length / self.rate,
                clip.name.removesuffix(".L") if len(channels) > 1 else clip.name,
                sides[0],
                right=sides[1] if sides[0] != sides[1] else "",
                mute=clip.mute,
            )
            item.fade_in = clip.fade_in[0] / self.rate
            item.fade_out = clip.fade_out[0] / self.rate
            item.fade_in_shape = clip.fade_in[1]
            item.fade_out_shape = clip.fade_out[1]
            track.items.append(item)

    def playlist(self, track: Track, own: bytes):
        """
        Only convert the current playlist of the track.
        """
        current, count = u32(own, 0), u32(own, 4)
        for i in range(count):
            number = u32(own, 8 + 4 * i)
            data = self.blocks[PLAYLISTS].children[number].data
            name, pos = string(data, 0)
            total = u32(data, pos + 1)
            channels = [u16(data, pos + 5 + 2 * j) for j in range(total)]
            if number == current:
                self.items(track, channels)
            elif clips := len(self.blocks[CHANNELS].children[channels[0]].children):
                self.warnings.append(
                    f"{track.name}: other playlist {name!r} ignored, {clips} clips"
                )

    def plugins(self, strip: Block) -> Iterator[Plugin]:
        for slot, block in enumerate(strip.all(INSERTS)[0].children):
            if block.kind == EMPTY:
                continue
            if block.kind == MULTI_MONO:  # same settings on each channel
                block = block.children[0]
            content = block.children[0]
            settings = content.all(SETTINGS)[0]
            entry = self.blocks[PLUGINS].children[u16(content.own, 0)].data
            name, pos = string(entry, 1)
            name = NAMES.get(name.strip(), name.strip())
            data = settings.children[0].data
            stereo = data[-4:] and entry[pos + 11 : pos + 12] in b"UT"
            if stereo and re.match(r"Q\d|REQ", name):
                name += " (s)"
            preset = re.search(rb'<Preset Name="([^"]*)', data)
            active = settings.own[10]
            yield Plugin(
                slot,
                name,
                preset[1].decode() if preset else "",
                entry[pos : pos + 4].decode("latin-1").strip(),
                audio_unit(data) if len(data) > 28 else b"",
                bypass=bool(block.own[0]) or not active,
            )

    def level(self, track: Track, output: Block, mono: bool, panned: bool):
        values = output.children[0].data
        track.volume = decibels(s32(values, 1))
        left, right = s32(values, 13), s32(values, 41)
        if mono:
            track.pan = left / 100
            track.volume *= pan_law(track.pan)
        elif panned and (left, right) != (-100, 100):
            track.pan = (left + right) / 200
            self.warnings.append(f"{track.name}: width {right - left}% ignored")
        volume = output.all(AUTOMATION)[0].data
        if u32(volume, 0) > 1:
            law = pan_law(track.pan) if mono else 1
            track.volume_points = [
                (round(self.song.ticks(self.sample(t) / self.rate)), law * decibels(v))
                for t, v in points(volume)
            ]
        track.mute = s32(values, 5) != 0

    def strip(self, block: Block) -> Track:
        content = block.children[0]
        name, _ = string(content.all(NAME)[0].children[0].data, 0)
        track = Track(name)
        stereo, active = content.own[0], content.own[3]
        output = content.all(OUTPUT)[0]
        panned = block.kind != MASTER_STRIP and u32(output.own, 0) > 0
        self.level(track, output, not stereo, panned)
        if not active or u32(output.own, 0) and not output.own[7]:
            track.mute = True
            self.warnings.append(f"{name}: track or output not active, muted")
        curves = [
            curve
            for output in content.all(OUTPUT)
            for block in (output, *output.children)
            for curve in block.all(AUTOMATION)
        ]
        if any(u32(curve.data, 0) > 1 for curve in curves[1:]):
            self.warnings.append(f"{name}: only the automation of the volume is kept")
        track.plugins = list(self.plugins(content))
        return track

    def route(self, track: Track, strip: Block, buses: dict[int, Track]):
        """
        The main output is the first one, then there are 10 sends.
        """
        for i, output in enumerate(strip.children[0].all(OUTPUT)):
            if not u32(output.own, 0):
                track.to_master = track.to_master and i > 0
                continue
            path = u16(output.own, 4)
            entry = self.blocks[PATHS].children[path].data
            if entry[0] == HARDWARE:
                if i:
                    self.warnings.append(f"{track.name}: send to an output ignored")
                continue
            if i == 0:
                track.to_master = False
            values = output.children[0].data
            if s32(values, 5) or not output.own[7]:
                continue
            if path in buses:
                gain = decibels(s32(values, 1)) if i else 1.0
                track.sends.append((buses[path], gain))
                if i and not values[0]:
                    self.warnings.append(
                        f"{track.name}: send {i} is maybe before the fader"
                    )
            else:
                name, _ = string(entry, 2)
                self.warnings.append(f"{track.name}: nothing receives {name}")

    def convert(self) -> Song:
        self.tempo()
        self.names = self.files()
        self.all_clips = self.clips()
        self.all_fades = self.fades()
        if self.blocks[MIDI].children:
            self.warnings.append("MIDI tracks ignored")
        song = self.song
        strips = []
        buses: dict[int, Track] = {}
        for block in self.blocks[MIXER].children:
            track = self.strip(block)
            if block.kind == MASTER_STRIP and song.master:
                self.warnings.append(f"{track.name}: other master fader ignored")
                continue
            if block.kind == MASTER_STRIP:
                song.master = track
                continue
            if block.kind == AUX_STRIP:
                path = u16(block.children[0].own, 1)
                buses.setdefault(path, track)
            else:
                self.playlist(track, block.own)
            song.tracks.append(track)
            strips.append((track, block))
        for track, block in strips:
            self.route(track, block, buses)
        return song


def load(path: str | Path) -> Song:
    return Importer(Path(path)).convert()
