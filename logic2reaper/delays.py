"""
Replace delays with the QDelay VST3 plugin.
"""

import math
import struct

from .compressors import juce_state
from .song import Effect, Plugin, vst3

NOTES = (64, 32, 16, 8, 4, 2, 1)
MILLISECONDS = 0
# length of a note relative to the straight one, by value of the sync settings
FEELS = {1: 1.0, 2: 2 / 3, 3: 1.5}


def qdelay(params: dict[str, float]) -> Effect:
    # the right side follows the left one by default
    params = {"link": 0, "disable_clipping": 1} | params
    xml = "".join(f'<PARAM id="{k}" value="{v:g}"/>' for k, v in params.items())
    return vst3(
        "QDelay (Tilr)",
        "QDelay.vst3",
        51010048,
        "ABCDEF019182FAEB54696C727164656C",
        juce_state(f"<PluginState><PARAMETERS>{xml}</PARAMETERS></PluginState>"),
        inputs=2,
    )


def time(side: str, note: float, length: float, tempo: float) -> dict[str, float]:
    """
    Follow the tempo when the delay is a straight, triplet or dotted note, or almost.
    """
    rate = NOTES.index(int(note))
    for sync, feel in FEELS.items():
        if abs(length / feel - 1) < 0.01:
            return {f"sync_{side}": sync, f"rate_sync_{side}": rate}
    return milliseconds(side, 4 / note * length * 60000 / tempo)


def milliseconds(side: str, ms: float) -> dict[str, float]:
    return {f"sync_{side}": MILLISECONDS, f"rate_{side}": ms / 1000}


def mix(percent: float) -> dict[str, float]:
    """
    Logic fades from the dry signal to the wet one. In QDelay both are at their full
    level in the middle.
    """
    wet = percent / 100
    if wet <= 0.5:
        return {"mix": wet / (1 - wet) / 2, "out_gain": decibels(1 - wet)}
    return {"mix": 1 - (1 - wet) / wet / 2, "out_gain": decibels(wet)}


def decibels(gain: float) -> float:
    return 20 * math.log10(max(gain, 1e-6))


def filters(prefix: str, low_cut: float, high_cut: float) -> dict[str, float]:
    params: dict[str, float] = {}
    if low_cut > 20:
        params |= {f"{prefix}_band1_mode": 0, f"{prefix}_band1_freq": low_cut}
    if high_cut < 20000:
        params |= {f"{prefix}_band4_mode": 0, f"{prefix}_band4_freq": high_cut}
    return params


def stereo(plugin: Plugin, tempo: float, warnings: list[str]) -> Effect:
    """
    The length of the notes is from 0 to 100 in old versions, 50 is a straight one. It
    is a deviation in percents in the ones with two filters, after the other settings.
    """
    v = plugin.values()
    if len(v) >= 27:
        lengths = 1 + v[12] / 100, 1 + v[14] / 100
        high_cut, low_cut = (v[22] + v[24]) / 2, (v[23] + v[25]) / 2
    else:
        lengths = v[12] / 50, v[14] / 50
        high_cut, low_cut = v[8:10]
    if v[10]:
        params = time("l", v[11], lengths[0], tempo)
        params |= time("r", v[13], lengths[1], tempo)
    else:
        params = milliseconds("l", v[2]) | milliseconds("r", v[3])
    params |= mix((v[0] + v[1]) / 2)
    # there is one feedback for both sides, without any from one to the other
    params["feedback"] = min(sum(v[4:8]) / 200, 0.95)
    params |= filters("inputeq", low_cut, high_cut)
    if any(v[6:8]) or v[4] != v[5]:
        warnings.append(f"feedback of {plugin.name} is approximate")
    return qdelay(params)


def tape(plugin: Plugin, tempo: float, warnings: list[str]) -> Effect:
    """
    The filters are in the feedback loop.
    """
    v = plugin.values()
    if v[6]:
        params = time("l", v[7], 1, tempo) | time("r", v[7], 1, tempo)
    else:
        params = milliseconds("l", v[1]) | milliseconds("r", v[1])
    params |= mix(v[0]) | {"feedback": min(v[3] / 100, 0.95)}
    params |= filters("decayeq", v[5], v[4])
    params |= {"mod_rate": v[10], "mod_depth": v[11] / 100}
    if v[8] != 50:
        warnings.append(f"groove of {plugin.name} ignored")
    return qdelay(params)


def samples(plugin: Plugin) -> list[Effect]:
    """
    Sample Delay. Older versions store the number of samples of each side as integers,
    followed by their range.
    """
    start = plugin.data.find(b"DLY1")
    if start < 0:
        left, right = plugin.values()[:2]
    else:
        left, _, _, right = struct.unpack_from(">4I", plugin.data, start + 32)
    if left == right == 0:
        return []
    # QDelay cannot be shorter than 1 ms, keep the difference
    shift = max(0, 1 - min(left, right) / 44.1)
    params = milliseconds("l", left / 44.1 + shift)
    params |= milliseconds("r", right / 44.1 + shift)
    return [qdelay(params | {"mix": 1, "feedback": 0})]


def designer(plugin: Plugin, tempo: float, warnings: list[str]) -> Effect:
    """
    Delay Designer has up to 26 taps. Only evenly spaced ones can become a feedback.
    The layout of the settings is deduced from a single song: the time, the level and
    the high cut of a tap are the values 0, 2 and 14 of each group.
    """
    v = plugin.values()
    taps = []
    for i in range(20, len(v) - 14, 22):
        if v[i] <= (taps[-1][0] if taps else 0):
            break
        taps.append((v[i], v[i + 2], v[i + 14]))
    if len(taps) < 2:
        raise ValueError("less than two taps")
    times, levels, cuts = zip(*taps)
    first = times[0]
    if any(abs(t / first - i) > 0.05 for i, t in enumerate(times, 1)):
        raise ValueError("the taps are not evenly spaced")
    slope = (levels[-1] - levels[0]) / (len(taps) - 1)
    quarter = 60000 / tempo
    note = min(NOTES, key=lambda n: abs(4 / n * quarter - first))
    length = first / (4 / note * quarter)
    params = time("l", note, length, tempo) | time("r", note, length, tempo)
    params |= {"mix": 1, "out_gain": max(-18, min(18, v[4] + levels[0]))}
    params["feedback"] = min(10 ** (slope / 20), 0.95)
    # the first tap is filtered once and the last one as many times as there are taps
    params |= filters("decayeq", 20, cuts[len(cuts) // 2])
    warnings.append(f"taps of {plugin.name} replaced with a feedback, without pan")
    return qdelay(params)


def modulation(plugin: Plugin, warnings: list[str]) -> Effect:
    """
    A very short delay, from a flanger to a chorus. Its times are a guess.
    """
    v = plugin.values()
    feedback, length, rate, intensity, wet = v[0], v[1], v[4], v[5], v[7]
    ms = 1 + length / 5
    params = milliseconds("l", ms) | milliseconds("r", ms) | mix(wet)
    params |= {"feedback": max(-0.95, min(0.95, feedback / 100))}
    params |= {"mod_rate": rate, "mod_depth": intensity / 100}
    warnings.append(f"times of {plugin.name} are a guess")
    return qdelay(params)
