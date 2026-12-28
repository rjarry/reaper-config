"""
Replace the equalizers, the limiter and the gate of Logic with the ones of REAPER.
"""

import math
import os
import struct

from .song import Effect, Plugin

# types of bands in ReaEQ
LOW_SHELF, HIGH_SHELF, HIGH_CUT, LOW_CUT, BELL = 0, 1, 3, 4, 8

# Channel EQ has 8 bands with 4 settings each: enabled, frequency, gain, Q. The
# first and last ones are cuts, with the order of the filter instead of a gain.
BANDS = (LOW_CUT, LOW_SHELF, BELL, BELL, BELL, BELL, HIGH_SHELF, HIGH_CUT)
MASTER_GAIN = 32
# not understood, with their usual value
UNKNOWN = {33: 0, 36: 0}


def bandwidth(q: float) -> float:
    """
    Octaves of a bell or a cut in ReaEQ, measured on its frequency response.
    """
    return max(0.01, min(4, 2 / math.log(2) * math.asinh(1 / (2 * q))))


def cut(kind: int, freq: float, order: int, q: float) -> list[tuple]:
    """
    ReaEQ only has cuts of the second order, chain them to make steeper ones.
    """
    count = max(1, order // 2)
    bands = []
    for i in range(count):
        butterworth = 1 / (2 * math.cos(math.pi * (2 * i + 1) / (4 * count)))
        bands.append((kind, freq, 1.0, bandwidth(butterworth * q * math.sqrt(2))))
    return bands


def frequency(freq: float) -> float:
    """
    Parameter of ReaEQ for the frequency of a band. Its scale was measured.
    """
    return math.log(1 + 400 * (freq - 20) / 23980) / math.log(401)


def equalizer(plugin: Plugin, warnings: list[str]) -> Effect:
    values = plugin.values()
    bands: list[tuple] = []
    envelopes = {}
    automation = dict(plugin.automation)
    for i, kind in enumerate(BANDS):
        first = len(bands)
        enabled, freq, gain, q = values[4 * i : 4 * i + 4]
        if not enabled:
            continue
        if kind in (LOW_CUT, HIGH_CUT):
            bands += cut(kind, freq, int(gain), q)
            if gain % 2:
                warnings.append(f"slope of the {freq:.0f} Hz cut is different")
        elif gain:
            # ReaEQ does not have shelves with a higher Q
            width = min(4, 0.7 / q) if kind != BELL else bandwidth(q)
            bands.append((kind, freq, 10 ** (gain / 20), width))
        if points := automation.pop(4 * i + 1, None):
            for band in range(first, len(bands)):
                envelopes[3 * band] = [
                    (t, frequency(20 * 1000 ** (v / 127))) for t, v in points
                ]
    if automation:
        warnings.append("some automation of the equalizer is ignored")
    if any(values[i] != usual for i, usual in UNKNOWN.items()):
        warnings.append("some settings of the equalizer are ignored")
    effect = reaeq(bands, values[MASTER_GAIN])
    effect.envelopes = envelopes
    return effect


def gain(plugin: Plugin, warnings: list[str]) -> Effect:
    values = plugin.values()
    if any(values[1:4]):
        warnings.append("only the level of Gain is converted")
    return reaeq([], values[0])


def distortion(plugin: Plugin) -> list[Effect]:
    """
    The curve is a guess: the sound is rounded in the last 6 dB.
    """
    drive, tone, output = plugin.values()[:3]
    clip = Effect("JS: Distortion", "guitar/distortion", sliders=[drive, 1, -6, 2])
    bands = cut(HIGH_CUT, tone, 2, math.sqrt(0.5)) if tone < 20000 else []
    return [clip, reaeq(bands, output)]


def reaeq(bands: list[tuple], gain: float) -> Effect:
    state = struct.pack("<2I", 33, len(bands))
    for kind, freq, factor, width in bands:
        state += struct.pack("<2I3dB", kind, 1, freq, factor, width, 1)
    master = 10 ** (gain / 20)
    state += struct.pack("<2I2d2I", 1, 1, master, 0, 0, 0x10002)
    ident = "<56535472656571726561657100000000>"
    return Effect("VST: ReaEQ (Cockos)", "reaeq.vst.so", 1919247729, ident, state)


def reaverb(path: str, dry: float, wet: float) -> Effect:
    """
    Convolution with an audio file. A relative path starts from the folder of the
    project.
    """
    # pre-reverb, FFT size, width, pan, latency modes and version
    state = struct.pack("<I8fI", 0xC1100000, wet, dry, 0, 1, 1, 0.5, 1, 1, 0x40000000)
    ident = "<56535472657662726561766572620000>"
    return Effect(
        "VST: ReaVerb (Cockos)",
        "reaverb.vst.so",
        1919252066,
        ident,
        state,
        impulse=path,
    )


def impulse(path: str) -> bytes:
    data = struct.pack("<i", 60) + os.fsencode(path) + b"\0"  # 60 dB noise floor
    return b"FILELDR\0" + struct.pack("<i", len(data)) + data


def limit(threshold: float, ceiling: float) -> Effect:
    """
    The release of ReaLimit is a speed and not a time, keep its default value.
    """
    release = 0.17779  # 15 dB per second
    state = struct.pack("<2I2d2IQd", 3, 0, threshold, ceiling, 2, 2, 0, release)
    ident = "<565354726C6D747265616C696D697400>"
    return Effect("VST: ReaLimit (Cockos)", "realimit.vst.so", 1919708532, ident, state)


def limiter(plugin: Plugin) -> Effect:
    gain, _, _, _, output = plugin.values()[:5]
    return limit(-gain, output)


def gate(
    threshold: float,
    hysteresis: float,
    floor: float,
    attack: float,
    hold: float,
    release: float,
    lookahead: float = 0,
    band: tuple[float, float] = (0, 20000),
) -> Effect:
    """
    ReaGate always closes completely. Mix the input with it to stop at the floor.
    Only the sound inside of the band opens the gate.
    """
    low, high = band
    dry = 10 ** (floor / 20) if floor > -100 else 0
    state = struct.pack(
        "<2I21f",
        *(0xDEADBEEF, 0xDEADF00D),
        *(10 ** (threshold / 20), attack / 500, release / 5000),
        *(lookahead / 250, hold / 1000, high / 20000, low / 20000),
        *(0, 0, dry, 1 - dry, 0, 10 ** (hysteresis / 20)),
        *(0, 0, 0, 69 / 127, 0, 0, 0, 0),
    )
    ident = "<56535472656774726561676174650000>"
    return Effect(
        "VST: ReaGate (Cockos)",
        "reagate.vst.so",
        1919248244,
        ident,
        state,
        inputs=4,
        chunk=False,
    )


def noise_gate(plugin: Plugin, warnings: list[str]) -> Effect:
    values = plugin.values()
    threshold, hysteresis, floor, attack, hold, release, high, low, ahead = values[:9]
    if any(values[9:]):
        warnings.append("some settings of the gate are ignored")
    band = (low, high)
    return gate(threshold, hysteresis, floor, attack, hold, release, ahead, band)
