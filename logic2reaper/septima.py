"""
Replace the reverbs of Logic with the Septima VST3 plugin.
"""

import math
import re
import struct

from .song import Effect, Plugin, Song

NAME = "Septima (chmaha)"
FILE = "Septima.vst3"
PLUGIN_ID = 1384197867
CLASS_ID = "ABCDEF019182FAEB43686D685370746D"
INPUTS = 4  # with the side-chain

FIELDS = (
    "reverbTime size preDelay diffusion density modulation rolloff highTime "
    "highCrossover lowTime lowCrossover subCut earlyMix reverbMix earlyRolloff "
    "earlySelect"
).split()
# factory presets of Septima
HALL = (1.8, 23, 24, 6, 3, 4, 6000, 0.75, 3600, 1.2, 800, -10, 10, 20, 8800, 17)
CHURCH = (3.2, 11, 0, 5, 3, 0, 5600, 0.5, 2400, 1.3, 640, -6, 17, 20, 12000, 15)
PLATE = (2.2, 10, 0, 1, 9, -1, 4800, 0.8, 3200, 1.1, 800, -10, 20, 20, 9600, 7)
ROOM = (1.1, 5, 0, 4, 4, 2, 6000, 0.65, 2400, 0.95, 800, -12, 20, 16, 7200, 7)
CHAMBER = (1.25, 3, 4, 5, 3, 1, 6400, 0.8, 4800, 0.9, 800, -12, 20, 20, 10000, 5)
AMBIENCE = (0.65, 8, 2, 3, 3, -1, 6000, 0.85, 3600, 0.9, 800, -10, 20, 10, 10400, 7)

# Words in the names of the impulse responses of Space Designer, the first match
# is used.
SPACES = (
    (r"gate|delay| fx|back in time", None),  # effects, not spaces
    (r"plate", PLATE),
    (r"church|cathedral", CHURCH),
    (r"hall|opera|concert", HALL),
    (r"chamber", CHAMBER),
    (r"ambience", AMBIENCE),
    (r"", ROOM),
)

# Decay of the impulse responses whose name is wrong by more than 10%, measured on
# the files between -5 and -25 dB, from 400 to 1500 Hz.
DECAYS = {
    "2.3s At The Opera": 2.55,
    "0.5s Bathroom B": 0.65,
    "1.2s Big Drums": 1.0,
    "2.4s Brass Plate": 2.8,
    "1.4s Bright Hall": 1.55,
    "0.8s Bright Plate": 0.7,
    "3.4s Cathedral": 4.2,
    "3.6s Church D": 4.1,
    "1.4s Concert Hall": 2.3,
    "2.2s Concert Hall": 1.85,
    "2.2s Crystal Plate": 2.45,
    "3.6s Dark Plate": 2.8,
    "0.7s Drum Plate": 0.55,
    "1.8s Drum Plate": 1.0,
    "2.6s Guitar Space": 1.95,
    "0.6s Hard Kick": 0.85,
    "1.9s Jazz Club": 1.5,
    "0.3s Jazz Guitar": 0.5,
    "0.4s Kick Drum Verb": 0.5,
    "1.8s Large & Brite": 2.05,
    "4.2s Long Plate": 3.3,
    "2.4s Long Snare": 2.1,
    "1.5s Perc Room A": 1.3,
    "1.4s Percussion": 1.1,
    "1.8s Phil Jackson Hall": 2.0,
    "1.4s Piano Reflection": 1.15,
    "0.7s Recording Room A": 1.05,
    "0.3s Rock Choir": 0.55,
    "1.5s Sax Chamber": 1.2,
    "1.9s Skindrum Room": 1.2,
    "1.6s Small Hall": 1.75,
    "3.9s Train Station": 3.45,
    "2.2s Vocal Church": 1.5,
    "2.6s Vocal Plate": 2.1,
    "0.6s Wooden Studio": 0.65,
}

# Position of the settings that vary in Space Designer and are not understood,
# with their usual value.
UNKNOWN = {7: 0, 8: 100, 11: 1, 14: 100}
# Usual level of the reverb in Space Designer. Assume that it is as loud as Septima
# without gain, there is no way to check.
SPACE_LEVEL = -10


def floats(data: bytes, start: int, order: str) -> tuple[float, ...]:
    return struct.unpack_from(f"{order}{(len(data) - start) // 4}f", data, start)


def settings(data: bytes) -> tuple[int, str]:
    """
    Return the offset of the settings of a Logic plugin and their byte order.
    """
    for magic, order in (b"GAMETSPP", "<"), (b"EMAGPPST", ">"):
        start = data.find(magic)
        if start >= 0:
            return start + 16, order
    raise ValueError("settings not found")


def levels(dry: float, wet: float) -> dict[str, float]:
    """
    Septima has a single mix control. Below 50% it reduces the reverb, above it
    reduces the original signal, see dryLevel() and wetLevel() in Processor.cpp.
    """
    loudest = max(dry, wet)
    if not loudest:
        return {"mix": 0}
    quietest = 50 * (min(dry, wet) / loudest) ** (2 / 3)
    output = max(-24, min(12, 20 * math.log10(loudest)))
    return {"mix": quietest if wet < dry else 100 - quietest, "output": output}


def algorithmic(plugin: Plugin) -> dict[str, float]:
    """
    GoldVerb and PlatinumVerb. The meaning of the settings comes from their range
    and from the values of presets such as "Church" or "Small Hall".
    """
    start, order = settings(plugin.data)
    values = floats(plugin.data, start, order)
    params = dict(zip(FIELDS, HALL))
    params |= {"preDelay": values[1], "size": values[2], "reverbTime": values[8]}
    wet = values[0] / 100
    dry = 1 - wet
    if plugin.name == "GoldVerb":
        params["rolloff"] = values[10]
    else:
        params |= {"lowTime": values[10] / 100, "lowCrossover": values[11]}
        params["rolloff"] = values[12]
        if len(values) >= 20:
            dry, wet = values[18] / 100, values[19] / 100
    return params | levels(dry, wet)


def convolution(plugin: Plugin, warnings: list[str]) -> dict[str, float]:
    """
    Space Designer. Only the name of the impulse response is in the song, it
    starts with the approximate duration of the reverb.
    """
    start, order = settings(plugin.data)
    name = plugin.data[start + 3 : start + 3 + plugin.data[start + 2]].decode("latin-1")
    m = re.match(r"(\d+\.\d)s[ _](.*)\.SDIR", name)
    if not m:
        raise ValueError(f"impulse response {name!r}")
    space = next(s for word, s in SPACES if re.search(word, f" {m[2]}".lower()))
    if space is None:
        raise ValueError(f"impulse response {name!r} is an effect")
    values = floats(plugin.data, start + 56, order)
    if any(round(values[i], 1) != usual for i, usual in UNKNOWN.items()):
        warnings.append(f"{name}: some settings are ignored")
    dry, wet = (
        0.0 if level <= -100 else 10 ** (level / 20)
        for level in (values[5], values[6] - SPACE_LEVEL)
    )
    decay = DECAYS.get(f"{m[1]}s {m[2]}".replace("_", " "), float(m[1]))
    return dict(zip(FIELDS, space)) | {"reverbTime": decay} | levels(dry, wet)


def state(params: dict[str, float]) -> bytes:
    """
    The plugin uses the default value of missing parameters, rounds the other
    ones and keeps them in range.
    """
    xml = '<Septima format="1" algorithm="v1"'
    xml += "".join(f' {key}="{value:g}"' for key, value in params.items())
    data = xml.encode() + b"/>\0"
    # see AudioProcessor::copyXmlToBinary() in JUCE
    return struct.pack("<2I", 0x21324356, len(data) - 1) + data


def convert_song(song: Song):
    for track in song.tracks:
        for plugin in track.plugins:
            warnings: list[str] = []
            try:
                if plugin.name in ("GoldVerb", "PtVerb", "Pt-Verb"):
                    params = algorithmic(plugin)
                elif plugin.name in ("SpaceDsn", "Space Dsn", "Space D"):
                    params = convolution(plugin, warnings)
                else:
                    continue
            except (ValueError, IndexError, struct.error) as e:
                warnings.append(f"reverb not converted, {e}")
            else:
                track.effects.append(
                    Effect(
                        NAME, FILE, PLUGIN_ID, CLASS_ID, state(params), INPUTS, plugin
                    )
                )
            song.warnings += [f"{track.name}: {w}" for w in warnings]
