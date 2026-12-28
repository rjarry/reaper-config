"""
Replace compressors with the Multi-Comp and Unfairboy VST3 plugins.
"""

import math
import plistlib
import struct
from collections.abc import Callable
from xml.etree import ElementTree

from . import cockos
from .song import Effect, Plugin, vst3

# modes of Multi-Comp
OPTO, VCA, STUDIO_FET, DIGITAL, MULTIBAND = 0, 2, 4, 6, 7
# mode of Unfairboy
VINTAGE = 2

# position of the settings of the Compressor of Logic
LOOK = [
    "threshold",
    "ratio",
    "attack",
    "release",
    "gain",
    "knee",
    "auto_release",
    "auto_gain",
]
LIMITER, SIDE_CHAIN_FILTER, MIX = slice(11, 13), 15, 24


def state(tag: str, params: dict[str, float]) -> bytes:
    """
    The plugins use the default value of missing parameters.
    """
    xml = "".join(f'<PARAM id="{k}" value="{v:g}"/>' for k, v in params.items())
    return juce_state(f"<{tag}>{xml}</{tag}>")


def juce_state(xml: str) -> bytes:
    """
    See AudioProcessor::copyXmlToBinary() in JUCE.
    """
    data = f'<?xml version="1.0" encoding="UTF-8"?> {xml}'.encode() + b"\0"
    return struct.pack("<2I", 0x21324356, len(data) - 1) + data


def multi_comp(params: dict[str, float]) -> Effect:
    return vst3(
        "Multi-Comp (Dusk Audio)",
        "Multi-Comp.vst3",
        80803335,
        "5653544D75436F6D756C74692D636F6D",
        state("UniversalCompressor", params),
        inputs=4,
    )


def unfairboy(params: dict[str, float]) -> Effect:
    """
    The settings are the same on both channels.
    """
    both = {"thr", "ratio", "atk", "rel", "relMode", "mk"}
    params = {
        key + channel: value
        for key, value in params.items()
        for channel in (("A", "B") if key in both else ("",))
    }
    return vst3(
        "Unfairboy 067 (Unfairboy Audio)",
        "Unfairboy-067.vst3",
        1605975059,
        "ABCDEF019182FAEB54776D75546D7531",
        state("TwinMuState", params),
        inputs=4,
    )


def digital(
    threshold: float,
    ratio: float,
    attack: float,
    release: float,
    gain: float = 0,
    knee: float = 6,
    mix: float = 100,
    adaptive: bool = False,
) -> Effect:
    """
    The mode of Multi-Comp which has all settings in dB and milliseconds.
    """
    return multi_comp(
        {
            "mode": DIGITAL,
            "digital_threshold": threshold,
            "digital_ratio": min(100, ratio),
            "digital_attack": max(0.01, attack),
            "digital_release": max(1, release),
            "digital_output": max(-24, min(24, gain)),
            "digital_knee": knee,
            "digital_mix": mix,
            "digital_adaptive": int(adaptive),
            "oversampling": 0,
        }
    )


def makeup(threshold: float, ratio: float, level: float = 0) -> float:
    """
    Gain that restores the volume of a signal of this level.
    """
    return max(0, level - threshold) * (1 - 1 / ratio)


def logic(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The first six settings are certain. Automatic gain is never used together with
    a positive gain in older songs, which tells it apart from automatic release.
    The width of the knee is a guess.
    """
    values = plugin.values()
    v = dict(zip(LOOK, values))
    gain = v["gain"]
    if v["auto_gain"]:
        level = 0.0 if v["auto_gain"] == 1 else -12
        gain += makeup(v["threshold"], v["ratio"], level)
    recent = len(values) > MIX
    if recent and values[SIDE_CHAIN_FILTER]:
        warnings.append("filter of the compressor side chain ignored")
    effects = [
        digital(
            v["threshold"],
            v["ratio"],
            v["attack"],
            v["release"],
            gain,
            12 * v["knee"],
            values[MIX] if recent else 100,
            v["auto_release"] == 1,
        )
    ]
    if recent:
        level, enabled = values[LIMITER]
        if enabled:
            effects.append(cockos.limit(level, level))
    return effects


def silver(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The gain is always automatic. It was measured on three tracks of a song, by
    comparison with the bounce.
    """
    threshold, ratio, attack, release = plugin.values()[:4]
    gain = 0.8 * makeup(threshold, ratio)
    return [digital(threshold, ratio, attack, release, gain)]


def properties(plugin: Plugin) -> dict:
    start = plugin.data.find(b"<?xml")
    end = plugin.data.find(b"</plist>")
    if start < 0 or end < 0:
        raise ValueError("settings not found")
    return plistlib.loads(plugin.data[start : end + 8])


def waves(plugin: Plugin) -> list[float]:
    """
    Return the current settings, in the units of the user interface.
    """
    data = properties(plugin)["WavesData"]
    setup = data[16:20].replace(b"set", b"SETUP_")  # setA or setB
    start = data.find(b'Setup="' + setup)
    start = data.find(b'"RealWorld">', start) + 12
    text = data[start : data.find(b"<", start)]
    return [0.0 if x == b"*" else float(x) for x in text.split()]


def renaissance(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    v = waves(plugin)
    return [digital(v[1], v[9], v[8], v[0], v[2])]


def c1(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The compressor and the gate can both work on the band of the filter only. The
    gate has an expander mode, used to make quiet sounds louder with a high floor.
    """
    v = waves(plugin)
    split = 2
    effects = []
    hold, attack, release, floor, threshold, close, expander = v[0], *v[2:8]
    level = 20 * math.log10(floor) if floor > 0 else -100
    comp_attack, comp_release, _, comp_threshold, ratio, gain = v[14:20]
    output = v[25]
    if v[20] or v[24]:
        warnings.append(f"some settings of {plugin.name} are ignored")

    # type, frequency and Q of the filter, compressor, expander
    sliders = [*v[34:37], 0, 1, 2, 50, 0, -100, 0, 2, 30, 0]
    if threshold > -100 and expander and v[37] == split:
        sliders[8:12] = threshold, level, attack, release
    elif threshold > -100 and (expander or v[37] == split):
        warnings.append(f"gate of {plugin.name} ignored")
    elif threshold > -100:
        times = (attack, hold, release)
        effects.append(cockos.gate(threshold, close - threshold, level, *times))
    if v[23] == split:
        sliders[3:8] = comp_threshold, ratio, comp_attack, comp_release, gain
        ratio = 1
        gain = 0
        sliders[12] = output
        output = 0
    if sliders[4] != 1 or sliders[7] or sliders[8] > -100:
        file = "reaper-config/band-dynamics.jsfx"
        effects.append(Effect("JS: Band dynamics", file, sliders=sliders))
    if ratio != 1 or gain or output:
        gain += output
        effects.append(digital(comp_threshold, ratio, comp_attack, comp_release, gain))
    return effects


def vox(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    RVox is a gentle expander, a compressor with a soft knee and a limiter. It only
    has a threshold and compensates the gain. The ratio is a guess.

    The digital mode of Multi-Comp does not compress below its threshold, whatever
    its knee. Use the classic VCA one which also follows the average level.
    """
    effects = []
    threshold, gate, release, *_, gain = waves(plugin)
    if gate > -80:
        warnings.append(f"gate of {plugin.name} is approximate")
        effects.append(cockos.gate(gate, -3, -12, 1, 50, 130))
    ratio = 2
    params = {
        "mode": VCA,
        "vca_threshold": max(-38, threshold),
        "vca_ratio": ratio,
        "vca_attack": 1,
        "vca_release": max(10, release),
        "vca_overeasy": 1,
        "vca_output": max(-20, min(20, makeup(threshold, ratio) + gain)),
        "oversampling": 0,
    }
    return effects + [multi_comp(params), cockos.limit(gain, gain)]


def mjuc(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Klanghelm MJUC jr. Its knobs go from 0 to 48 dB and from -12 to 36 dB. The
    relation between the first one and the threshold is an estimate.

    The other settings of Unfairboy are tuned by ear to get a similar tone. MJUC jr
    does not have a high pass filter on its side chain.
    """
    warnings.append(f"levels of {plugin.name} are approximate")
    text = properties(plugin)["jucePluginState"][8:].rstrip(b"\0")
    knobs = {k: float(v) for k, v in ElementTree.fromstring(text).attrib.items()}
    drive = 5.5
    params = {
        "mode": VINTAGE,
        "inGain": drive,
        "thr": max(-60, min(0, drive - 8 - 48 * knobs["Compress"])),
        "outGain": max(-24, min(24, 48 * knobs["Makeup"] - 12 - drive)),
        "ratio": 3.2,
        "knee": 12,
        "tube": 44,
        "xfmr": 40,
        "scFilter": 1,  # high pass
        "scFreq": 200,
        "limOn": 1,
        "softClip": 1,
        "bypass": knobs["Bypass"],
    }
    match round(2 * knobs["Timing"]):
        case 0:  # fast
            params["relMode"] = 2
        case 1:  # slow
            params |= {"relMode": 0, "atk": 30, "rel": 800}
        case 2:  # fast attack, automatic release
            params |= {"relMode": 1, "atk": 1}
    return [unfairboy(params)]


def blockfish(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    All knobs go from 0 to 100, the response and the output are neutral at 50. The
    output is saturated. Its gain was measured on the bounce of a song, the rest is
    an estimate.
    """
    data = properties(plugin)["data"]
    compression, response, optical, output = (
        struct.unpack_from(">f", data, 16 + 8 * i)[0] for i in range(4)
    )
    boost = 12 * (output - 50) / 50
    effects = []
    if compression:
        warnings.append(f"levels of {plugin.name} are approximate")
        threshold, ratio = -0.3 * compression, 1 + compression / 25
        gain = min(0, boost)
        if optical:
            params = {
                "mode": OPTO,
                "opto_peak_reduction": compression,
                "opto_gain": 50 + (makeup(threshold, ratio) + gain) / 0.8,
                "oversampling": 0,
            }
            effects.append(multi_comp(params))
        else:
            speed = 10 ** ((response - 50) / 50)
            gain += makeup(threshold, ratio)
            effects.append(digital(threshold, ratio, 10 * speed, 150 * speed, gain))
    clipper = [max(0, min(9, boost)), 0]
    effects.append(Effect("JS: Soft Clipper", "schwa/soft_clipper", sliders=clipper))
    return effects


# The plugins of UAD only store the position of the knobs, from 0 to 1. The levels
# below are estimates.


def uad(plugin: Plugin, count: int) -> tuple[float, ...]:
    return struct.unpack(f">{count}f", properties(plugin)["data"][-4 * count :])


def fet(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    UAD 1176LN. Input and output are at 0.5 and 0.625 by default.
    """
    warnings.append(f"levels of {plugin.name} are approximate")
    gain, output, attack, release, ratio, _ = uad(plugin, 6)
    params = {
        "mode": STUDIO_FET,
        "fet_input": max(-20, 60 * (gain - 0.5)),
        "fet_output": max(-20, 48 * (output - 0.625)),
        "fet_attack": 0.8 * (0.02 / 0.8) ** attack,
        "fet_release": 1100 * (50 / 1100) ** release,
        "fet_ratio": round(4 * ratio),
    }
    return [multi_comp(params)]


def opto(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    UAD LA2A. The gain is at 0.4 by default.
    """
    warnings.append(f"levels of {plugin.name} are approximate")
    reduction, gain, *_ = uad(plugin, 5)
    params = {
        "mode": OPTO,
        "opto_peak_reduction": 100 * reduction,
        "opto_gain": 50 + 50 * (gain - 0.4),  # 0.8 dB per unit, none at 50
        "oversampling": 0,
    }
    return [multi_comp(params)]


def fairchild(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    UAD Fairchild 670. The settings are a bank of presets. The input gain of most
    of them is at 0.25.
    """
    warnings.append(f"levels of {plugin.name} are approximate")
    plist = properties(plugin)
    values = struct.unpack_from("<6f", plist["data"], 52 + 112 * plist["program_num"])
    params = {
        "mode": VINTAGE,
        "inGain": 20 * (values[1] - 0.25),
        "thr": -30 * values[3],
        "relMode": 2 + round(5 * values[5]),  # after two variable modes
    }
    return [unfairboy(params)]


def multipressor(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The bands go from the highest to the lowest one. The order of the settings is deduced
    from their values in two presets.
    """
    v = plugin.values()
    if v[0] != 4:
        raise ValueError(f"{v[0]:g} bands not supported")
    warnings.append("expanders of Multipress ignored")
    params: dict[str, float] = {"mode": MULTIBAND, "oversampling": 0}
    for i, band in enumerate(("high", "highmid", "lowmid", "low")):
        freq, release, _, _, _, threshold, ratio, gain, _, attack, on = v[
            2 + 11 * i : 13 + 11 * i
        ]
        if i < 3:
            params[f"mb_crossover_{3 - i}"] = freq
        params |= {
            f"mb_{band}_threshold": threshold,
            f"mb_{band}_ratio": ratio if on else 1,
            f"mb_{band}_attack": attack,
            f"mb_{band}_release": release,
            f"mb_{band}_makeup": gain,
        }
    return [multi_comp(params)]


def adaptive(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Adaptive Limiter: input scale, gain and output level.
    """
    scale, gain, output = plugin.values()[:3]
    return [cockos.limit(min(0, output - scale - gain), output)]


def l1(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    _, threshold, ceiling = waves(plugin)[:3]
    return [cockos.limit(threshold, ceiling)]


def other_limiter(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    warnings.append(f"settings of {plugin.name} ignored, it only limits the peaks")
    return [cockos.limit(0, 0)]


def strip(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    URS Strip, only its compressor. A single preset was available.
    """
    threshold = struct.unpack_from(">f", properties(plugin)["data"], 16)[0]
    warnings.append(f"only the threshold of {plugin.name} is converted")
    ratio = 3
    return [digital(threshold, ratio, 10, 100, makeup(threshold, ratio, -12))]


CONVERTERS: dict[str, Callable[[Plugin, list[str]], list[Effect]]] = {
    "Compressor": logic,
    "Comp": logic,
    "SilvComp": silver,
    "RCompresso": renaissance,
    "C1 comp": c1,
    "C1 gate": c1,
    "RVox": vox,
    "MJUCjr": mjuc,
    "blockfish": blockfish,
    "UAD 1176LN": fet,
    "UAD LA2A": opto,
    "UAD Fairch": fairchild,
    "UAD Precis": other_limiter,
    "Multipres": multipressor,
    "AdLimit": adaptive,
    "L1 limiter": l1,
    "L1+ Ultram": l1,
    "Strip": strip,
    # third party plugin, the one of Logic is in effects.py
    "Limiter": other_limiter,
    "dB-M m li": other_limiter,
    "L2007 Mastering Limiter": other_limiter,
    "Ozone 3": other_limiter,
}


def convert(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The names of the plugins of Waves end with the variant, such as "RVox (m)".
    """
    for name, converter in CONVERTERS.items():
        if (
            plugin.name == name
            or name in ("C1 comp", "C1 gate", "RVox")
            and (plugin.name.startswith(name))
        ):
            return converter(plugin, warnings)
    return []
