"""
Track templates of REAPER. Most captures of TONE3000 cannot be redistributed: the
repository only has copies of the templates without them. They are found again, by their
number, in the presets of the plugin.
"""

import argparse
import base64
import re
import struct
from collections.abc import Callable
from pathlib import Path

from . import amps, rpp

FULL, STRIPPED = ".RTrackTemplate", ".template"
MAGIC = b"T3KB"
BLOCK = re.compile(
    r'(^[ \t]*<VST "VST3: TONE3000[^\n]*\n)(.*?)(^[ \t]*>)', re.MULTILINE | re.DOTALL
)


def models(tree: amps.Tree) -> list[amps.Tree]:
    found = [tree] if tree.name == "CachedModel" else []
    return found + [m for child in tree.children for m in models(child)]


def captures() -> dict[bytes, bytes]:
    """
    Captures of all presets of the plugin, by number.
    """
    return {
        model.values["modelId"]: model.values["data"]
        for path in sorted(amps.PRESETS.rglob("*.t3kpreset"))
        for model in models(amps.read(path))
        if "data" in model.values
    }


def edit(text: str, change: Callable[[amps.Tree], None]) -> str:
    """
    Change the captures of all TONE3000 plugins of a template. See rpp.write_plugin()
    for the layout.
    """

    def replace(m: re.Match) -> str:
        data = b"".join(map(base64.b64decode, m[2].split()))
        start = data.index(MAGIC)
        reader = amps.Reader(data, start + len(MAGIC))
        state = reader.tree()
        for model in models(state):
            change(model)
        new = MAGIC + amps.write(state)
        added = len(new) - (reader.offset - start)
        size, *flags = struct.unpack_from("<3I", data, start - 20)
        inner, *version = struct.unpack_from("<2I", data, start - 8)
        end = start - 8 + size
        lines = [
            *rpp.encode(data[: start - 20] + struct.pack("<3I", size + added, *flags)),
            *rpp.encode(
                struct.pack("<2I", inner + added, *version)
                + new
                + data[reader.offset : end]
            ),
            *rpp.encode(data[end:]),
        ]
        return m[1] + "".join(f"{line}\n" for line in lines) + m[3]

    return BLOCK.sub(replace, text)


def strip(text: str, known: dict[bytes, bytes]) -> str:
    def change(model: amps.Tree):
        if known.get(model.values["modelId"]) != model.values.pop("data"):
            raise ValueError(
                "save the sound of TONE3000 as a preset of the plugin first"
            )

    return edit(text, change)


def restore(text: str, known: dict[bytes, bytes]) -> str:
    def change(model: amps.Tree):
        if model.values["modelId"] not in known:
            raise ValueError("a capture is not in the presets of TONE3000")
        model.values["data"] = known[model.values["modelId"]]

    return edit(text, change)


def main():
    parser = argparse.ArgumentParser(prog="templates", description=__doc__)
    parser.add_argument("action", choices=("strip", "restore"))
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    known = captures()
    old, new, convert = FULL, STRIPPED, strip
    if args.action == "restore":
        old, new, convert = STRIPPED, FULL, restore
    for source in sorted(args.folder.glob(f"*{old}")):
        target = source.with_suffix(new)
        if args.action == "restore" and target.exists():
            continue  # it may have changes that are not stripped yet
        try:
            text = convert(source.read_text(), known)
        except ValueError as e:
            parser.error(f"{source}: {e}")
        target.write_text(text)


if __name__ == "__main__":
    main()
