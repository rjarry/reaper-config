"""
Replace the effects and the instruments of Logic with other plugins.
"""

import struct

from . import amps, cockos, compressors, es2, pianos, septima, synths
from .song import Effect, Plugin, Song


def convert(plugin: Plugin, track: str, warnings: list[str]) -> list[Effect]:
    match plugin.name:
        case "GoldVerb" | "PtVerb" | "Pt-Verb":
            return [septima.algorithmic(plugin)]
        case "SpaceDsn" | "Space Dsn" | "Space D":
            return [septima.convolution(plugin, warnings)]
        case "ChanEQ" | "Channel EQ":
            return [cockos.equalizer(plugin, warnings)]
        case "Limiter" if plugin.vendor == "EMAG":
            return [cockos.limiter(plugin)]
        case "Gate" | "Noise Gate" if plugin.vendor == "EMAG":
            return [cockos.noise_gate(plugin, warnings)]
        case "GtrAmpPro" | "Guitar Amp" if plugin.vendor == "EMAG":
            return amps.convert(plugin, track, warnings)
        case "EVP88":
            return pianos.evp88(plugin, warnings)
        case "EVD6":
            return pianos.evd6(plugin, warnings)
        case "ES1":
            return synths.es1(plugin, warnings)
        case "EFM1":
            return synths.efm1(plugin, warnings)
        case "ES2":
            return es2.es2(plugin, warnings)
    return compressors.convert(plugin, warnings)


def convert_song(song: Song):
    for track in song.tracks + ([song.master] if song.master else []):
        for plugin in track.plugins:
            warnings: list[str] = []
            try:
                effects = convert(plugin, track.name, warnings)
            except (ValueError, IndexError, struct.error) as e:
                warnings.append(f"{plugin.name} not converted, {e}")
            else:
                for effect in effects:
                    effect.source = plugin
                track.effects += effects
            song.warnings += [f"{track.name}: {w}" for w in warnings]
