"""
Replace the wah pedal of Guitar Rig with an equalizer.
"""

import base64
import re
import struct

from . import cockos
from .song import Effect, Plugin

PEDAL = 6  # automated parameter which moves the pedal in my songs


def parameters(plugin: Plugin) -> dict[str, float]:
    """
    Return the numbers between 0 and 1 of the first component that has each name. All
    fields start with the same magic.
    """
    found = re.search(
        rb"<key>vstdata</key>\s*<data>(.*?)</data>", plugin.data, re.DOTALL
    )
    if not found:
        raise ValueError("settings not found")
    state = base64.b64decode(found[1])
    magic = rb"bcR\xc7.{16}"
    limits = re.escape(struct.pack("<2f", 0, 1))
    params: dict[str, float] = {}
    for name, value in re.findall(
        rb"(\w{2,6})" + magic + limits + magic + rb"(.{4})", state, re.DOTALL
    ):
        params.setdefault(name.decode(), struct.unpack("<f", value)[0])
    return params


def wah(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Return nothing if there is no wah pedal.

    The range of the pedal, the width of the filter and the tone of the clean
    amplifier behind it were adjusted on the bounce of a song.
    """
    params = parameters(plugin)
    if "LBP" not in params:
        return []

    def freq(position: float) -> float:
        return 650 * (4000 / 650) ** position

    peak = cockos.BELL, freq(params["Pd"]), 3.0, cockos.bandwidth(1.5)
    amplifier = cockos.HIGH_SHELF, 2500, 1.8, 1.0
    effect = cockos.reaeq([peak, amplifier], 0)
    if points := plugin.automation.get(PEDAL):
        effect.envelopes[0] = [
            (tick, cockos.frequency(freq(value / 127))) for tick, value in points
        ]
    warnings.append(f"only the wah of {plugin.name} is converted, check its tone")
    return [effect]
