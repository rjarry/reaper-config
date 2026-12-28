"""
Replace equalizers modeled after analog ones with the Multi-Q and PultEQFx VST3 plugins.
"""

import json
import struct

from . import cockos
from .cockos import BELL, HIGH_CUT, HIGH_SHELF, LOW_CUT, LOW_SHELF
from .compressors import digital, makeup, properties, state, waves
from .song import Effect, Plugin, vst3

BRITISH = 2

# Bands of the British mode with the frequencies that they accept. The shelves also
# take the ones that are a bit out of their range.
BANDS = {
    "hpf": (LOW_CUT, 20, 500),
    "lf": (LOW_SHELF, 20, 480),
    "lm": (BELL, 200, 2500),
    "hm": (BELL, 600, 7000),
    "hf": (HIGH_SHELF, 1500, 20000),
    "lpf": (HIGH_CUT, 3000, 20000),
}
LIMITS = {"lf": (30, 480), "hf": (1500, 16000)}

LOW_BOOST = (20, 30, 60, 100)
HIGH_BOOST = ("3k", "4k", "5k", "8k", "10k", "12k", "16k")
HIGH_CUTS = ("5k", "10k", "20k")
MID_LOW = (200, 300, 500, 700, 1000)
MID_DIP = (200, 300, 500, 700, 1000, 1500, 2000, 3000, 4000, 5000, 7000)
MID_HIGH = (1500, 2000, 3000, 4000, 5000)


def british(bands: list[tuple], gain: float) -> list[Effect]:
    """
    Multi-Q has two bells. The bands that it cannot have, such as narrow bells, go to
    ReaEQ after it.
    """
    params = {"eq_type": BRITISH, "british_output_gain": max(-12, min(12, gain))}
    others: list[tuple] = []
    for kind, freq, q, level in bands:
        for name, (accepted, low, high) in BANDS.items():
            free = f"british_{name}_freq" not in params
            wide = kind != BELL or 0.4 <= q <= 4
            if free and kind == accepted and low <= freq <= high and wide:
                break
        else:
            if kind in (LOW_CUT, HIGH_CUT):
                others += cockos.cut(kind, freq, 2, 0.7071)
            else:
                width = cockos.bandwidth(q) if kind == BELL else 1
                others.append((kind, freq, 10 ** (level / 20), width))
            continue
        low, high = LIMITS.get(name, (low, high))
        params[f"british_{name}_freq"] = max(low, min(high, freq))
        if kind in (LOW_CUT, HIGH_CUT):
            params[f"british_{name}_enabled"] = 1
        else:
            params[f"british_{name}_gain"] = level
        if kind == BELL:
            params[f"british_{name}_q"] = q
    return with_others(multi_q(params), others)


def multi_q(params: dict[str, float]) -> Effect:
    return vst3(
        "Multi-Q (Dusk Audio)",
        "Multi-Q.vst3",
        1501462772,
        "5653544D756C516D756C74692D710000",
        state("MultiQ", params),
        inputs=2,
    )


def with_others(effect: Effect, bands: list[tuple]) -> list[Effect]:
    return [effect, cockos.reaeq(bands, 0)] if bands else [effect]


# Bands of the digital mode of Multi-Q which accept a kind of band, with their shape.
# The slots 3 to 6 are bells by default.
SLOTS = {
    LOW_CUT: ((1, None), (2, 2)),
    HIGH_CUT: ((8, None), (7, 2)),
    LOW_SHELF: ((2, 0),),
    HIGH_SHELF: ((7, 0),),
    BELL: ((3, 0), (4, 0), (5, 0), (6, 0), (2, 1), (7, 1)),
}


def waves_eq(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Q10 and REQ, and their variants with less bands. They store the bands of both sides,
    then their gains. The type of the bands is deduced from their settings.
    """
    v = waves(plugin)
    if plugin.name.startswith("REQ"):
        count = 6
        kinds = [(BELL, LOW_SHELF, LOW_CUT)] + [(BELL,)] * 4
        kinds.append((BELL, HIGH_SHELF, HIGH_CUT))
    else:
        count = 10
        kinds = [(BELL, LOW_SHELF, HIGH_SHELF, HIGH_CUT, LOW_CUT)] * count
    left, right = v[: 5 * count], v[5 * count : 10 * count]
    if "(s)" in plugin.name and left != right:
        warnings.append(f"right side of {plugin.name} ignored")
    params: dict[str, float] = {"master_gain": max(-24, min(24, v[10 * count]))}
    bands = []
    for i in range(count):
        enabled, shape, gain, freq, q = left[5 * i : 5 * i + 5]
        kind = kinds[i][int(shape)]
        if enabled and (gain or kind in (LOW_CUT, HIGH_CUT)):
            bands.append((kind, min(freq, 20000), q, gain))
    # shelves and cuts first, they have fewer slots
    bands.sort(key=lambda band: band[0] == BELL)
    others: list[tuple] = []
    for kind, freq, q, gain in bands:
        q = q if kind == BELL else 0.7071
        for slot, shape in SLOTS[kind]:
            if f"band{slot}_freq" not in params:
                break
        else:
            width = cockos.bandwidth(q) if kind == BELL else 1
            others.append((kind, freq, 10 ** (gain / 20), width))
            continue
        params |= {f"band{slot}_freq": freq, f"band{slot}_q": q}
        params[f"band{slot}_enabled"] = 1
        if shape is not None:
            params[f"band{slot}_shape"] = shape
        if kind not in (LOW_CUT, HIGH_CUT):
            params[f"band{slot}_gain"] = gain
    return with_others(multi_q(params), others)


def fat(plugin: Plugin) -> list[Effect]:
    """
    The bands 1, 2, 4 and 5 have two shapes. The Q of a cut or shelf is not used.
    """
    v = list(plugin.values()[:25])
    v.insert(11, 0)  # the band 3 is always a bell
    shapes = [(LOW_SHELF, LOW_CUT), (BELL, LOW_SHELF), (BELL, BELL)]
    shapes += [(BELL, HIGH_SHELF), (HIGH_SHELF, HIGH_CUT)]
    bands = []
    for i, shape in enumerate(shapes):
        enabled, second, freq, q, gain = v[5 * i : 5 * i + 5]
        kind = shape[bool(second)]
        if enabled and (gain or kind in (LOW_CUT, HIGH_CUT)):
            bands.append((kind, freq, q, gain))
    return british(bands, v[25])


def strip(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    URS Strip Pro. The names of the settings are in the ones of its Pro Tools version.
    The ratio is the number of a step, from 0 to 30. The step 10 is the default, assume
    that it is 4:1.
    """
    data = properties(plugin)["data"]
    (count,) = struct.unpack_from(">I", data, 8)
    v = dict(struct.unpack_from(">If", data, 12 + 8 * i) for i in range(count))
    effects = []
    if v[12] and v[8] < 0:
        warnings.append(f"levels of the compressor of {plugin.name} are approximate")
        threshold, ratio = v[8], 1.5 * (4 / 1.5) ** ((v[9] - 1) / 9)
        gain = v[10] + makeup(threshold, ratio, -12)
        effects.append(digital(threshold, ratio, v[5], v[6], gain, knee=v[7]))
    bands: list[tuple] = []
    # otherwise, the filters are for the side chain of the compressor
    if v[19] != 1 and v[20]:
        if v[14]:
            bands.append((LOW_CUT, v[13], 0, 0))
        if v[16]:
            bands.append((HIGH_CUT, v[15], 0, 0))
    low = BELL if v[25] else LOW_SHELF
    high = BELL if v[41] else HIGH_SHELF
    # number of the setting that enables the band, then the one of its gain
    for kind, enabled, i in (
        (low, 26, 22),
        (BELL, 31, 28),
        (BELL, 36, 33),
        (high, 42, 38),
    ):
        if v[43] and v[enabled] and round(v[i], 1):
            bands.append((kind, v[i + 1], v[i + 2], v[i]))
    return effects + (british(bands, 0) if bands else [])


def pultec(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    UAD Pultec and Pultec-Pro. They store a bank of presets with the position of the
    knobs, from 0 to 1. The second one also has an equalizer for the mids.
    """
    plist = properties(plugin)
    pro = plist["subtype"] == int.from_bytes(b"B3AU")
    count = 17 if pro else 10
    offset = 52 + (40 + 4 * count) * plist["program_num"]
    v = struct.unpack_from(f"<{count}f", plist["data"], offset)
    warnings.append(f"levels of {plugin.name} are approximate")
    params: dict[str, dict] = {
        "lofreq": {"string": str(LOW_BOOST[round(3 * v[2])])},
        "hifreq": {"string": HIGH_BOOST[round(6 * v[5])]},
        "hiafreq": {"string": HIGH_CUTS[round(2 * v[7])]},
        "eqin": {"bool": bool(v[8])},
    }
    knobs = {"loboost": 0, "loatten": 1, "bandw": 3, "hiboost": 4, "hiatten": 6}
    params |= {name: {"f32": round(10 * v[i], 3)} for name, i in knobs.items()}
    data = json.dumps({"version": "0.13.0", "params": params, "fields": {}})
    effect = vst3(
        "PultEQFx (BurningTreeC)",
        "PultEQFx.vst3",
        953707560,
        "50756C74455146782D4254432D303031",
        data.encode(),
        inputs=2,
    )
    if not pro or not v[16]:
        return [effect]
    # up to 10, -10 and 8 dB on the hardware
    mids = [
        (MID_LOW[round(4 * v[10])], 10 * v[11]),
        (MID_DIP[round(10 * v[12])], -10 * v[13]),
        (MID_HIGH[round(4 * v[14])], 8 * v[15]),
    ]
    width = cockos.bandwidth(1)
    bands = [(BELL, freq, 10 ** (gain / 20), width) for freq, gain in mids if gain]
    return with_others(effect, bands)
