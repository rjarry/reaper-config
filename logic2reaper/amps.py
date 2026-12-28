"""
Replace amplifiers and distortion pedals with TONE3000, using presets saved in that
plugin.
"""

import re
import struct
from dataclasses import dataclass
from pathlib import Path

from .song import Effect, Plugin, vst3

NAME = "TONE3000 (TONE3000)"
PRESETS = Path.home() / ".config/TONE3000/Presets"
# used when there is no preset with the name of the tone
FACTORY = {
    "bass": "Ampeg Bass Drive",
    "clean": "Matchless Crunch",
    "fuzz": "Stereo Fuzz",
    "lead": "Bogner Fullstack",
    "overdrive": "Marshall Bluesbreaker",
    "rhythm": "Mesa Pitch Shift",
}

# Amplifier models of Guitar Amp Pro, deduced from the presets of Logic that use
# them. The other ones are clean.
LEAD, RHYTHM = (2, 8, 9), (5, 11)


@dataclass
class Tree:
    """
    ValueTree of JUCE. The values of the properties are kept encoded.
    """

    name: str
    values: dict[str, bytes]
    children: list["Tree"]

    def child(self, name: str) -> "Tree":
        for child in self.children:
            if child.name == name:
                return child
        raise ValueError(f"{name} not found in {self.name}")


class Reader:
    def __init__(self, data: bytes, offset: int = 0):
        self.data = data
        self.offset = offset

    def bytes(self, size: int) -> bytes:
        start = self.offset
        if not 0 <= size <= len(self.data) - start:
            raise ValueError("truncated preset")
        self.offset += size
        return self.data[start : self.offset]

    def string(self) -> str:
        value = self.bytes(self.data.index(b"\0", self.offset) - self.offset)
        self.offset += 1
        return value.decode()

    def number(self) -> int:
        return int.from_bytes(self.bytes(self.bytes(1)[0]), "little")

    def tree(self) -> Tree:
        name = self.string()
        values = {
            self.string(): self.bytes(self.number()) for _ in range(self.number())
        }
        return Tree(name, values, [self.tree() for _ in range(self.number())])


def number(value: int) -> bytes:
    data = value.to_bytes((value.bit_length() + 7) // 8, "little")
    return bytes([len(data)]) + data


def write(tree: Tree) -> bytes:
    data = tree.name.encode() + b"\0" + number(len(tree.values))
    for name, value in tree.values.items():
        data += name.encode() + b"\0" + number(len(value)) + value
    return data + number(len(tree.children)) + b"".join(map(write, tree.children))


def double(value: float) -> bytes:
    return b"\x04" + struct.pack("<d", value)


def read(path: Path) -> Tree:
    data = path.read_bytes()
    if data[:4] != b"T3KH":
        raise ValueError(f"unknown format of {path}")
    return Reader(data, 8 + struct.unpack_from("<I", data, 4)[0]).tree()


def load(name: str) -> tuple[Tree, dict[str, float]]:
    """
    Return the chain of a preset, which includes the captures, and its parameters.
    """
    path = PRESETS / f"{name}.t3kpreset"
    factory = not path.exists()
    if factory:
        path = PRESETS / f"Factory/{FACTORY[name]}.t3kpreset"
    if not path.exists():
        raise ValueError(f"{path} not found")
    preset = read(path)
    params = {}
    for param in preset.child("Params").children:
        name = param.values["id"][1:-1].decode()
        params[name] = struct.unpack("<d", param.values["value"][1:])[0]
    if factory:
        params["pitchEnabled"] = 0  # only the sound of the amplifier is wanted
    return preset.child("ChainSnapshot"), params


def tone(plugin: Plugin, track: str, model: int) -> str:
    if re.search("bass", track, re.IGNORECASE):
        return "bass"
    if model in LEAD or re.search(
        "lead|solo|kirk", f"{track} {plugin.preset}", re.IGNORECASE
    ):
        return "lead"
    if "Angus" in plugin.preset:
        return "clean"  # an amplifier of the high gain model, with a low gain
    return "rhythm" if model in RHYTHM else "clean"


def convert(plugin: Plugin, track: str, warnings: list[str]) -> list[Effect]:
    """
    Choose a tone, and the position of the gain knob from 0 to 10. The settings of the
    plugins of other vendors are unknown.
    """
    gain = 5.0
    match plugin.name:
        case "GtrAmpPro" | "Guitar Amp":
            values = plugin.values()
            name, gain = tone(plugin, track, int(values[15])), values[6]
        case "Bass Amp":
            name = "bass"
        case "Amp":
            name, gain = tone(plugin, track, RHYTHM[0]), plugin.values()[1]
        case "Amplitube":
            name = tone(plugin, track, RHYTHM[0])
        case "GuitarRig2":
            force = "Silent Force" in plugin.preset
            name = tone(plugin, track, LEAD[0] if force else 0)
        case "Fuzz-Wah":
            warnings.append("wah of Fuzz-Wah ignored")
            name, gain = "fuzz", plugin.values()[6]
            if gain <= 0:
                return []
        case _:
            name = "bass" if re.search("bass", track, re.IGNORECASE) else "overdrive"
            gain = plugin.values()[0] / 5  # from 0 to 50 dB
    return [capture(plugin.name, name, gain, warnings)]


def capture(source: str, name: str, gain: float, warnings: list[str]) -> Effect:
    """
    A capture has a fixed gain. Change the input level of the preset by 2 dB per unit
    of the gain knob instead, which goes from 0 to 10. This is a guess.

    The other knobs are ignored: they shape the sound of the amplifier of Logic and
    make the one of a capture muddy. The output level compensates the loudness of that
    amplifier, and TONE3000 normalizes the one of the captures.
    """
    chain, params = load(name)
    params["inputLevel"] += (gain - 5) * 2 / 48
    params["inputLevel"] = max(0, min(1, params["inputLevel"]))
    warnings.append(
        f"{source} replaced with the {name} preset, check its tone and level"
    )
    parameters = [
        Tree("PARAM", {"id": b"\x05" + k.encode() + b"\0", "value": double(v)}, [])
        for k, v in params.items()
    ]
    version = {"schemaVersion": b"\x01" + struct.pack("<i", 1)}
    state = Tree("TONE3000State", version, [Tree("PARAMETERS", {}, parameters), chain])
    return vst3(
        NAME,
        "TONE3000.vst3",
        1633553899,
        "ABCDEF019182FAEB5446544654334B30",
        b"T3KB" + write(state),
        inputs=2,
    )
