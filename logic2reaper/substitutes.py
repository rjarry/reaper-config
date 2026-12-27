"""
Replacements for the EXS24 instruments of the Logic library and for my own ones
that are lost, by lower case name: my own instruments (.exs) or files of the free
libraries downloaded by "make install" (.sfz).
"""

from pathlib import Path

LIBRARIES = Path.home() / ".local/share/sfz"

PIANO = "AccurateSalamander/sfz_daw/Accurate-SalamanderGrandPiano_flat.Recommended.sfz"
SSO = "SonatinaSymphonicOrchestra/sso-4.0/Sonatina Symphonic Orchestra"

# The "Notation" files of SSO follow the velocity of the notes. The other ones
# ignore it and need the modulation wheel instead.
SUBSTITUTES = {
    "attitude bass.exs": "MUSICMAN 1.exs",
    "church choir.exs": f"{SSO}/Chorus - Notation/Mixed Chorus.sfz",
    "classical acoustic guitar.exs": "PIZZ Cellos.exs",
    "drum kit diabete dry.exs": "DrumKIT Diabeteman.exs",
    "drum kit diabete funk.exs": "DrumKIT Diabeteman.exs",
    "kick diabeteman.exs": "DrumKIT Diabeteman.exs",
    "kit genista-sonor-brass.exs": "DrumKIT Genista-Sonor-Brass.exs",
    "steinway piano.exs": PIANO,
    "string ensemble.exs": f"{SSO}/Strings - Notation/All Strings Sustain.sfz",
    "trumpet section.exs": f"{SSO}/Brass - Notation/Trumpets Sustain (looped).sfz",
    "yamaha grand piano.exs": PIANO,
}
