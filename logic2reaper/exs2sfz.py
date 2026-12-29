"""
Convert EXS24 instruments (.exs) to SFZ, with a copy of their samples.
"""

import argparse
import os
import re
import sys
from collections import defaultdict
from collections.abc import Iterable
from copy import deepcopy
from pathlib import Path

from . import battery, exs, library, samplers, sfz, substitutes
from .song import Song
from .substitutes import COLLECTED, REBUILT, SUBSTITUTES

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
    instrument: exs.Instrument, source: Path, files: dict[str, list[str]]
) -> tuple[str, dict[Path, str], list[str]]:
    """
    Return the text of an SFZ file, the name of the copy of each sample and a list of
    warnings.
    """
    found = [find(sample, files, source) for sample in instrument.samples]
    copies = library.unique_names(Path(path) for path in found if path)
    paths = [f"samples/{copies[Path(path)]}" if path else None for path in found]
    text, warnings = sfz.write(instrument, paths)
    missing = [s.name for s, path in zip(instrument.samples, found) if not path]
    if missing:
        count = f"{len(missing)}/{len(paths)}"
        warnings.append(f"{count} samples not found: {', '.join(missing)}")
    return text, copies, warnings


def convert_file(
    source: Path,
    top: Path,
    files: dict[str, list[str]],
    song: str = "",
    params: dict[int, int] | None = None,
    instrument: exs.Instrument | None = None,
) -> tuple[Path, list[str]]:
    """
    Convert an instrument, and the version of it which has the parameters of a song
    if there are any. Return the path of the latter and a list of warnings. The source
    does not have to exist if the instrument is given.
    """
    source = source.resolve()
    name = library.slug(source.stem)
    folder = top / library.category(source) / name
    instrument = instrument or exs.parse(source.read_bytes())
    text, copies, warnings = convert(instrument, source, files)
    if instrument.samples and not copies:
        raise ValueError("no sample found")
    for sample, copy in copies.items():
        library.copy(sample, folder / "samples" / copy)
    path = library.store(name, text, folder)
    if params:
        instrument.params |= params
        text, _, warnings = convert(instrument, source, files)
        path = library.store(f"{name}_{library.slug(song)}", text, folder)
    return path, warnings


def convert_plugin(
    name: str,
    params: dict[int, int],
    song: str,
    top: Path,
    files: dict[str, list[str]],
) -> tuple[str, list[str]]:
    """
    Convert the instrument of a song, or find its replacement. Return the path of the
    SFZ file in the library and a list of warnings.
    """
    warnings = []
    if substitute := SUBSTITUTES.get(name.lower()):
        warnings.append(f"replaced with {Path(substitute).name}")
        name, params = substitute, {}
    if name in COLLECTED:
        path = f"{name}/{Path(name).name}.sfz"
        if not (top / path).exists():
            substitutes.collect(name, top / path)
        return path, warnings
    rebuilt = REBUILT.get(name.lower())
    file = rebuilt.samples[0].name if rebuilt else name
    if file.lower() not in files:
        raise ValueError(f"{file} not found")
    source = Path(files[file.lower()][0])
    if rebuilt:
        source = source.with_name(name)
    path, extra = convert_file(source, top, files, song, params, deepcopy(rebuilt))
    return str(path.relative_to(top)), warnings + extra


def convert_kit(
    layers: list[battery.Layer],
    played: set[int],
    song: str,
    top: Path,
    files: dict[str, list[str]],
) -> str:
    """
    Convert a kit of Battery to an instrument of the library, and return its path.
    """
    name = f"battery_{library.slug(song)}"
    folder = top / "drums" / name
    found = [
        find(exs.Sample(layer.name, layer.folder, 0), files, folder) for layer in layers
    ]
    copies = library.unique_names(Path(path) for path in found if path)
    paths = [f"samples/{copies[Path(path)]}" if path else None for path in found]
    text, missing = battery.write(layers, paths, played)
    if missing:
        raise ValueError(f"samples of Battery not found: {', '.join(missing)}")
    for sample, copy in copies.items():
        library.copy(sample, folder / "samples" / copy)
    return str(library.store(name, text, folder).relative_to(top))


def convert_song(song: Song, top: Path, files: dict[str, list[str]]):
    """
    Convert the EXS24 instruments of all tracks, and find the ones that replace other
    samplers. Songs have their own settings, so the library can have several versions of
    an instrument.
    """
    done: dict[tuple[str, frozenset[tuple[int, int]]], str] = {}
    for track in song.tracks:
        for plugin in track.plugins:
            layers = []
            if plugin.name.startswith("Battery"):
                layers = battery.parse(plugin.data)
            if layers:
                played = {note.pitch for note in song.notes(track)}
                try:
                    track.sfz = convert_kit(layers, played, song.name, top, files)
                    continue
                except (OSError, ValueError) as e:
                    song.warnings.append(f"{track.name}: {e}")
            name, params, notes = samplers.choose(plugin, track.name)
            if not name:
                continue
            if plugin.name not in samplers.EXS24:
                song.warnings.append(
                    f"{track.name}: {plugin.name} replaced with {Path(name).stem}"
                )
            for note in song.notes(track) if notes else ():
                note.pitch = notes[note.pitch]
            if samplers.is_power_chords(plugin):
                samplers.add_fifths(song, track)
            if octaves := samplers.lower(name, song.notes(track)):
                song.warnings.append(
                    f"{track.name}: notes too high for {name}, lowered {octaves} octave(s)"
                )
            if name.lower() in SAME_IN_ALL_SONGS:
                params = {}
            key = name, frozenset(params.items())
            if key not in done:
                done[key] = ""
                try:
                    done[key], warnings = convert_plugin(
                        name, params, song.name, top, files
                    )
                except (OSError, ValueError) as e:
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
        "output", type=Path, help="library where the instruments are added"
    )
    args = parser.parse_args()
    files = index(map(os.path.abspath, args.samples))
    failed = False
    everything = [Path(f[0]) for name, f in files.items() if name.endswith(".exs")]
    for source in args.instrument or everything:
        try:
            _, warnings = convert_file(source, args.output, files)
            for warning in dict.fromkeys(warnings):
                print(f"{source}: warning: {warning}", file=sys.stderr)
        except (OSError, ValueError) as e:
            print(f"{source}: error: {e}", file=sys.stderr)
            failed = True
    sys.exit(failed)


if __name__ == "__main__":
    main()
