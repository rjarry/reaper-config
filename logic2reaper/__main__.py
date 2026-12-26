"""
Convert Logic songs (.logicx, .logic) to REAPER projects (.rpp).
"""

import argparse
import sys
from pathlib import Path

from . import logicx, rpp
from .song import Song


def report(song: Song) -> list[str]:
    lines = [f"warning: {w}" for w in dict.fromkeys(song.warnings)]
    for track in song.tracks + ([song.master] if song.master else []):
        for p in track.plugins:
            lines.append(f"{track.name}: plugin {p.name!r} preset {p.preset!r}")
    return lines


def main():
    parser = argparse.ArgumentParser(prog="logic2reaper", description=__doc__)
    parser.add_argument("song", type=Path)
    parser.add_argument("output", type=Path, help="new .rpp file")
    args = parser.parse_args()
    song = logicx.load(args.song)
    with open(args.output, "x", encoding="utf-8") as f:
        f.write(rpp.write(song))
    print("\n".join(report(song)), file=sys.stderr)


if __name__ == "__main__":
    main()
