"""
Convert Logic songs (.logicx, .logic, .lso) and Pro Tools sessions (.ptf) to REAPER
projects (.RPP).
"""

import argparse
import os
import sys
from pathlib import Path

from . import collect, effects, exs2sfz, library, logicx, protools, rpp, samplers
from .song import Song


def report(song: Song) -> list[str]:
    lines = [f"warning: {w}" for w in dict.fromkeys(song.warnings)]
    for track in song.tracks + ([song.master] if song.master else []):
        for p in track.plugins:
            line = f"{track.name}: plugin {p.name!r} preset {p.preset!r}"
            names = [effect.name for effect in track.effects if effect.source is p]
            if track.sfz and samplers.choose(p, track.name)[0]:
                names.append(track.sfz)
            if names:
                line += f" replaced with {' and '.join(names)}"
            lines.append(line)
    return lines


def main():
    parser = argparse.ArgumentParser(prog="logic_exporter", description=__doc__)
    parser.add_argument("song", type=Path)
    parser.add_argument(
        "output",
        type=Path,
        help="new .RPP file, or folder for the project, its audio files and a report",
    )
    parser.add_argument(
        "-s",
        "--samples",
        action="append",
        default=[],
        help="folder to search for EXS24 instruments and samples, can be repeated",
    )
    args = parser.parse_args()
    if args.output.exists():
        parser.error(f"{args.output} already exists")
    session = args.song.suffix.lower() == ".ptf"
    if session and args.output.suffix.upper() == ".RPP":
        parser.error("the output of Pro Tools sessions must be a folder")
    song = (protools if session else logicx).load(args.song)
    files = exs2sfz.index(map(os.path.abspath, args.samples))
    if files:
        folder = library.folder()
        if not folder:
            parser.error("the SFZ folder of sfizz is not set, run make install")
        exs2sfz.convert_song(song, Path(folder), files)
    effects.convert_song(song, files)
    if args.output.suffix.upper() == ".RPP":
        with open(args.output, "x", encoding="utf-8") as f:
            f.write(rpp.write(song))
    else:
        collect.locate(song, files)
        collect.collect(song, args.output)
        text = "\n".join([f"converted from {args.song}", *report(song)])
        (args.output / "report.txt").write_text(text + "\n")
    print("\n".join(report(song)), file=sys.stderr)


if __name__ == "__main__":
    main()
