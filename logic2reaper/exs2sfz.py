"""
Convert EXS24 instruments (.exs) to SFZ. The samples stay where they are.
"""

import argparse
import os
import re
import sys
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import replace
from pathlib import Path

from . import exs, sfz
from .song import Song
from .substitutes import SUBSTITUTES

# Instruments which sound the same in all songs, whatever their settings.
SAME_IN_ALL_SONGS = {"drumkit diabeteman.exs"}


def index(folders: Iterable[str]) -> dict[str, list[str]]:
    """
    List the files of all folders by lower case name.
    """
    files = defaultdict(list)
    for folder in folders:
        for root, _, names in os.walk(folder):
            for name in names:
                if not name.startswith("._"):  # macOS metadata
                    files[name.lower()].append(os.path.join(root, name))
    return files


def common_tail(a: list[str], b: list[str]) -> int:
    n = 0
    while n < min(len(a), len(b)) and a[-1 - n].lower() == b[-1 - n].lower():
        n += 1
    return n


def find(sample: exs.Sample, files: dict[str, list[str]], source: Path) -> str | None:
    """
    Return the file whose folder looks most like the original one, or the closest
    one to the instrument if there are several.
    """
    folder = [part for part in re.split("[:/]", sample.folder) if part]
    return max(
        files.get(sample.name.lower(), []),
        key=lambda path: (
            common_tail(folder, path.split("/")[:-1]),
            len(os.path.commonpath([path, source])),
        ),
        default=None,
    )


def fit(zones: list[exs.Zone], low: int, high: int) -> list[exs.Zone]:
    """
    Limit zones to a range of keys. The first and last ones are extended if they
    do not reach its ends.
    """
    first = min(z.keys[0] for z in zones)
    last = max(z.keys[1] for z in zones)
    fitted = []
    for z in zones:
        start = low if z.keys[0] == first else max(low, z.keys[0])
        end = high if z.keys[1] == last else min(high, z.keys[1])
        if start <= end:
            fitted.append(replace(z, keys=(start, end)))
    return fitted


def convert(
    instrument: exs.Instrument, source: Path, folder: Path, files: dict[str, list[str]]
) -> tuple[str, list[str]]:
    """
    Return the text of an SFZ file for this folder and a list of warnings.
    """
    paths = []
    missing = []
    for sample in instrument.samples:
        path = find(sample, files, source.resolve())
        if path is None:
            missing.append(sample.name)
        else:
            path = os.path.relpath(path, folder.resolve())
        paths.append(path)
    text, warnings = sfz.write(instrument, paths)
    if missing:
        count = f"{len(missing)}/{len(paths)}"
        warnings.append(f"{count} samples not found: {', '.join(missing)}")
    return text, warnings


def write(output: Path, text: str):
    with open(output, "x", encoding="utf-8", errors="surrogateescape") as f:
        f.write(text)


def convert_plugin(
    name: str, params: dict[int, int], folder: Path, files: dict[str, list[str]]
) -> tuple[str, list[str]]:
    """
    Convert the instrument of a song. The parameters of the song replace the ones
    of the instrument.
    """
    if name.lower() in files:
        source = Path(files[name.lower()][0])
        instrument = exs.parse(source.read_bytes())
        instrument.params |= params
        return convert(instrument, source, folder, files)
    parts = SUBSTITUTES.get(name.lower(), [])
    if not parts or any(part.lower() not in files for part, _ in parts):
        raise ValueError("instrument not found")
    texts = []
    warnings = ["replaced by " + ", ".join(part for part, _ in parts)]
    ends = [key - 1 for _, key in parts[1:]] + [127]
    for (part, low), high in zip(parts, ends):
        source = Path(files[part.lower()][0])
        instrument = exs.parse(source.read_bytes())
        instrument.zones = fit(instrument.zones, low, high)
        text, extra = convert(instrument, source, folder, files)
        texts.append(text)
        warnings += extra
    return "\n".join(texts), warnings


def convert_song(song: Song, folder: Path, files: dict[str, list[str]]):
    """
    Convert the EXS24 instruments of all tracks into a new folder. Songs have
    their own settings, so the files cannot be shared between songs.
    """
    done: dict[tuple[str, frozenset[tuple[int, int]]], str] = {}
    for track in song.tracks:
        for plugin in track.plugins:
            if plugin.name != "EXS24":
                continue
            name, params = exs.plugin_settings(plugin.data)
            if not name:
                continue
            if name.lower() in SAME_IN_ALL_SONGS:
                params = {}
            key = name, frozenset(params.items())
            if key not in done:
                done[key] = ""
                try:
                    text, warnings = convert_plugin(name, params, folder, files)
                except ValueError as e:
                    song.warnings.append(f"{name}: {e}")
                    continue
                song.warnings += [f"{name}: {w}" for w in warnings]
                stem = name.removesuffix(".exs").replace("/", "_")
                number = sum(other == name for other, _ in done)
                suffix = f" {number}" if number > 1 else ""
                output = folder / f"{stem}{suffix}.sfz"
                folder.mkdir(exist_ok=True)
                write(output, text)
                done[key] = str(output.resolve())
            track.sfz = done[key]


def main():
    parser = argparse.ArgumentParser(prog="exs2sfz", description=__doc__)
    parser.add_argument(
        "-s",
        "--samples",
        action="append",
        required=True,
        help="folder to search for samples, can be repeated",
    )
    parser.add_argument("instrument", type=Path, nargs="+")
    parser.add_argument("output", type=Path, help="folder of the new .sfz files")
    args = parser.parse_args()
    files = index(map(os.path.abspath, args.samples))
    failed = False
    for source in args.instrument:
        try:
            output = args.output / (source.stem + ".sfz")
            instrument = exs.parse(source.read_bytes())
            text, warnings = convert(instrument, source, args.output, files)
            write(output, text)
            for warning in dict.fromkeys(warnings):
                print(f"{source}: warning: {warning}", file=sys.stderr)
        except (OSError, ValueError) as e:
            print(f"{source}: error: {e}", file=sys.stderr)
            failed = True
    sys.exit(failed)


if __name__ == "__main__":
    main()
