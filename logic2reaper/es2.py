"""
Replace the ES2 synthesizer of Logic with Surge XT.

The order of the settings is deduced from the presets of Logic, the units of the
modulations come from its manual.
"""

import math
from itertools import pairwise

from .song import Effect, Plugin
from .synths import (
    CHORUS,
    ENVELOPE,
    LEGATO,
    MOD_WHEEL,
    MODERN,
    MONO,
    POLY,
    RAMP,
    RANDOM,
    SINE_OSCILLATOR,
    SLOPES,
    SMOOTH_RANDOM,
    SQUARE,
    TRIANGLE,
    VELOCITY,
    Patch,
    clamp,
    level,
    seconds,
)

# modulation sources of Surge XT
KEYTRACK, AFTERTOUCH, BENDER, AMP_ENV, FILTER_ENV, FIRST_LFO = 2, 4, 5, 15, 16, 17
# modulation sources of ES2
LFO1, LFO2, ENV1, ENV2, ENV3, MAX, KEYBOARD = range(7)
DIRECT = {
    ENV3: AMP_ENV,
    KEYBOARD: KEYTRACK,
    7: VELOCITY,
    8: BENDER,
    9: MOD_WHEEL,
    10: AFTERTOUCH,
    11: MOD_WHEEL,
}
VIA = {1: KEYTRACK, 2: VELOCITY, 3: MOD_WHEEL, 4: AFTERTOUCH}
LFO_WAVES = (TRIANGLE, RAMP, RAMP, SQUARE, SQUARE, RANDOM, SMOOTH_RANDOM)
# modes of the first filter: low, high and band pass, band reject. The peak filter
# has no equivalent.
MODES = ((1, 1), (4, 1), (6, 1), (7, 1), (0, 0))
SERIAL, PARALLEL = 0, 3
DIGIWAVE, SYNC = 0, 2


def pitch(amount: float) -> float:
    """
    Semitones of a pitch modulation, from the table in the manual.
    """
    steps = [(0, 0), (0.08, 0.1), (0.2, 0.5), (0.28, 1), (0.36, 2), (0.76, 12), (1, 36)]
    for (a, low), (b, high) in pairwise(steps):
        if abs(amount) <= b:
            break
    return math.copysign(low + (abs(amount) - a) * (high - low) / (b - a), amount)


def cutoff(amount: float) -> float:
    """
    A modulation of 0.5 with the keyboard, which is 1 five octaves above C3, follows the
    pitch of the notes.
    """
    return 120 * amount


def time(amount: float) -> float:
    """
    Octaves of the modulation of a rate or time, from a 25th to 10 times.
    """
    return amount * math.log2(10 if amount > 0 else 25)


# The functions return the depth of the modulation of a parameter of Surge XT.
TARGETS = {
    1: [("a_pitch", pitch)],
    2: [("a_osc1_pitch", pitch)],
    3: [("a_osc2_pitch", pitch)],
    4: [("a_osc3_pitch", pitch)],
    5: [("a_osc2_pitch", pitch), ("a_osc3_pitch", lambda x: -pitch(x))],
    14: [("a_filter1_cutoff", cutoff)],
    15: [("a_filter1_resonance", float)],
    16: [("a_filter2_cutoff", cutoff)],
    17: [("a_filter2_resonance", float)],
    19: [("a_filter1_cutoff", cutoff), ("a_filter2_cutoff", cutoff)],
    20: [("a_filter1_cutoff", cutoff), ("a_filter2_cutoff", lambda x: -cutoff(x))],
    21: [("a_f_balance", float)],
    22: [("a_vca_level", lambda x: 24 * x)],
    23: [("a_pan", float)],
    28: [("a_env2_attack", time)],
    29: [("a_env2_decay", time)],
    30: [("a_env2_release", time)],
    32: [("a_env1_attack", time)],
    33: [("a_env1_decay", time)],
    34: [("a_env1_release", time)],
    36: [("a_portamento", time)],
}
WAVES = {6: (1, 2, 3), 7: (1,), 8: (2,), 9: (3,)}
LFO1_RATE = 27
BOUNDS = {"cutoff": (-60, 70), "resonance": (0, 0.75), "balance": (-1, 1)}


class Router:
    """
    The modulations of Surge XT cannot depend on another source. Use one of its LFOs for
    every pair of LFO or envelope and "via" source of ES2, and modulate its level.
    """

    def __init__(self, patch: Patch, v: list[float], warnings: list[str]):
        self.patch = patch
        self.v = v
        self.warnings = warnings
        self.lfos: list[tuple[int, int]] = []

    def lfo(self, source: int, via: int) -> int:
        """
        Number of the LFO of Surge XT that replaces a source, None if there is no more.
        """
        if (source, via) in self.lfos:
            return self.lfos.index((source, via))
        if len(self.lfos) == 6:
            self.warnings.append("too many modulations in ES2, some are ignored")
            return None
        n, v = len(self.lfos), self.v
        self.lfos.append((source, via))
        values = {"delay": -8.0, "attack": -8.0, "decay": -8.0, "sustain": 1.0}
        values |= {"release": 5.0, "trigmode": 1, "magnitude": 1.0}
        if source in (LFO1, LFO2):
            wave, rate = (v[88], v[89]) if source == LFO1 else (v[90], v[91])
            if rate <= 0:
                self.warnings.append("tempo of the LFO of ES2 ignored")
            values["shape"] = LFO_WAVES[int(wave)]
            values["rate"] = clamp(math.log2(rate) if rate > 0 else 0, -7, 9)
            if source == LFO2:
                values["trigmode"] = 0
            elif v[87] > 0:
                values["attack"] = seconds(v[87])
            elif v[87] < 0:
                values |= {"decay": seconds(-v[87]), "sustain": 0.0}
        else:
            values["shape"] = ENVELOPE
            values["rate"] = 0.0
            if source == ENV1:
                attack, decay, values["sustain"] = v[93], v[94], 0.0
            else:
                attack, decay, values["sustain"] = v[98], v[99], clamp(v[101], 0, 1)
                values["release"] = seconds(v[102])
            values["attack"], values["decay"] = seconds(attack), seconds(decay)
        name = f"a_lfo{n}_magnitude"
        if via == KEYTRACK:
            values["magnitude"] = 0.5
            self.patch.modulate(via, name, 0.1)
        elif via:
            values["magnitude"] = 0.0
            self.patch.modulate(via, name, 1.0)
        self.patch.set(**{f"a_lfo{n}_{k}": x for k, x in values.items()})
        if source == ENV2:
            soft_attack(self.patch, f"a_lfo{n}_attack", v)
        return n

    def connect(self, source: int, target: int, via: int, low: float, high: float):
        if target == LFO1_RATE:
            targets = [
                (f"a_lfo{n}_rate", time)
                for n, (s, _) in enumerate(self.lfos)
                if s == LFO1
            ]
        elif target in WAVES:
            targets = [
                (f"a_osc{osc}_param3", lambda x: x / 2)
                for osc in WAVES[target]
                if self.patch.values.get(f"a_osc{osc}_param1")
            ]
        elif target in TARGETS:
            targets = TARGETS[target]
        else:
            self.warnings.append("some modulations of ES2 ignored")
            return
        if source == MAX:
            self.add(targets, low)
            if via and low != high:
                scale = 0.2 if VIA[via] == KEYTRACK else 1
                for name, depth in targets:
                    change = depth(high) - depth(low)
                    self.patch.modulate(VIA[via], name, scale * change)
            return
        self.route(source, targets, 0, 0, low)
        if via and low != high:
            self.route(source, targets, VIA[via], low, high)

    def add(self, targets: list, amount: float):
        for name, depth in targets:
            value = self.patch.values.get(name, 0.0) + depth(amount)
            low, high = BOUNDS.get(name.rsplit("_", 1)[1], (-math.inf, math.inf))
            self.patch.values[name] = clamp(value, low, high)

    def route(self, source: int, targets: list, via: int, low: float, high: float):
        """
        Modulate the targets by what is missing between low and high.
        """
        changes = {name: depth(high) - depth(low) for name, depth in targets}
        if not any(changes.values()):
            return
        if source in DIRECT:
            number = DIRECT[source]
        elif source == ENV2 and not via:
            number = FILTER_ENV
        elif (n := self.lfo(source, via)) is not None:
            number = FIRST_LFO + n
        else:
            return
        for name, change in changes.items():
            # one octave is a fifth of the range of the keyboard of ES2
            scale = 0.2 if number == KEYTRACK else 1
            self.patch.modulate(number, name, scale * change)


def soft_attack(patch: Patch, name: str, v: list[float]):
    """
    The attack of the second envelope depends on the velocity.
    """
    patch.modulate(VELOCITY, name, seconds(v[97]) - seconds(v[98]))


def mix(height: float, side: float) -> tuple[float, float, float]:
    """
    Levels of the oscillators from the position in a triangle that has a height of 1.
    The third one is at its top, the others at both ends of the opposite side.
    """
    length = 2 / math.sqrt(3)
    first = (side - length / 2 * (1 - height)) / length
    return tuple(clamp(x, 0, 1) for x in (first, height - first, 1 - height))


def oscillators(patch: Patch, v: list[float], warnings: list[str]):
    # When notes are doubled, their detuning follows the analog setting.
    analog, voices, mode, unison = v[1], int(v[2]), int(v[3]), bool(v[128])
    copies = (max(voices, 1) if mode else 2) if unison else 1
    detune = 0.3 * analog if copies > 1 else 0.0
    free = None
    levels = mix(v[22], v[23])
    for osc, gain in enumerate(levels, 1):
        coarse, fine, _, wave, digiwave = v[2 + 5 * osc : 7 + 5 * osc]
        # the first oscillator does not have the ring modulator and both sync waveforms
        wave = int(wave) if osc > 1 or not wave else int(wave) + 3
        if not v[119 + osc] or gain < 0.02:
            patch.set(**{f"a_mute_o{osc}": 1})
            free = free or osc
            continue
        tune = coarse + fine / 100
        octave = clamp(round(tune / 12), -3, 3)
        sync = 0.0
        if wave == SYNC:
            base = v[7] + v[8] / 100
            sync = clamp(tune - base, 0, 60)
            octave = clamp(round(base / 12), -3, 3)
            tune = base
        elif wave == DIGIWAVE and digiwave:
            warnings.append(f"Digiwave {digiwave:g} of ES2 replaced with a triangle")
        elif wave in (1, 3):
            warnings.append("ring modulator, noise or sync of ES2 replaced")
        values = {
            "type": MODERN,
            "octave": int(octave),
            "pitch": clamp(tune - 12 * octave, -7, 7),
            "param0": float(wave in (SYNC, 5)),
            "param1": float(wave in (1, 3) or wave > 5),
            "param2": float(wave in (DIGIWAVE, 4)),
            "param3": clamp(0.5 - max(wave - 6, 0) / 220, 0.03, 0.5),
            "param4": sync,
            "param5": detune,
            "param6": copies,
        }
        if wave == DIGIWAVE and not digiwave:
            values |= {"type": SINE_OSCILLATOR, "param0": 0, "param1": 0.0}
            values |= {"param2": 1, "param3": -60.0, "param4": 70.0}
        patch.set(**{f"a_osc{osc}_{k}": x for k, x in values.items()})
        patch.set(**{f"a_level_o{osc}": level(gain), f"a_mute_o{osc}": 0})

    if v[35] and free:
        tune = v[7] + v[8] / 100
        octave = clamp(round(tune / 12), -3, 3)
        values = {"type": SINE_OSCILLATOR, "octave": int(octave)}
        values |= {"pitch": tune - 12 * octave, "param0": 0, "param1": 0.0, "param2": 1}
        values |= {"param3": -60.0, "param4": 70.0, "param5": 0.0, "param6": 1}
        patch.set(**{f"a_osc{free}_{k}": x for k, x in values.items()})
        patch.set(**{f"a_level_o{free}": level(v[35]), f"a_mute_o{free}": 0})
    elif v[35]:
        warnings.append("sine level of ES2 ignored")

    if unison and not mode:
        voices = voices // 2
    patch.set(
        volume=0.0,
        polylimit=max(2, voices),
        a_polymode=(POLY, MONO, LEGATO)[mode],
        a_pitch=0.0,
        a_portamento=seconds(v[0]) if v[0] else -8.0,
        a_drift=clamp(analog, 0, 1) if copies == 1 else 0.0,
        a_pbrange_up=int(v[4]),
        a_pbrange_dn=int(v[5] or v[4]),
    )


def filters(patch: Patch, v: list[float]):
    blend = v[25]
    first = MODES[int(v[26])] if v[25] < 0.98 else (0, 0)
    second = SLOPES[3 if v[30] == 2 and v[31] else int(v[30])]
    if blend < -0.98:
        second = 0, 0
    patch.set(
        a_fb_config=PARALLEL if v[24] else SERIAL,
        a_f_balance=clamp(blend, -1, 1),
        a_level_pfg=24 * v[29],
    )
    for n, (kind, variant), position, resonance in (
        (1, first, v[27], v[28]),
        (2, second, v[32], v[33]),
    ):
        # from 20 Hz to 20 kHz, relative to 440 Hz
        frequency = 12 * math.log2(20 * 1000**position / 440)
        values = {
            "type": kind,
            "subtype": variant,
            "cutoff": clamp(frequency, -60, 70),
            "resonance": clamp(resonance, 0, 0.75),
            "envmod": 0.0,
            "keytrack": 0.0,
        }
        patch.set(**{f"a_filter{n}_{k}": x for k, x in values.items()})


def es2(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    v = plugin.values()
    patch = Patch(plugin.preset.rsplit(".", 1)[0] or "ES2")
    oscillators(patch, v, warnings)
    filters(patch, v)

    patch.set(
        a_pan=0.0,
        a_env2_attack=seconds(v[98]),
        a_env2_decay=seconds(v[99]),
        a_env2_sustain=clamp(v[101], 0, 1),
        a_env2_release=seconds(v[102]),
        a_env1_attack=seconds(v[105]),
        a_env1_decay=seconds(v[106]),
        a_env1_sustain=clamp(v[108], 0, 1),
        a_env1_release=seconds(v[109]),
        # same level as ES2 at the middle velocity
        a_vca_velsense=clamp(40 * math.log10(1 - v[104] / 2), -48, 0),
        a_vca_level=v[36] - 12 * v[29],
    )
    soft_attack(patch, "a_env2_attack", v)

    router = Router(patch, v, warnings)
    slots = [v[i : i + 5] for i in range(37, 87, 5)]
    slots = [s for s in slots if s[1] and (s[3] or (s[2] and s[4]))]
    # the rate of the LFO needs to know which ones are in use
    for source, target, via, low, high in sorted(
        slots, key=lambda s: s[1] == LFO1_RATE
    ):
        router.connect(int(source), int(target), int(via), low, high)

    if v[116]:
        patch.set(
            fx1_type=CHORUS,
            fx1_p0=-7.0,
            fx1_p1=clamp(math.log2(max(v[115], 0.01)), -7, 9),
            fx1_p2=clamp(0.0045 * v[116], 0, 1),
            fx1_p3=0.0,
            fx1_p6=0.5,
        )
    if v[112]:
        warnings.append("distortion of ES2 ignored")
    warnings.append("ES2 replaced with Surge XT, check its tone and level")
    return [patch.effect()]
