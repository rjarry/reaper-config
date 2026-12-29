"""
Replacements for the EXS24 instruments that are lost, or that have a better free
equivalent, by lower case name: other EXS24 instruments (.exs) or instruments of free
libraries, collected from the downloads of "make library".
"""

import argparse
from pathlib import Path

from . import exs, library

DOWNLOADS = Path.home() / ".local/share/sfz"

SSO = "SonatinaSymphonicOrchestra/sso-4.0/Sonatina Symphonic Orchestra"
BRASS = f"{SSO}/Brass - Notation"
STRINGS = f"{SSO}/Strings - Notation"

# Folder in the library, and file in the downloads. The "Notation" files of SSO follow the
# velocity of the notes. The other ones ignore it and need the modulation wheel.
COLLECTED = {
    "brass/sonatina_brass": f"{BRASS}/All Brass Sustain.sfz",
    "brass/sonatina_horns": f"{BRASS}/Horns Sustain.sfz",
    "brass/sonatina_trombone": f"{BRASS}/Tenor Trombone Solo Sustain (looped).sfz",
    "brass/sonatina_trombones": f"{BRASS}/Trombones Sustain (looped).sfz",
    "brass/sonatina_trumpet": f"{BRASS}/Trumpet Solo Sustain (looped).sfz",
    "brass/sonatina_trumpets": f"{BRASS}/Trumpets Sustain (looped).sfz",
    "choirs/sonatina_choir": f"{SSO}/Chorus - Notation/Mixed Chorus.sfz",
    "guitars/freepats_direct_guitar": "FreePatsDirectGuitar/EGuitarFSBS-direct bridge 20220911.sfz",
    "percussion/sonatina_percussion": f"{SSO}/Percussion/All Unpitched Percussion.sfz",
    "pianos/salamander": "AccurateSalamander/sfz_daw/Accurate-SalamanderGrandPiano_flat.Recommended.sfz",
    "strings/sonatina_bass": f"{STRINGS}/Bass Solo Sustain.sfz",
    "strings/sonatina_cello": f"{STRINGS}/Cello Solo Sustain.sfz",
    "strings/sonatina_harp": f"{SSO}/Concert Harp.sfz",
    "strings/sonatina_strings": f"{STRINGS}/All Strings Sustain.sfz",
    "strings/sonatina_violin": f"{STRINGS}/Violin Solo 1 Sustain (looped).sfz",
    "strings/sonatina_violin_pizzicato": f"{STRINGS}/Violin Solo 1 Pizzicato.sfz",
    "woodwinds/sonatina_flute": f"{SSO}/Woodwinds - Notation/Flute Solo 1 Sustain (looped).sfz",
}

# Global settings added to the files. This guitar is recorded much louder than a real one
# and would saturate the amplifiers. Its two layers already follow the velocity.
SETTINGS = {"guitars/freepats_direct_guitar": "volume=-25 amp_veltrack=50"}

_REPLACED = {
    "brass/sonatina_brass": ("brass section",),
    "brass/sonatina_horns": ("horns", "horns ensemble"),
    "brass/sonatina_trombone": ("trombone", "trombone dan dean", "trombone vienna"),
    "brass/sonatina_trombones": ("trombones ensemble",),
    "brass/sonatina_trumpet": (
        "trompette",
        "trompette dan dean",
        "trumpet",
        "trumpet vienna",
    ),
    "brass/sonatina_trumpets": ("trumpet section", "trumpets ensemble"),
    "choirs/sonatina_choir": (
        "church choir",
        "church choir eco",
        "digital choir",
        "mixed choir",
    ),
    "guitars/freepats_direct_guitar": (
        "clean electric guitar",
        "clean electric guitar 1",
        "clean electric guitar 2",
        "clean guitar",
        "clean guitar eco",
    ),
    "pianos/salamander": (
        "grand piano",
        "small soft grand piano",
        "steinway piano",
        "stereo grand",
        "stereo grand eco",
        "yamaha grand piano",
    ),
    "strings/sonatina_bass": ("double bass (arco)",),
    "strings/sonatina_cello": ("cello (arco)",),
    "strings/sonatina_strings": (
        "exs strings 1",
        "exs strings 1 eco",
        "exs strings 2",
        "string ensemble",
    ),
    "strings/sonatina_violin": ("violin (arco)",),
    "strings/sonatina_violin_pizzicato": ("violin (pizzicato)",),
    "woodwinds/sonatina_flute": ("flute", "flute solo"),
    "Alto Sax.exs": ("alto sax eco", "alto sax extended"),
    "Classic Hip Hop Remix.exs": ("rnb remix",),
    "DrumKIT Diabeteman.exs": (
        "drum kit diabete dry",
        "drum kit diabete funk",
        "drum kit dry",
        "kick diabeteman",
        "rock kit",
    ),
    "DrumKIT Genista-Sonor-Brass.exs": (
        "jazz kit",
        "kit genista-sonor-brass",
        "swing brushes",
    ),
    "DrumKIT Metal.exs": ("heavy metal drums",),
    "EXS 808.exs": ("roland tr-808 kit",),
    "EXS 909.exs": ("paris house remix", "roland tr-909 kit"),
    "FENDER JAZZSLAP1 2V.exs": ("slapped electric bass",),
    "Fingerstyle Electric Bass.exs": ("finger bass eco",),
    "FRETLESS 2.exs": (
        "fretless bass",
        "fretless bass eco",
        "fretless electric bass",
    ),
    "Glockenspiel.exs": ("glockenspiel light",),
    "Marimba soft.exs": ("marimba soft light",),
    "Muted Electric Guitar.exs": ("muted guitar eco",),
    "Tenor Sax.exs": ("tenor sax eco",),
    "Vibraphone.exs": ("vibraphon hs",),
    "Xylophone.exs": ("xylophone light", "xyl_trem+rs"),
}
# Lost instruments that have a single sample: its root note and its loop are in the file
REBUILT = {
    "schoolyard.exs": exs.Instrument(
        zones=[
            exs.Zone(
                one_shot=False,
                pitch=True,
                reverse=False,
                key=60,
                tune=0,
                pan=0,
                volume=0,
                keys=(0, 127),
                velocities=(0, 127),
                start=0,
                end=510108,
                loop=(0, 510108),
                crossfade=0,
                group=-1,
                sample=0,
            )
        ],
        samples=[exs.Sample("3_schoolyard.aif", "", 510108)],
    )
}
SUBSTITUTES = {f"{name}.exs": new for new, names in _REPLACED.items() for name in names}


def collect(name: str, target: Path):
    library.collect(DOWNLOADS / COLLECTED[name], target, SETTINGS.get(name, ""))


def main():
    parser = argparse.ArgumentParser(
        prog="substitutes", description="Add the free instruments to the library."
    )
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    for folder in COLLECTED:
        target = args.output / folder / f"{Path(folder).name}.sfz"
        if not target.exists():
            collect(folder, target)


if __name__ == "__main__":
    main()
