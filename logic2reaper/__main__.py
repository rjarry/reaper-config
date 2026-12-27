"""
Convert Logic songs (.logicx, .logic, .lso) to REAPER projects (.rpp).
"""

import argparse
import os
import sys
from pathlib import Path

from . import effects, exs2sfz, logicx, rpp
from .song import Song


def report(song: Song) -> list[str]:
    lines = [f"warning: {w}" for w in dict.fromkeys(song.warnings)]
    for track in song.tracks + ([song.master] if song.master else []):
        converted = {id(effect.source): effect.name for effect in track.effects}
        for p in track.plugins:
            line = f"{track.name}: plugin {p.name!r} preset {p.preset!r}"
            if id(p) in converted:
                line += f" replaced with {converted[id(p)]}"
            lines.append(line)
    return lines


def main():
    parser = argparse.ArgumentParser(prog="logic2reaper", description=__doc__)
    parser.add_argument("song", type=Path)
    parser.add_argument("output", type=Path, help="new .rpp file")
    parser.add_argument(
        "-s",
        "--samples",
        action="append",
        default=[],
        help="folder to search for EXS24 instruments and samples, can be repeated",
    )
    args = parser.parse_args()
    folder = args.output.with_name(args.output.stem + " instruments")
    for path in (args.output, folder):
        if path.exists():
            parser.error(f"{path} already exists")
    song = logicx.load(args.song)
    if args.samples:
        files = exs2sfz.index(map(os.path.abspath, args.samples))
        exs2sfz.convert_song(song, folder, files)
    effects.convert_song(song)
    with open(args.output, "x", encoding="utf-8") as f:
        f.write(rpp.write(song))
    print("\n".join(report(song)), file=sys.stderr)


if __name__ == "__main__":
    main()
