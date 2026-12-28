"""
Neutral song model. All positions and lengths are in ticks unless specified.
"""

import struct
from bisect import bisect_right
from dataclasses import dataclass, field

TICKS = 960  # per quarter note


@dataclass
class Note:
    tick: int
    length: int
    channel: int
    pitch: int
    velocity: int
    mute: bool = False


@dataclass
class MidiItem:
    tick: float
    length: int
    name: str
    notes: list[Note] = field(default_factory=list)
    # (tick, status, data1, data2)
    controls: list[tuple[int, int, int, int]] = field(default_factory=list)
    mute: bool = False
    loop: float = 0  # total length with loops, 0 if not looped
    color: int | None = None  # RGB


@dataclass
class AudioItem:
    tick: float
    offset: float  # seconds of the file
    length: float  # seconds
    name: str
    path: str
    speed: float = 1.0
    gain: float = 0.0  # dB
    fade_in: float = 0.0  # seconds
    fade_out: float = 0.0  # seconds
    mute: bool = False
    loop: float = 0
    color: int | None = None
    right: str = ""  # file of the right channel, if it is a separate one
    # shape and curvature of REAPER
    fade_in_shape: tuple[int, float] = (0, 0.0)
    fade_out_shape: tuple[int, float] = (0, 0.0)


@dataclass
class Plugin:
    slot: int
    name: str
    preset: str
    vendor: str
    data: bytes = field(repr=False, default=b"")
    bypass: bool = False
    # (tick, bypassed)
    bypass_points: list[tuple[int, bool]] = field(default_factory=list, repr=False)
    # (tick, 0..127) by number of parameter
    automation: dict[int, list[tuple[int, int]]] = field(
        default_factory=dict, repr=False
    )

    def settings(self) -> tuple[int, str]:
        """
        Return the offset of the settings of a Logic plugin and their byte order.
        """
        for magic, order in (
            (b"GAMETSPP", "<"),
            (b"EMAGPPST", ">"),
            (b"GAMEPMAS", "<"),
            (b"EMAGSAMP", ">"),
        ):
            start = self.data.find(magic)
            if start >= 0:
                return start + 16, order
        raise ValueError("settings not found")

    def values(self, skip: int = 0) -> tuple[float, ...]:
        start, order = self.settings()
        count = (len(self.data) - start - skip) // 4
        return struct.unpack_from(f"{order}{count}f", self.data, start + skip)


@dataclass
class Effect:
    """
    VST or LV2 plugin with its state, or JSFX one with the value of its sliders, used
    in place of a plugin of Logic.
    """

    name: str
    file: str
    plugin_id: int = 0
    ident: str = ""
    state: bytes = field(default=b"", repr=False)
    inputs: int = 2
    flags: int = 0x100000
    chunk: bool = True  # or only the values of the parameters
    sliders: list[float] = field(default_factory=list)
    impulse: str = ""  # audio file of ReaVerb
    # controls of a LV2 plugin without a state
    ports: dict[str, float] = field(default_factory=dict)
    # (tick, 0..1) by number of parameter
    envelopes: dict[int, list[tuple[int, float]]] = field(default_factory=dict)
    source: Plugin | None = None


def vst3(
    name: str, file: str, plugin_id: int, class_id: str, state: bytes, inputs: int
) -> Effect:
    kind = "VST3" if inputs else "VST3i"
    state = struct.pack("<2I", len(state), 1) + state + bytes(8)
    ident = f"{{{class_id}}}"
    return Effect(f"{kind}: {name}", file, plugin_id, ident, state, inputs, 0xFFFF)


@dataclass
class Track:
    name: str
    volume: float = 1.0
    pan: float = 0.0
    mute: bool = False
    # (tick, gain)
    volume_points: list[tuple[int, float]] = field(default_factory=list)
    # (tick, -1..1)
    pan_points: list[tuple[int, float]] = field(default_factory=list)
    plugins: list[Plugin] = field(default_factory=list)
    items: list[MidiItem | AudioItem] = field(default_factory=list)
    color: int | None = None
    sfz: str = ""  # instrument, if any
    effects: list[Effect] = field(default_factory=list)
    # (destination, gain)
    sends: list[tuple["Track", float]] = field(default_factory=list, repr=False)
    to_master: bool = True
    # first track of the same channel strip, which has the instrument and effects
    channel: "Track | None" = field(default=None, repr=False)


@dataclass
class Song:
    name: str
    tempos: list[tuple[int, float]]  # (tick, bpm)
    meters: list[tuple[int, int, int]]  # (tick, numerator, denominator)
    # (tick, name)
    markers: list[tuple[int, str]] = field(default_factory=list)
    tracks: list[Track] = field(default_factory=list)
    master: Track | None = None
    warnings: list[str] = field(default_factory=list)

    def __post_init__(self):
        self.set_tempos(self.tempos)

    def set_tempos(self, tempos: list[tuple[int, float]]):
        self.tempos = sorted(tempos)
        self.times = [0.0]
        for (t0, bpm), (t1, _) in zip(self.tempos, self.tempos[1:]):
            self.times.append(self.times[-1] + (t1 - t0) * 60 / bpm / TICKS)

    def notes(self, track: Track) -> list[Note]:
        """
        Notes played by the instrument of a track, including the ones of the other
        tracks with the same channel strip.
        """
        return [
            note
            for t in self.tracks
            if (t.channel or t) is track
            for item in t.items
            if isinstance(item, MidiItem)
            for note in item.notes
        ]

    def seconds(self, tick: float) -> float:
        i = max(0, bisect_right(self.tempos, (tick, float("inf"))) - 1)
        start, bpm = self.tempos[i]
        return self.times[i] + (tick - start) * 60 / bpm / TICKS

    def ticks(self, seconds: float) -> float:
        i = max(0, bisect_right(self.times, seconds) - 1)
        start, bpm = self.tempos[i]
        return start + (seconds - self.times[i]) * bpm * TICKS / 60
