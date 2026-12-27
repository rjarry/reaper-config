"""
Replace the effects of Logic with other plugins.
"""

import struct

from . import cockos, septima
from .song import Effect, Plugin, Song


def convert(plugin: Plugin, warnings: list[str]) -> Effect | None:
    match plugin.name:
        case "GoldVerb" | "PtVerb" | "Pt-Verb":
            return septima.algorithmic(plugin)
        case "SpaceDsn" | "Space Dsn" | "Space D":
            return septima.convolution(plugin, warnings)
        case "ChanEQ" | "Channel EQ":
            return cockos.equalizer(plugin, warnings)
        case "Limiter" if plugin.vendor == "EMAG":
            return cockos.limiter(plugin)
    return None


def convert_song(song: Song):
    for track in song.tracks + ([song.master] if song.master else []):
        for plugin in track.plugins:
            warnings: list[str] = []
            try:
                effect = convert(plugin, warnings)
            except (ValueError, IndexError, struct.error) as e:
                warnings.append(f"{plugin.name} not converted, {e}")
            else:
                if effect:
                    effect.source = plugin
                    track.effects.append(effect)
            song.warnings += [f"{track.name}: {w}" for w in warnings]
