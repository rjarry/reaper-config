"""
Convert the kits of Battery 2 and 3, which are in the settings of the plugin, to SFZ.

Checked with the bounce of a song: the root note of a cell does not change its pitch, and
the volume follows the velocity to the power of 2.7.
"""

import math
import re
import zlib
from collections.abc import Collection
from dataclasses import dataclass
from xml.etree import ElementTree

from .sfz import Opcodes, clamp

CURVE = 2.7


@dataclass
class Layer:
    folder: str
    name: str
    keys: tuple[int, int]
    velocities: tuple[int, int]
    volume: float
    pan: float  # from 0 to 1
    pitch: float  # speed
    start: int = 0  # samples
    choke: int = 0  # cells with the same number stop each other


def split(path: str) -> tuple[str, str]:
    """
    Return the folder and the name of a file. Battery 2 gives the length of each part:
    @v001Gd004KitsF-0001008000kick.wav
    """
    if path.startswith("@"):
        folders = []
        pos = 6
        while path[pos : pos + 1] == "d":
            end = pos + 4 + int(path[pos + 1 : pos + 4])
            folders.append(path[pos + 4 : end])
            pos = end
        return "/".join(folders), path[pos + 12 :]
    *folders, name = re.split(r"[\\/]", path)
    return "/".join(folders), name


def battery3(root: ElementTree.Element) -> list[Layer]:
    layers = []
    for cell in root.iter("SampleSlot"):
        for sample in cell.iter("Sample"):
            layers.append(
                Layer(
                    *split(sample.attrib["file"]),
                    keys=(int(cell.attrib["lowKey"]), int(cell.attrib["highKey"])),
                    velocities=(
                        int(sample.attrib["lowVelo"]),
                        int(sample.attrib["highVelo"]),
                    ),
                    volume=float(cell.attrib["volume"])
                    * float(sample.attrib["layerVolume"]),
                    pan=float(cell.attrib["pan"]),
                    pitch=float(cell.attrib["pitch"]),
                    start=int(cell.attrib["sstart"]),
                    choke=int(cell.attrib["muteGroup"]),
                )
            )
    return layers


def battery2(root: ElementTree.Element) -> list[Layer]:
    def values(element: ElementTree.Element, path: str) -> dict[str, str]:
        return {v.attrib["name"]: v.attrib["value"] for v in element.iterfind(path)}

    groups = {
        group.attrib["index"]: values(group, "Parameters/V")
        for group in root.iter("NiSS_Group")
    }
    layers = []
    for zone in root.iter("NiSS_Zone"):
        path = values(zone, "Sample/V").get("file_ex")
        if not path:
            continue
        v = values(zone, "Parameters/V")
        group = groups[zone.attrib["groupIdx"]]
        layers.append(
            Layer(
                *split(path),
                keys=(int(v["lowKey"]), int(v["highKey"])),
                velocities=(int(v["lowVelocity"]), int(v["highVelocity"])),
                volume=float(v["zoneVolume"]) * float(group["volume"]),
                pan=float(group["pan"]),
                pitch=float(v["zoneTune"]) * float(group["tune"]),
                start=int(v["sampleStart"]),
                choke=int(group["voiceGroup"]) + 1,
            )
        )
    return layers


def parse(data: bytes) -> list[Layer]:
    """
    Return the samples of a kit. The list is empty if there is none.
    """
    for m in re.finditer(rb"\x78[\x01\x5e\x9c\xda]", data):
        try:
            text = zlib.decompressobj().decompress(data[m.start() :]).rstrip(b"\0")
        except zlib.error:
            continue
        if b"<BatteryPatch" in text[:200]:
            return battery3(ElementTree.fromstring(text))
        if b"<NiSS_Bank" in text[:200]:
            return battery2(ElementTree.fromstring(text))
    return []


def write(
    layers: list[Layer], paths: list[str | None], played: Collection[int]
) -> tuple[str, list[str]]:
    """
    Return the text of an SFZ file, and the names of the samples that are missing for
    the notes of the song. A missing sample is replaced with the one of the same cell
    that has the closest velocity.
    """
    curve = {
        f"amp_velcurve_{v}": f"{(v / 127) ** CURVE:.4g}"
        for v in (1, *range(16, 127, 16))
    }
    # +3 dB because sfizz plays centered sounds 3 dB lower
    ops: Opcodes = {"loop_mode": "one_shot", "pitch_keytrack": 0, "volume": 3.01}
    lines = ["<global> " + " ".join(f"{k}={v}" for k, v in (ops | curve).items()), ""]
    missing = []
    for layer, path in zip(layers, paths):
        if not path:
            others = [
                (abs(other.velocities[0] - layer.velocities[0]), p)
                for other, p in zip(layers, paths)
                if p and other.keys == layer.keys
            ]
            path = min(others)[1] if others else None
        if not path:
            if any(layer.keys[0] <= note <= layer.keys[1] for note in played):
                missing.append(layer.name)
            continue
        ops = {
            "lokey": layer.keys[0],
            "hikey": layer.keys[1],
            "lovel": layer.velocities[0],
            "hivel": layer.velocities[1],
            "volume": f"{3.01 + 20 * math.log10(max(layer.volume, 1e-5)):.2f}",
            "tune": round(1200 * math.log2(layer.pitch)),
        }
        if layer.pan != 0.5:
            ops["pan"] = f"{clamp(200 * layer.pan - 100, -100, 100):.0f}"
        if layer.start > 0:
            ops["offset"] = layer.start
        if layer.choke > 0:
            ops |= {"group": layer.choke, "off_by": layer.choke}
        ops["sample"] = path  # last because it can contain spaces
        lines.append("<region> " + " ".join(f"{k}={v}" for k, v in ops.items()))
    return "\n".join(lines) + "\n", missing
