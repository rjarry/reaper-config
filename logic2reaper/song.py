"""
Neutral song model. All positions and lengths are in ticks unless specified.
"""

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
    offset: float  # seconds
    length: float  # seconds
    name: str
    path: str
    gain: float = 0.0  # dB
    fade_in: float = 0.0  # seconds
    fade_out: float = 0.0  # seconds
    mute: bool = False
    loop: float = 0
    color: int | None = None


@dataclass
class Plugin:
    slot: int
    name: str
    preset: str
    vendor: str
    data: bytes = field(repr=False, default=b"")


@dataclass
class Effect:
    """
    VST3 plugin with its state, used in place of a plugin of Logic.
    """

    name: str
    file: str
    plugin_id: int
    class_id: str
    state: bytes = field(repr=False)
    inputs: int = 0
    source: Plugin | None = None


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
        self.tempos.sort()
        self.times = [0.0]
        for (t0, bpm), (t1, _) in zip(self.tempos, self.tempos[1:]):
            self.times.append(self.times[-1] + (t1 - t0) * 60 / bpm / TICKS)

    def seconds(self, tick: float) -> float:
        i = max(0, bisect_right(self.tempos, (tick, float("inf"))) - 1)
        start, bpm = self.tempos[i]
        return self.times[i] + (tick - start) * 60 / bpm / TICKS

    def ticks(self, seconds: float) -> float:
        i = max(0, bisect_right(self.times, seconds) - 1)
        start, bpm = self.tempos[i]
        return start + (seconds - self.times[i]) * bpm * TICKS / 60
