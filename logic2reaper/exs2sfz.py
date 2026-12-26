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


def convert(source: Path, output: Path, files: dict[str, list[str]]) -> list[str]:
    """
    Write the SFZ file and return a list of warnings.
    """
    instrument = exs.parse(source.read_bytes())
    paths = []
    missing = []
    for sample in instrument.samples:
        path = find(sample, files, source.resolve())
        if path is None:
            missing.append(sample.name)
        else:
            path = os.path.relpath(path, output.parent.resolve())
        paths.append(path)
    text, warnings = sfz.write(instrument, paths)
    if missing:
        count = f"{len(missing)}/{len(paths)}"
        warnings.append(f"{count} samples not found: {', '.join(missing)}")
    with open(output, "x", encoding="utf-8", errors="surrogateescape") as f:
        f.write(text)
    return warnings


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
            for warning in dict.fromkeys(convert(source, output, files)):
                print(f"{source}: warning: {warning}", file=sys.stderr)
        except (OSError, ValueError) as e:
            print(f"{source}: error: {e}", file=sys.stderr)
            failed = True
    sys.exit(failed)


if __name__ == "__main__":
    main()
