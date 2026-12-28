"""
Replace the electric pianos of Logic with ToneWerk.
"""

import math
from itertools import pairwise

from .compressors import state
from .song import Effect, Plugin, vst3

MARK1, MARK2, MARK5, SPARKLE_TOP, WURLITZER, CLAVINET = 0, 1, 2, 5, 6, 8

# Models of EVP88, deduced from the presets of Logic that use them: 0 is Suitcase,
# 1 is Stage, 5 is Crystal Piano, 6 is Wurlitzer and 8 is Funk Piano, which Logic
# lists with the Wurlitzer ones. The other ones are guesses.
MODELS = (
    MARK1,
    MARK2,
    MARK5,
    MARK5,
    MARK5,
    SPARKLE_TOP,
    WURLITZER,
    WURLITZER,
    WURLITZER,
)

# input gain in dB of the drive of ToneWerk, by position of the knob in %
DRIVE = ((0, 1), (5, 10), (23.5, 25), (34, 50))


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def drive(gain: float) -> float:
    if gain <= 0:
        return 0
    for (x0, y0), (x1, y1) in pairwise(DRIVE):
        if gain <= x1:
            break
    return y0 + (gain - x0) * (y1 - y0) / (x1 - x0)


def tone(frequency: float) -> float:
    """
    The drive of ToneWerk has no tone control: attenuate the treble by 2 dB per octave.
    """
    return -2 * max(0, math.log2(10000 / frequency))


def tonewerk(params: dict[str, float]) -> Effect:
    return vst3(
        "ToneWerk (Michi71)",
        "ToneWerk.vst3",
        209266111,
        "ABCDEF019182FAEB4D693731546E576B",
        state("ToneWerk", params),
        inputs=0,
    )


def evp88(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Decay, damper noise, stretch tuning and stereo spread have no equivalent. The
    effects of the bell, drive tone and chorus knobs are estimates.
    """
    v = plugin.values()
    tremolo = v[18] > 0 and v[19] > 0
    if tremolo and v[20] < 90:
        warnings.append("mono tremolo of EVP88 replaced with an automatic pan")
    # range of the volume in dB, the one of ToneWerk is 80 dB at the maximum depth
    swing = -20 * math.log10(1 - min(v[19], 99.99) / 100)
    warnings.append("EVP88 replaced with ToneWerk, check its tone and level")
    return [
        tonewerk(
            {
                "instrument": MODELS[int(v[0])],
                "volume": clamp(20 * math.log10(max(v[10], 0.01) / 0.5), -48, 12),
                "tune": v[9],
                "humanize": 0,
                "voicing_hardness": clamp(10 * (v[3] - 1), -200, 200),
                "voicing_damper_release": clamp(v[2] - 100, -90, 300),
                "fx_on": 1,
                "fx_drive": drive(v[13]),
                "fx_bass": clamp(v[12], -15, 15),
                "fx_mid": 0,
                "fx_treble": clamp(v[11] + tone(v[14]), -15, 15),
                "pan_on": int(tremolo),
                "pan_rate": clamp(v[18], 0.1, 20),
                "pan_depth": 100 * math.sqrt(swing / 80),
                "comp_on": 0,
                "chorus_on": int(v[21] > 0),
                "chorus_rate": clamp(v[26], 0.2, 20),
                "chorus_depth": 3 * v[21] / 100,
                "phaser_on": int(v[15] > 0),
                "phaser_rate": clamp(v[15], 0.1, 10),
                "phaser_depth": 60,
                "delay_on": 0,
            }
        )
    ]


def evd6(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    ToneWerk has a single model of clavinet, without the pickup positions, the filter
    switches, the wah and the modulation of EVD6.
    """
    v = plugin.values()
    warnings.append("EVD6 replaced with ToneWerk, check its tone and level")
    return [clavinet(decay=v[8], ratio=v[45], gain=v[39], cutoff=v[40])]


def clav(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    EVD6 with more settings. It only plays the part of a guitar, before an amplifier:
    leave the distortion to the latter.
    """
    v = plugin.values()
    warnings.append("Clav replaced with ToneWerk, check its tone and level")
    if v[50] > 0:
        warnings.append("drive of Clav ignored")
    return [clavinet(decay=v[9], ratio=v[49])]


def clavinet(
    decay: float, ratio: float, gain: float = 0, cutoff: float = 10000
) -> Effect:
    ratio = max(1, ratio)
    return tonewerk(
        {
            "instrument": CLAVINET,
            "humanize": 0,
            "voicing_decay": clamp(10 * decay, -90, 300),
            "fx_on": 1,
            "fx_drive": drive(gain),
            "fx_bass": 0,
            "fx_mid": 0,
            "fx_treble": tone(cutoff) if gain > 0 else 0,
            "pan_on": 0,
            "comp_on": int(ratio > 1),
            "comp_amount": 100 * (1 - 1 / ratio),
            "chorus_on": 0,
            "phaser_on": 0,
            "delay_on": 0,
        }
    )
