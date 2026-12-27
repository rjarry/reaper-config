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

# shared by all songs
LIBRARY = LIBRARIES / "EXS24"

# Instruments which sound the same in all songs, whatever their settings.
SAME_IN_ALL_SONGS = {"drumkit diabeteman.exs"}


def index(tops: Iterable[str]) -> dict[str, list[str]]:
    """
    List the files of all folders by lower case name.
    """
    files = defaultdict(list)
    for top in tops:
        for root, folders, names in os.walk(top):
            folders.sort()  # always use the same one of several copies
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


def store(name: str, text: str, folder: Path) -> Path:
    """
    Return the path of the SFZ file with this text. Create it if there is none, next
    to the other versions of the instrument.
    """
    path = folder / f"{name}.sfz"
    version = 1
    while path.exists():
        if path.read_bytes() == text.encode(errors="surrogateescape"):
            return path
        version += 1
        path = folder / f"{name} version {version}.sfz"
    write(path, text)
    return path


def convert_file(
    source: Path, params: dict[int, int], library: Path, files: dict[str, list[str]]
) -> tuple[Path, list[str]]:
    """
    Convert an instrument, and the version of it which has the parameters of a song
    if there are any. Return the path of the latter and a list of warnings.
    """
    source = source.resolve()
    folder = library / source.parent.name
    instrument = exs.parse(source.read_bytes())
    text, warnings = convert(instrument, source, folder, files)
    folder.mkdir(parents=True, exist_ok=True)
    path = store(source.stem, text, folder)
    if params:
        instrument.params |= params
        text, warnings = convert(instrument, source, folder, files)
        path = store(source.stem, text, folder)
    return path, warnings


def convert_plugin(
    name: str, params: dict[int, int], library: Path, files: dict[str, list[str]]
) -> tuple[str, list[str]]:
    """
    Convert the instrument of a song, or find its replacement. Return the path of the
    SFZ file and a list of warnings.
    """
    warnings = []
    if name.lower() not in files:
        if name.lower() not in SUBSTITUTES:
            raise ValueError("instrument not found")
        name, params = SUBSTITUTES[name.lower()], {}
        substitute = LIBRARIES / name
        warnings.append(f"replaced by {substitute.name}")
        if substitute.suffix == ".sfz":
            if not substitute.exists():
                raise ValueError(f'{substitute} not found, run "make install"')
            return str(substitute), warnings
        if name.lower() not in files:
            raise ValueError(f"{name} not found")
    path, extra = convert_file(Path(files[name.lower()][0]), params, library, files)
    return str(path.resolve()), warnings + extra


def convert_song(song: Song, library: Path, files: dict[str, list[str]]):
    """
    Convert the EXS24 instruments of all tracks. Songs have their own settings, so
    the library can have several versions of an instrument.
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
                    done[key], warnings = convert_plugin(name, params, library, files)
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
    parser.add_argument(
        "instrument",
        type=Path,
        nargs="*",
        help=".exs file, by default all the ones of the samples folders",
    )
    parser.add_argument(
        "output", type=Path, help="folder of the new .sfz files, by category"
    )
    args = parser.parse_args()
    files = index(map(os.path.abspath, args.samples))
    failed = False
    everything = [Path(f[0]) for name, f in files.items() if name.endswith(".exs")]
    for source in args.instrument or everything:
        try:
            _, warnings = convert_file(source, {}, args.output, files)
            for warning in dict.fromkeys(warnings):
                print(f"{source}: warning: {warning}", file=sys.stderr)
        except (OSError, ValueError) as e:
            print(f"{source}: error: {e}", file=sys.stderr)
            failed = True
    sys.exit(failed)


if __name__ == "__main__":
    main()
