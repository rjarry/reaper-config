"""
Choose an instrument for the plugins that play samples, and for the ones whose sound is
closer to samples than to a synthesizer. The names are the ones of EXS24 instruments or
of folders of the library, see substitutes.py.
"""

import math
import re
from dataclasses import replace

from . import exs
from .song import MidiItem, Note, Plugin, Song, Track

# EXS24, its player without editor and the ones of the sample libraries of Logic
EXS24 = "EXS24", "EXSP24", "Woodwind", "Drum Kits"

DRUMS = "DrumKIT Diabeteman.exs"
ELECTRONIC = "EXS 808.exs"
CLEAN_GUITAR = "guitars/freepats_direct_guitar"
GUITAR_RANGE = 36, 86  # its lowest and highest notes

# presets of Sculpture, the default one is a string that my songs use for guitars
SCULPTURE = (
    ("marimba", "Marimba.exs"),
    ("vibraphone", "Vibraphone.exs"),
    ("xylophone", "Xylophone.exs"),
    ("glockenspiel", "Glockenspiel.exs"),
    ("harp", "strings/sonatina_harp"),
    (r"stratocaster|telecaster|clean lead|^(#default\.pst)?$", CLEAN_GUITAR),
)

# Names of the samples of Trilogy, the first match is used, and semitones to add: the
# basses of my library sound one octave below the notes, the ones of Trilogy do not. The
# Minimoog is an exception, heard in the bounce of a song.
TRILOGY = (
    ("Minimoog", "Mini Saw Lead.exs", -12),
    ("Fretless", "FRETLESS 2.exs", 12),
    ("Modern Funk", "FENDER JAZZSLAP1 2V.exs", 12),
    ("Modern Pick", "RICKENBACKER PICK.exs", 12),
    ("Ac B(as)?s ", "Upright Jazz Bass.exs", 12),
    ("", "Fingerstyle Electric Bass.exs", 12),
)

# Tracks and presets of Ultrabeat that have a single drum, whatever the note
SINGLE = (("kick", 36), ("snare", 38), ("clap", 39))

# Layout of the first version of Drumkit From Hell Superior, which is not documented. It
# is deduced from the notes of three songs: 24 is played between the ones of 36 and never
# with them, 61 on the beats, and the ones above 66 together with a kick or a snare. The
# order of the toms is a guess. (last note, note of General MIDI)
SUPERIOR = (
    (28, 38),
    (29, 40),
    (34, 38),
    (36, 36),
    (38, 41),
    (40, 43),
    (43, 45),
    (45, 47),
    (47, 48),
    (59, 50),
    (65, 42),
    (68, 46),
    (74, 49),
    (79, 57),
    (127, 51),
)

PERCUSSION = "percussion/sonatina_percussion"
BASS_DRUM = 38

# Notes of the Percussion Kit of Logic, which is lost, and the ones of Sonatina. They are
# named after the parts of my songs, or the ones of General MIDI.
PERCUSSION_KIT = {
    36: BASS_DRUM,
    41: BASS_DRUM,
    51: 45,  # cymbals
    54: 52,  # tambourine
    55: 45,
    57: 45,
    61: 56,  # half open triangle
    76: 75,  # wood block
    81: 57,  # open triangle
}

MALLETS_TOP = 96  # highest note of my xylophone and marimba


def lower(name: str, notes: list[Note]) -> int:
    """
    Lower the parts of these instruments that are too high for the samples, by whole
    octaves. Return their number.
    """
    top = max((note.pitch for note in notes), default=0)
    if not re.match("xylophone|marimba", name, re.IGNORECASE) or top <= MALLETS_TOP:
        return 0
    octaves = math.ceil((top - MALLETS_TOP) / 12)
    for note in notes:
        note.pitch -= 12 * octaves
    return octaves


def superior(note: int) -> int:
    return next(drum for last, drum in SUPERIOR if note <= last)


def guitar(note: int) -> int:
    """
    Move the notes that the clean guitar does not have by whole octaves.
    """
    low, high = GUITAR_RANGE
    if note < low:
        return note + 12 * math.ceil((low - note) / 12)
    return note - 12 * math.ceil(max(0, note - high) / 12)


def sampler_name(plugin: Plugin) -> str:
    """
    Name of the instrument of EXS24 in lower case, empty for the other plugins.
    """
    if plugin.name not in EXS24:
        return ""
    return exs.plugin_settings(plugin.data)[0].lower().removesuffix(".exs")


def is_lead_guitar(plugin: Plugin) -> bool:
    """
    This instrument is lost, it is played by the clean guitar and an amplifier.
    """
    return sampler_name(plugin) in ("lead guitar", "lead guitar eco")


def is_power_chords(plugin: Plugin) -> bool:
    """
    Same as above, but each note plays a chord.
    """
    return sampler_name(plugin) == "heavy metal powerchords"


def is_clavinet(plugin: Plugin) -> bool:
    """
    This one is replaced with a synthesizer.
    """
    return sampler_name(plugin) == "clavinet eco"


def add_fifths(song: Song, track: Track):
    for t in song.tracks:
        if (t.channel or t) is track:
            for item in t.items:
                if isinstance(item, MidiItem):
                    fifths = [replace(n, pitch=n.pitch + 7) for n in item.notes]
                    item.notes = item.notes + fifths


def choose(plugin: Plugin, track: str) -> tuple[str, dict[int, int], dict[int, int]]:
    """
    Return the name of the instrument, its settings, and the notes to replace. The name
    is empty if the plugin is not replaced by samples.
    """
    params: dict[int, int] = {}
    notes: dict[int, int] = {}
    name = ""
    octave = 0
    match plugin.name:
        case sampler if sampler in EXS24:
            if is_lead_guitar(plugin):
                name = CLEAN_GUITAR
            elif is_power_chords(plugin):
                name = CLEAN_GUITAR
                octave = -12  # a guess, my songs play them below the guitar
            elif sampler_name(plugin) == "percussion kit":
                name = PERCUSSION
                notes = {n: PERCUSSION_KIT.get(n, n) for n in range(128)}
            elif sampler_name(plugin) == "grosse caisse":
                name = PERCUSSION
                notes = {n: BASS_DRUM for n in range(128)}
            elif not is_clavinet(plugin):
                name, params = exs.plugin_settings(plugin.data)
        # my songs only use Clav for guitars, through an amplifier
        case "Clav" | "EVD6":
            sound = f"{track} {plugin.preset}"
            if plugin.name == "Clav" or re.search("guitar", sound, re.IGNORECASE):
                name = CLEAN_GUITAR
                octave = 12  # they sound one octave below the notes
        case "TheGrand":
            name = "pianos/salamander"
        case "Drummer":
            name = DRUMS
            notes = {n: superior(n) for n in range(128)}
        case "Percussion":
            # the layout is unknown, my songs use it for congas
            name = "Pop Kit.exs"
            notes = {n: 60 + n % 7 for n in range(128)}
        case "Battery" | "Battery2V" | "Ultrabeat" | "Stylus RMX":
            sound = f"{track} {plugin.preset}".lower()
            battery = plugin.name.startswith("Battery")
            acoustic = battery or re.search("acoustic|kas", sound)
            name = DRUMS if acoustic else ELECTRONIC
            for word, drum in SINGLE:
                if word in sound and not battery:
                    notes = {n: drum for n in range(128)}
        case "Trilogy":
            for word, name, shift in TRILOGY:
                if re.search(word.encode(), plugin.data):
                    notes = {n: min(127, max(0, n + shift)) for n in range(128)}
                    if word == "Minimoog":  # its slides go over two octaves
                        params = {exs.BEND_UP: 24, exs.BEND_DOWN: 24}
                    break
        case "Sculpture":
            for word, instrument in SCULPTURE:
                if re.search(word, plugin.preset.lower()):
                    name = instrument
                    break
    if name == CLEAN_GUITAR:
        notes = {n: guitar(n - octave) for n in range(128)}
    return name, params, notes
