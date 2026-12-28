"""
Replace the effects and the instruments of Logic with other plugins.
"""

import struct

from . import (
    amps,
    cockos,
    compressors,
    delays,
    equalizers,
    es2,
    fm7,
    guitarrig,
    modulation,
    organs,
    pianos,
    septima,
    synths,
)
from .song import Effect, MidiItem, Plugin, Song, Track


def subbass(plugin: Plugin) -> Effect:
    return Effect(
        "JS: Sub bass",
        "reaper-config/sub-bass.jsfx",
        sliders=list(plugin.values()[:9]),
    )


AMPLIFIERS = "GtrAmpPro", "Guitar Amp"
# followed by the number of bands or channels
WAVES_EQS = "Q1", "Q2", "Q3", "Q4", "Q6", "Q8", "Q10", "REQ"


def convert(
    plugin: Plugin,
    track: str,
    warnings: list[str],
    files: dict[str, list[str]],
    tempo: float,
) -> list[Effect]:
    match plugin.name:
        case "GoldVerb" | "PtVerb" | "Pt-Verb":
            return [septima.algorithmic(plugin)]
        case "SpaceDsn" | "Space Dsn" | "Space D":
            return [septima.convolution(plugin, warnings, files)]
        case "ChanEQ" | "Channel EQ" | "LinPhaseE" | "LinPhaseEQ":
            return [cockos.equalizer(plugin, warnings)]
        case "Fat EQ":
            return equalizers.fat(plugin)
        case "Strip Pro":
            return equalizers.strip(plugin, warnings)
        case "UAD Pultec":
            return equalizers.pultec(plugin, warnings)
        case name if name.split()[0] in WAVES_EQS:
            return equalizers.waves_eq(plugin, warnings)
        case "St-Delay":
            return [delays.stereo(plugin, tempo, warnings)]
        case "Tape Delay" | "TpDelay":
            return [delays.tape(plugin, tempo, warnings)]
        case "DlyDesign":
            return [delays.designer(plugin, tempo, warnings)]
        case "ModDel":
            return [delays.modulation(plugin, warnings)]
        case "Chorus":
            return [modulation.chorus(plugin)]
        case "Ensemble":
            return [modulation.ensemble(plugin, warnings)]
        case "Flanger":
            return [modulation.flanger(plugin)]
        case "Phaser":
            return [modulation.phaser(plugin, warnings)]
        case "Tremolo":
            return [modulation.tremolo(plugin, tempo, warnings)]
        case "ScanVib":
            return [modulation.scanner(plugin)]
        case "Rotor":
            return [modulation.rotor(plugin, warnings)]
        case "Gain" if plugin.vendor == "EMAG":
            return [cockos.gain(plugin, warnings)]
        case "Dist":
            return cockos.distortion(plugin)
        case "SubBass":
            return [subbass(plugin)]
        case "GuitarRig2":
            return guitarrig.wah(plugin, warnings)
        case "Limiter" if plugin.vendor == "EMAG":
            return [cockos.limiter(plugin)]
        case "Gate" | "Noise Gate" if plugin.vendor == "EMAG":
            return [cockos.noise_gate(plugin, warnings)]
        case name if name in AMPLIFIERS and plugin.vendor == "EMAG":
            return amps.convert(plugin, track, warnings)
        case "EVP88":
            return pianos.evp88(plugin, warnings)
        case "EVD6":
            return pianos.evd6(plugin, warnings)
        case "Clav":
            return pianos.clav(plugin, warnings)
        case "ES1":
            return synths.es1(plugin, warnings)
        case "EFM1":
            return synths.efm1(plugin, warnings)
        case "ES2":
            return es2.es2(plugin, warnings)
        case "EVB3":
            return organs.evb3(plugin, warnings)
        case "FM7":
            return fm7.fm7(plugin, warnings)
    return compressors.convert(plugin, warnings)


def upper_manual(track: Track, warnings: list[str]):
    """
    setBfree has one manual per channel, and Logic plays the upper one with any of them.
    It has 5 octaves, fold the notes that are above.
    """
    for item in track.items:
        for note in item.notes if isinstance(item, MidiItem) else ():
            note.channel = 0
            if note.pitch > 96:
                warnings.append(f"note {note.pitch} too high for setBfree, lowered")
                note.pitch = 85 + (note.pitch - 1) % 12


def drop_amplifiers(track: Track, warnings: list[str]):
    """
    A capture through another one is much brighter than two amplifiers of Logic.
    """
    active = [p for p in track.plugins if p.name in AMPLIFIERS and not p.bypass]
    for extra in active[1:]:
        track.effects = [e for e in track.effects if e.source is not extra]
        warnings.append(f"second {extra.name} ignored")


def lower_octave(track: Track):
    """
    EVD6 and Clav sound one octave below the notes. It is audible in the bounces of two
    songs that use the former.
    """
    for item in track.items:
        for note in item.notes if isinstance(item, MidiItem) else ():
            note.pitch = max(0, note.pitch - 12)


def convert_song(song: Song, files: dict[str, list[str]] = {}):
    for track in song.tracks + ([song.master] if song.master else []):
        for plugin in track.plugins:
            warnings: list[str] = []
            try:
                effects = convert(
                    plugin, track.name, warnings, files, song.tempos[0][1]
                )
            except (ValueError, IndexError, struct.error) as e:
                warnings.append(f"{plugin.name} not converted, {e}")
            else:
                for effect in effects:
                    effect.source = plugin
                track.effects += effects
                if plugin.name == "EVB3":
                    upper_manual(track, warnings)
                elif plugin.name in ("EVD6", "Clav"):
                    lower_octave(track)
            song.warnings += [f"{track.name}: {w}" for w in warnings]
        ignored: list[str] = []
        drop_amplifiers(track, ignored)
        song.warnings += [f"{track.name}: {w}" for w in ignored]
