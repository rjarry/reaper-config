"""
Replace compressors with the Multi-Comp and Unfairboy VST3 plugins.
"""

import plistlib
import struct
from xml.etree import ElementTree
from collections.abc import Callable

from . import cockos
from .song import Effect, Plugin, vst3

# modes of Multi-Comp
STUDIO_FET, DIGITAL = 4, 6
# modes of Unfairboy
COMPRESSOR, VINTAGE = 0, 2

# position of the settings of the Compressor of Logic
LOOK = "threshold ratio attack release gain knee auto_release auto_gain".split()
LIMITER, SIDE_CHAIN_FILTER, MIX = slice(11, 13), 15, 24


def state(tag: str, params: dict[str, float]) -> bytes:
    """
    The plugins use the default value of missing parameters.
    """
    xml = f'<?xml version="1.0" encoding="UTF-8"?> <{tag}>'
    xml += "".join(f'<PARAM id="{k}" value="{v:g}"/>' for k, v in params.items())
    data = f"{xml}</{tag}>".encode() + b"\0"
    # see AudioProcessor::copyXmlToBinary() in JUCE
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
        '"Unfairboy 067.vst3"',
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
    threshold, ratio, attack, release = plugin.values()[:4]
    return [digital(threshold, ratio, attack, release)]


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
    v = waves(plugin)
    if v[7]:
        warnings.append(f"gate of {plugin.name} ignored")
    attack, release, threshold, ratio, gain = v[14], v[15], v[17], v[18], v[19]
    if ratio == 1 and not gain:
        return []
    return [digital(threshold, ratio, attack, release, gain)]


def vox(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    RVox only has a threshold and compensates the gain. Its ratio is a guess.
    """
    threshold, gate, *_, gain = waves(plugin)
    if gate > -80:
        warnings.append(f"gate of {plugin.name} ignored")
    params = {
        "mode": COMPRESSOR,
        "thr": threshold,
        "ratio": 4,
        "atk": 1,
        "rel": 130,
        "mk": makeup(threshold, 4),
        "outGain": gain,
    }
    return [unfairboy(params)]


def mjuc(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Klanghelm MJUC jr. Its knobs go from 0 to 48 dB and from -12 to 36 dB. The
    relation between the first one and the threshold is an estimate.

    The tubes of Unfairboy are almost clean at the usual level of a track. Drive
    them harder and compensate on the output to get the harmonics of MJUC.
    """
    warnings.append(f"levels of {plugin.name} are approximate")
    text = properties(plugin)["jucePluginState"][8:].rstrip(b"\0")
    knobs = {k: float(v) for k, v in ElementTree.fromstring(text).attrib.items()}
    drive = 12
    params = {
        "mode": VINTAGE,
        "inGain": drive,
        "thr": max(-60, min(0, drive - 4 - 48 * knobs["Compress"])),
        "outGain": max(-24, min(24, 48 * knobs["Makeup"] - 12 - drive)),
        "knee": 12,
        "tube": 45,
        "xfmr": 40,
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
        "mode": COMPRESSOR,
        "thr": -40 * reduction,
        "ratio": 4,
        "atk": 10,
        "rel": 500,
        "mk": max(0, 40 * (gain - 0.4)),
    }
    return [unfairboy(params)]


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


CONVERTERS: dict[str, Callable[[Plugin, list[str]], list[Effect]]] = {
    "Compressor": logic,
    "Comp": logic,
    "SilvComp": silver,
    "RCompresso": renaissance,
    "C1 comp": c1,
    "RVox": vox,
    "MJUCjr": mjuc,
    "UAD 1176LN": fet,
    "UAD LA2A": opto,
    "UAD Fairch": fairchild,
}


def convert(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The names of the plugins of Waves end with the variant, such as "RVox (m)".
    """
    for name, converter in CONVERTERS.items():
        if (
            plugin.name == name
            or name in ("C1 comp", "RVox")
            and (plugin.name.startswith(name))
        ):
            return converter(plugin, warnings)
    return []
