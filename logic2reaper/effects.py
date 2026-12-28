"""
Replace the effects and the instruments of Logic with other plugins.
"""

import re
import struct

from . import (
    amps,
    cockos,
    compressors,
    delays,
    equalizers,
    es2,
    extras,
    fm7,
    guitarrig,
    modulation,
    organs,
    pianos,
    samplers,
    septima,
    synths,
)
from .song import Effect, Note, Plugin, Song, Track


def subbass(plugin: Plugin) -> Effect:
    return Effect(
        "JS: Sub bass",
        "reaper-config/sub-bass.jsfx",
        sliders=list(plugin.values()[:9]),
    )


PEDALS = "Dist", "Distortion", "Overdrive", "ClipDist", "Fuzz-Wah"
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
        case "AVerb" | "SilverVerb" | "SilvVerb":
            return [septima.small(plugin)]
        case "EnVerb":
            return [septima.gated(plugin)]
        case "TrueVerb (" | "UAD DreamV" | "Native Re":
            return [septima.other(plugin, warnings)]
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
        case "SampleDly":
            return delays.samples(plugin)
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
        # the capture of a guitar cabinet would remove their treble
        case "Dist" | "Distortion" if re.search(
            r"drum|snare|kick|\bvx\b", track, re.IGNORECASE
        ):
            return cockos.distortion(plugin)
        case "SubBass" | "subBASS":
            return [subbass(plugin)]
        case "S1 Imager" | "S1 Shuffle":
            return extras.imager(plugin, warnings)
        case "DirMixer" | "DirMix":
            return extras.direction(plugin, warnings)
        case "Spreader":
            return [extras.spreader(warnings)]
        case "Doubler2 (" | "Doubler4 (":
            return [extras.doubler(plugin, warnings)]
        case "VocalTrf":
            return [extras.vocal_transformer(plugin, warnings)]
        case "PitchCor":
            return [extras.pitch_correction(warnings)]
        case "Exciter":
            return [extras.exciter(plugin)]
        case "Bitcrushe" | "Bitcrusher":
            return [extras.bitcrusher(plugin)]
        case "Ringshift":
            return [extras.ring_shifter(plugin, warnings)]
        case "DeEsser (m":
            return [extras.deesser(plugin)]
        case "GuitarRig2":
            wah = guitarrig.wah(plugin, warnings)
            return wah or amps.convert(plugin, track, warnings)
        case "Limiter" if plugin.vendor == "EMAG":
            return [cockos.limiter(plugin)]
        case "Gate" | "Noise Gate" if plugin.vendor == "EMAG":
            return [cockos.noise_gate(plugin, warnings)]
        case "GtrAmpPro" | "Guitar Amp" | "Bass Amp" | "Amp" | "Amplitube":
            return amps.convert(plugin, track, warnings)
        case name if name in PEDALS:
            return amps.convert(plugin, track, warnings)
        case "EVP88" | "E-Piano":
            return pianos.evp88(plugin, warnings)
        case "EVD6":
            return pianos.evd6(plugin, warnings)
        case "Clav":
            return pianos.clav(plugin, warnings)
        case "ES1":
            return synths.es1(plugin, warnings)
        case "ES P":
            return synths.es_p(plugin, warnings)
        case "ES E":
            return synths.es_e(plugin, warnings)
        case "Pro-53":
            return synths.pro_53(warnings)
        # the other ones are replaced with samples
        case "Sculpture" if not samplers.choose(plugin, track)[0]:
            if plugin.preset in ("", "#default.pst"):
                warnings.append("string of Sculpture replaced with a clavinet")
                return [pianos.clavinet(decay=0, ratio=1)]
            return synths.sculpture(plugin, warnings)
        case "EFM1":
            return synths.efm1(plugin, warnings)
        case "ES2":
            return es2.es2(plugin, warnings)
        case "EVB3":
            return organs.evb3(plugin, warnings)
        case "FM7":
            return fm7.fm7(plugin, warnings)
    return compressors.convert(plugin, warnings)


def upper_manual(notes: list[Note], warnings: list[str]):
    """
    setBfree has one manual per channel, and Logic plays the upper one with any of them.
    It has 5 octaves, fold the notes that are above.
    """
    for note in notes:
        note.channel = 0
        if note.pitch > 96:
            warnings.append(f"note {note.pitch} too high for setBfree, lowered")
            note.pitch = 85 + (note.pitch - 1) % 12


def amplifiers(track: Track) -> list[Plugin]:
    """
    Active plugins replaced with TONE3000, pedals last.
    """
    found = [
        e.source
        for e in track.effects
        if amps.NAME in e.name and e.source and not e.source.bypass
    ]
    return sorted(found, key=lambda p: p.name in PEDALS)


def drop_amplifiers(track: Track, warnings: list[str]):
    """
    A capture through another one is much brighter than two amplifiers of Logic.
    """
    for extra in amplifiers(track)[1:]:
        track.effects = [e for e in track.effects if e.source is not extra]
        warnings.append(f"{extra.name} ignored, there is another amplifier")


def lead_guitar(track: Track, plugin: Plugin, warnings: list[str]):
    """
    Its samples had the sound of an amplifier. Add one, except if the song has it.
    """
    warnings.append("lost lead guitar replaced with ToneWerk and TONE3000")
    guitar = [pianos.clavinet(decay=0, ratio=1)]
    if not any(map(amplifiers, [track] + [bus for bus, _ in track.sends])):
        guitar.append(amps.capture(plugin.name, "lead", 5, warnings))
    for effect in guitar:
        effect.source = plugin
    track.effects[:0] = guitar


def lower_octave(notes: list[Note]):
    """
    EVD6 and Clav sound one octave below the notes. It is audible in the bounces of two
    songs that use the former.
    """
    for note in notes:
        note.pitch = max(0, note.pitch - 12)


def convert_song(song: Song, files: dict[str, list[str]] | None = None):
    tracks = song.tracks + ([song.master] if song.master else [])
    for track in tracks:
        for plugin in track.plugins:
            warnings: list[str] = []
            try:
                effects = convert(
                    plugin, track.name, warnings, files or {}, song.tempos[0][1]
                )
            except (ValueError, IndexError, struct.error) as e:
                warnings.append(f"{plugin.name} not converted, {e}")
            else:
                for effect in effects:
                    effect.source = plugin
                track.effects += effects
                if plugin.name == "EVB3":
                    upper_manual(song.notes(track), warnings)
                elif plugin.name in ("EVD6", "Clav"):
                    lower_octave(song.notes(track))
            song.warnings += [f"{track.name}: {w}" for w in warnings]
    for track in tracks:  # once the buses are converted
        warnings = []
        for plugin in track.plugins:
            if samplers.is_lead_guitar(plugin):
                lead_guitar(track, plugin, warnings)
        drop_amplifiers(track, warnings)
        song.warnings += [f"{track.name}: {w}" for w in warnings]
