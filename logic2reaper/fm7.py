"""
Replace FM7 with Six Sines.
"""

# use() is only called by the iteration that defines it
# ruff: noqa: B023

import itertools
import math
import struct
from dataclasses import dataclass
from xml.sax.saxutils import quoteattr

from .song import Effect, Plugin, vst3

PROGRAM = struct.pack("<2I", 0x66, 0x20BD)  # start of each program
HEADER = 434
OPERATORS = 6
FILTER = 7  # after the noise and saturator operator, X
OUT, PAN = 8, 9  # columns of the matrix, after the operators, X and the filter
# LFOs and controllers in the modulation matrix
VELOCITY, KEY, LFO1, LFO1_WHEEL, LFO2, LFO2_WHEEL = 0, 1, 11, 13, 17, 19
PITCH = 8

# waveforms of FM7, only the first one is certain
SINE, TRIANGLES, SQUARE, SAW = 1, (2, 3), 4, 5
BRIGHT = 0.95  # phase distortion that turns a sine into a square or a saw

LONGEST = 25000  # ms
GAIN = 1.4  # cube root

# Six Sines numbers its parameters: first number and distance between two nodes,
# then position in the node
SOURCES, SOURCE_SIZE = 1500, 250
FEEDBACKS, MIXERS, OPERATOR_SIZE = 10000, 20000, 100
CELLS, CELL_SIZE = 30000, 200
MACROS, MACRO_SIZE = 40000, 250
TUNE, MAIN = 50000, 500
# sources and targets of its modulations
FROM_WHEEL, FROM_MACRO, FROM_VELOCITY, FROM_KEY = 201, 410, 5000, 5061
TO_LEVEL, TO_LFO_DEPTH, TO_DEPTH, TO_ENVELOPE_RATE = 10, 17, 20, 49


def signed(byte: int) -> int:
    return byte - 256 if byte > 127 else byte


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def program(data: bytes) -> tuple[str, bytes, list[tuple[float, ...]], bytes]:
    """
    Return the name, settings, curves and matrix of the current sound. It is after the
    128 ones of the bank.
    """
    pos = data.rfind(PROGRAM)
    if pos < 0:
        raise ValueError("settings not found")
    pos += len(PROGRAM)
    texts = []
    for _ in ("name", "comment", "author"):
        (size,) = struct.unpack_from("<I", data, pos)
        texts.append(data[pos + 4 : pos + 4 + size].decode("latin1"))
        pos += 4 + size
    pos += 4  # date
    header = data[pos : pos + HEADER]
    pos += HEADER
    # times, levels and slopes of the 9 envelopes, then notes, levels and slopes of
    # the 8 key scalings
    curves = []
    for _ in range(3 * 9 + 3 * 8):
        count = data[pos] + 1
        curves.append(struct.unpack_from(f"<{count}f", data, pos + 1))
        pos += 1 + 4 * count
    return texts[0].strip(), header, curves, data[pos : pos + 11 * 8]


@dataclass
class Stage:
    """
    Part of an envelope, with its duration and exponent. It is a line without exponent.
    """

    ms: float = 0
    exponent: float = 0

    def position(self) -> float:
        """
        Value of the control of Six Sines. A stage of 0 is skipped.
        """
        if self.ms <= 3:
            return 0
        low, high = 0.6931471824646, 10.1267113685608
        return clamp((math.log(self.ms - 2) - low) / (high - low), 0.0001, 0.9999)

    def shape(self) -> float:
        root = math.sqrt(min(1, abs(self.exponent) / 8))
        return math.copysign(root, self.exponent)


@dataclass
class Envelope:
    """
    The first decay is optional. It is another envelope of Six Sines.
    """

    peak: float
    attack: Stage
    hold: float
    first: Stage | None
    middle: float  # level after the first decay, relative to the peak
    decay: Stage
    sustain: float
    release: Stage


def merge(times: tuple, slopes: tuple, rising: bool = False) -> Stage:
    """
    Merge successive stages. The longest one has the most audible curve.
    """
    if not times:
        return Stage()
    _, slope = max(zip(times, slopes))
    slope = clamp(slope, 0.01, 0.99)
    exponent = 2 * math.log(slope / (1 - slope))
    return Stage(sum(times), exponent if rising else -exponent)


def simplify(times: tuple, levels: tuple, slopes: tuple, sustain: int) -> Envelope:
    """
    The loops are ignored.
    """
    peak = max(levels[: sustain + 1])
    if peak <= 0:
        return Envelope(0, Stage(), 0, None, 1, Stage(), 0, Stage())
    top = levels.index(peak) + 1
    attack = merge(times[:top], slopes[:top], rising=True)
    end = sustain + 1
    hold = 0
    while top < end and levels[top] >= 0.8 * peak:
        hold += times[top]
        top += 1
    last = levels[sustain] / peak
    first, middle = None, 1.0
    if end - top > 1 and levels[top] > levels[sustain] + 0.01:
        first = merge(times[top : top + 1], slopes[top : top + 1])
        middle = levels[top] / peak
        last /= middle
        top += 1
    decay = merge(times[top:end], slopes[top:end])
    if decay.ms > LONGEST:
        # stop on the way
        part = LONGEST / decay.ms
        k = decay.exponent or 1e-6
        last = 1 - (1 - last) * math.expm1(k * part) / math.expm1(k)
        decay = Stage(LONGEST, k * part)
    release = merge(times[end:], slopes[end:])
    if levels[-1] > max(0.2 * levels[sustain], 0.01):
        release = Stage(LONGEST, 8)  # it stays on
    return Envelope(peak, attack, hold, first, middle, decay, last, release)


def scaling(notes: tuple, gains: tuple) -> tuple[float, float]:
    """
    Level at C3 (60) and how much it changes in one octave. Six Sines only has straight
    lines: find the closest one from C1 to C5.
    """

    def gain(note: int) -> float:
        for (a, b), (x, y) in zip(
            itertools.pairwise(notes), itertools.pairwise(gains), strict=True
        ):
            if note <= b:
                return 10 ** ((x + (y - x) * (note - a) / max(1, b - a)) / 20)
        return 10 ** (gains[-1] / 20)

    points = [((note - 60) / 12, gain(note)) for note in range(36, 85)]
    slope = sum(x * y for x, y in points) / sum(x * x for x, _ in points)
    return sum(y for _, y in points) / len(points), slope


def best_order(matrix: list[list[int]]) -> tuple[tuple[int, ...], list[str]]:
    """
    The operators of Six Sines only modulate the next ones: find the order that loses
    the least. Return the modulations that are lost too.
    """

    def lost(order: tuple[int, ...]) -> list[tuple[int, int]]:
        return [(a, b) for b, a in itertools.combinations(order, 2) if matrix[a][b]]

    order = min(
        itertools.permutations(range(OPERATORS)),
        key=lambda order: sum(matrix[a][b] ** 2 for a, b in lost(order)),
    )
    names = "ABCDEF"
    return order, [f"{names[a]} to {names[b]}" for a, b in lost(order)]


def filter_level(header: bytes) -> float:
    """
    Six Sines has no filter: only lower the operators that go through it like the first
    low pass filter does with a C3. 100 % is ten octaves above 20 Hz.
    """
    harmonics = 20 * 2 ** (header[39] / 10) / 261.63
    return min(1, harmonics**2)


class Patch:
    def __init__(self, name: str):
        self.name = name
        self.values: dict[int, float] = {}

    def set(self, node: int, values: dict[int, float]):
        self.values.update({node + key: value for key, value in values.items()})

    def envelope(self, first: int, stages: list[Stage], sustain: float):
        """
        Attack, hold, decay and release.
        """
        attack, hold, decay, release = stages
        self.set(
            first,
            {
                1: attack.position(),
                2: hold.position(),
                3: decay.position(),
                4: sustain,
                5: release.position(),
                7: attack.shape(),
                8: decay.shape(),
                9: release.shape(),
            },
        )

    def modulate(self, sources: int, targets: int, routes: list[tuple]):
        """
        There are at most 3 routes: source, target and depth.
        """
        used = [route for route in routes if route[2]]
        for i, (source, target, depth) in enumerate(used):
            self.values[sources + 2 * i] = source
            self.values[sources + 2 * i + 1] = depth
            self.values[targets + i] = target

    def effect(self) -> Effect:
        """
        Parameters that are not set have the value of the initial patch.
        """
        xml = '<patch id="org.baconpaul.six-sines" version="12" '
        xml += f'name={quoteattr(self.name)} author=""><params>'
        for key, value in sorted(self.values.items()):
            xml += f'<p id="{key}" v="{value:.6f}" />'
        xml += "</params></patch>"
        return vst3(
            "Six Sines (BaconPaul)",
            "Six-Sines.vst3",
            143033004,
            "48C6D230AACC57BA976D20DEFF9B93C1",
            xml.encode(),
            inputs=0,
        )


@dataclass
class Lfo:
    wave: int
    rate: float  # of FM7, tenths of Hz
    delay: int

    def values(self, first: int) -> dict[int, float]:
        shape = 0 if self.wave == 1 else 3  # sine or triangle
        return {first + 1: math.log2(max(self.rate, 1) / 10), first + 3: shape}


def fm7(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The meaning of the settings is deduced from the factory sounds and from the manual
    of FM8. The strength of the modulations and the speed of the LFOs are estimates.
    """
    name, h, curves, rows = program(plugin.data)
    ratios = struct.unpack_from("<6f", h, 137)
    offsets = struct.unpack_from("<6f", h, 173)
    matrix = [[signed(x) for x in rows[11 * i : 11 * i + 11]] for i in range(8)]
    for i in range(OPERATORS):
        if not h[74 + i]:
            matrix[i] = [0] * 11
    order, lost = best_order(matrix)
    filtered = (matrix[FILTER][OUT] / 100) ** 2 * filter_level(h) * h[74 + FILTER]
    lfos = [Lfo(*h[i + 1 : i + 4]) for i in (19, 27)]
    lfo_on = h[19], h[27]
    envelopes = [
        simplify(*curves[i:27:9], sustain=min(h[92 + i], len(curves[i]) - 1))
        for i in range(OPERATORS)
    ]

    def modulation(source: int, target: int) -> int:
        return signed(h[209 + 9 * source + target])

    patch = Patch(name)
    # the first operator is on by default
    patch.set(SOURCES, {1: 0})
    patch.set(MIXERS, {1: 0})
    release = Stage()
    for place, i in enumerate(order):
        row = matrix[i]
        # an operator is louder with the filter if it also goes through it
        output = (row[OUT] / 100) ** 2 + (row[FILTER] / 100) ** 2 * filtered
        cells = [
            (row[target] / 100) ** 2 if later > place else 0
            for later, target in enumerate(order)
        ]
        feedback = (row[i] / 100) ** 2
        if not output and not feedback and not any(cells):
            continue

        # oscillator, the slow ones do not follow the notes
        node = SOURCES + SOURCE_SIZE * place
        if abs(ratios[i]) < 1 / 32:
            hz = ratios[i] * 261.63 + offsets[i]
            source = {6: 0, 17: 1, 18: 0, 12: clamp(hz, -50, 50)}
        else:
            ratio = clamp(math.log2(abs(ratios[i])), -5, 5)
            source = {0: ratio, 12: clamp(offsets[i], -50, 50)}
        source[1] = 1
        wave = h[128 + i]
        if wave in TRIANGLES:
            source[5] = 4
        elif wave in (SQUARE, SAW):
            source |= {175: 1, 182: 4 if wave == SQUARE else 5, 176: BRIGHT}
        elif wave != SINE:
            warnings.append(f"waveform {wave} of FM7 replaced with a sine")
        patch.set(node, source)

        # Every use of an operator has its own envelope in Six Sines. What they have in
        # common is in a macro: key scaling and first decay.
        e = envelopes[i]
        level, slope = scaling(curves[27 + i], curves[35 + i])
        speed = modulation(KEY, i) / 300  # the envelope rate goes from 1/8 to 8
        macro = []
        if e.first or abs(level - 1) > 0.01 or abs(slope) > 0.01:
            node = MACROS + MACRO_SIZE * place
            patch.set(node, {0: clamp(level, 0, 1), 1: 1, 16: 0})
            if e.first:
                stages = [Stage(), Stage(e.attack.ms + e.hold), e.first]
                patch.envelope(node + 2, [*stages, Stage(LONGEST, 8)], e.middle)
            routes = [
                (FROM_KEY, TO_LEVEL, slope),
                (FROM_KEY, TO_ENVELOPE_RATE, speed if e.first else 0),
            ]
            patch.modulate(node + 50, node + 60, routes)
            macro = [(FROM_MACRO + place, TO_DEPTH, 1)]
        routes = [
            (FROM_VELOCITY, TO_DEPTH, modulation(VELOCITY, i) / 100),
            (FROM_KEY, TO_ENVELOPE_RATE, speed),
            *macro,
        ]
        hold = e.hold + (e.first.ms if e.first else 0)
        stages = [e.attack, Stage(hold), e.decay, e.release]

        # the LFO with the strongest tremolo
        tremolo, lfo = max(
            (lfo_on[j] * modulation(source, i) / 100, j)
            for j, source in enumerate((LFO1, LFO2))
        )

        def use(node: int, level: float, lfo_at: int, sources: int, depth: int):
            """
            Feedback, modulation or output with the envelope of the operator.
            """
            patch.envelope(node + 2, stages, e.sustain)
            patch.modulate(node + sources, node + sources + depth, routes)
            level *= e.peak
            if tremolo > 0:
                level *= 1 + tremolo
                patch.set(node, lfos[lfo].values(lfo_at))
            patch.set(node, {0: clamp(level, 0, 1), 1: 1})

        tremolo_depth = max(tremolo, 0) / (1 + max(tremolo, 0))
        if feedback:
            node = FEEDBACKS + OPERATOR_SIZE * place
            # 100 % is a quarter of a cycle, or 10 quarters
            strong = 4 * feedback * e.peak * (1 + max(tremolo, 0)) > 1
            use(node, 4 * feedback / (10 if strong else 1), 15, 40, 15)
            patch.set(node, {28: strong, 25: tremolo_depth, 29: 1})
        for later, amount in enumerate(cells):
            if amount:
                cell = later * (later - 1) // 2 + place
                node = CELLS + CELL_SIZE * cell
                use(node, amount / 2, 14, 70, 10)  # 100 % is 2 cycles
                patch.set(node, {25: tremolo_depth, 29: 1})
        node = MIXERS + OPERATOR_SIZE * place
        if output:
            use(node, output, 30, 50, 10)
            patch.set(node, {15: clamp(row[PAN] / 100, -1, 1)})
            patch.set(node, {40: tremolo_depth, 44: 1})
            release = max(release, e.release, key=lambda stage: stage.ms)

    # Notes end with the envelope of the main output: it stays up until the operators
    # are silent. The velocity is only in the operators.
    hold = Stage(release.ms, 8)
    patch.envelope(MAIN + 2, [Stage(), Stage(), Stage(), hold], 1)
    patch.set(MAIN, {22: 0, 29: 0, 55: 2, 56: GAIN})

    # vibrato, the depth is relative to 2 semitones
    steady = [lfo_on[j] * modulation(s, PITCH) for j, s in enumerate((LFO1, LFO2))]
    wheel = [
        lfo_on[j] * modulation(s, PITCH) for j, s in enumerate((LFO1_WHEEL, LFO2_WHEEL))
    ]
    patch.set(TUNE, {402: clamp(signed(h[9]), -24, 24)})
    if any(steady) or any(wheel):
        used = max((0, 1), key=lambda j: (abs(steady[j]), abs(wheel[j])))
        lfo = lfos[used]
        patch.set(TUNE, lfo.values(300))
        # it starts slowly
        patch.set(TUNE, {400: sum(steady) / 200, 307: 1})
        stages = [Stage(20 * lfo.delay), Stage(), Stage(), Stage(LONGEST, 8)]
        patch.envelope(TUNE, stages, 1)
        routes = [(FROM_WHEEL, TO_LFO_DEPTH, sum(wheel) / 200)]
        patch.modulate(TUNE + 100, TUNE + 200, routes)

    if lost:
        warnings.append(f"modulations {', '.join(lost)} of FM7 ignored")
    if filtered:
        warnings.append("filter of FM7 ignored")
    if h[80] and any(matrix[6][:OUT]):
        warnings.append("noise and saturator of FM7 ignored")
    if any(abs(x) > 0.01 for x in curves[17]):
        warnings.append("pitch envelope of FM7 ignored")
    if h[14] and h[16]:
        warnings.append("portamento of FM7 ignored")
    warnings.append(f"{name} of FM7 is approximate, its effects are ignored")
    return [patch.effect()]
