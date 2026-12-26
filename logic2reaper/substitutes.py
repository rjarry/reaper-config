"""
Replacements for the EXS24 instruments of the Logic library, taken from my own
ones. Lower case name: list of instruments and the first key they play.
"""

STRINGS = [
    ("SUS Basses.exs", 0),
    ("SUS Cellos.exs", 41),
    ("SUS Violas.exs", 55),
    ("SUS Violins.exs", 64),
]
PIANO = [("Celesta.exs", 0)]  # not a good match, but there is no piano

SUBSTITUTES = {
    "attitude bass.exs": [("MUSICMAN 1.exs", 0)],
    "church choir.exs": STRINGS,
    "classical acoustic guitar.exs": [("PIZZ Cellos.exs", 0)],
    "kit genista-sonor-brass": [("DrumKIT Genista-Sonor-Brass.exs", 0)],
    "steinway piano.exs": PIANO,
    "string ensemble.exs": STRINGS,
    "trumpet section.exs": [("SUS Violins.exs", 0)],
    "yamaha grand piano.exs": PIANO,
}
