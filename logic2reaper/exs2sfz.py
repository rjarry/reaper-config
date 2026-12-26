"""
Convert EXS24 instruments (.exs) to SFZ. The samples stay where they are.
"""

import argparse
import os
import re
import sys
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path

from . import exs, sfz
from .song import Song
from .substitutes import LIBRARIES, SUBSTITUTES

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
    name: str, params: dict[int, int], output: Path, files: dict[str, list[str]]
) -> tuple[str, list[str]]:
    """
    Convert the instrument of a song. The parameters of the song replace the ones
    of the instrument. Return the path of the SFZ file, which is not the output
    for instruments replaced by one of a library, and a list of warnings.
    """
    warnings = []
    if name.lower() not in files:
        if name.lower() not in SUBSTITUTES:
            raise ValueError("instrument not found")
        name, params = SUBSTITUTES[name.lower()], {}
        library = LIBRARIES / name
        warnings.append(f"replaced by {library.name}")
        if library.suffix == ".sfz":
            if not library.exists():
                raise ValueError(f'{library} not found, run "make install"')
            return str(library), warnings
        if name.lower() not in files:
            raise ValueError(f"{name} not found")
    source = Path(files[name.lower()][0])
    instrument = exs.parse(source.read_bytes())
    instrument.params |= params
    text, extra = convert(instrument, source, output.parent, files)
    output.parent.mkdir(exist_ok=True)
    write(output, text)
    return str(output.resolve()), warnings + extra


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
                stem = name.removesuffix(".exs").replace("/", "_")
                number = sum(other == name for other, _ in done)
                suffix = f" {number}" if number > 1 else ""
                output = folder / f"{stem}{suffix}.sfz"
                try:
                    done[key], warnings = convert_plugin(name, params, output, files)
                except ValueError as e:
                    warnings = [str(e)]
                song.warnings += [f"{name}: {w}" for w in warnings]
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
