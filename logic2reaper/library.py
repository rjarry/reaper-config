"""
Folders of the converted instruments: <category>/<instrument>/<instrument>.sfz, with a
copy of its samples next to it. Projects refer to them relative to the library, which
is the SFZ folder of sfizz.
"""

import re
import shutil
import sys
import unicodedata
from collections.abc import Iterable
from pathlib import Path, PureWindowsPath
from xml.etree import ElementTree

SETTINGS = Path.home() / ".config/SFZTools/sfizz/settings.xml"
FOLDER = "entry[@key='user_files_dir']"

# The name of the instrument is checked first, then its folders from the closest one.
CATEGORIES = {
    "drums": r"drum|\bkit|kick|hihat",
    "synths": r"synth",
    "strings": r"string|violin|viola|cell[oi]|arco|\b(pizz|sus|trem)\b",
    "choirs": r"choir|chorus|voice",
    "woodwinds": r"sax|flute|clarinet|oboe|bassoon|woodwind",
    "brass": r"brass|trumpet|trombone|horn|tuba",
    "percussion": r"percussion|mallets|timpani",
    "bass": r"bass",
    "guitars": r"guitar",
    "keyboards": r"keyboard|organ|electric piano",
    "pianos": r"piano",
    "textures": r"textures",
}


def folder() -> str:
    """
    Return the SFZ folder in the settings of sfizz, empty if it is not set.
    """
    if not SETTINGS.exists():
        return ""
    return ElementTree.parse(SETTINGS).getroot().findtext(FOLDER) or ""


def set_folder(path: str):
    if path == folder():
        return
    root = ElementTree.Element("properties")
    if SETTINGS.exists():
        root = ElementTree.parse(SETTINGS).getroot()
    entry = root.find(FOLDER)
    if entry is None:
        entry = ElementTree.SubElement(root, "entry", key="user_files_dir")
    entry.text = path
    SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    ElementTree.ElementTree(root).write(SETTINGS, encoding="utf-8")


def slug(name: str) -> str:
    """
    Return a file name without spaces, accents and upper case letters.
    """
    name = name.replace("#", "s").replace("œ", "oe").replace("&", " and ")
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", name.lower().replace("'", "")).strip("_")


def file_slug(path: Path) -> str:
    return slug(path.stem) + path.suffix.lower()


def category(source: Path) -> str:
    for part in source.stem, *reversed(source.parts[:-1]):
        for name, pattern in CATEGORIES.items():
            if re.search(pattern, part, re.IGNORECASE):
                return name
    return "misc"


def unique_names(sources: Iterable[Path]) -> dict[Path, str]:
    """
    Name the copies of files that can have the same name in several folders.
    """
    names: dict[Path, str] = {}
    used = set()
    for source in sources:
        if source in names:
            continue
        name = file_slug(source)
        number = 1
        while name in used:
            number += 1
            name = f"{slug(source.stem)}_{number}{source.suffix.lower()}"
        names[source] = name
        used.add(name)
    return names


def copy(source: Path, target: Path):
    """
    Copy a file, except if it is already there.
    """
    if target.exists():
        if target.stat().st_size != source.stat().st_size:
            raise ValueError(f"{target} is not a copy of {source}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_name(target.name + ".tmp")
    shutil.copyfile(source, partial)
    partial.rename(target)


def store(name: str, text: str, folder: Path) -> Path:
    """
    Return the path of the SFZ file with this text. Create it if there is none.
    """
    data = text.encode(errors="surrogateescape")
    for path in sorted(folder.glob("*.sfz")):
        if path.read_bytes() == data:
            return path
    path = folder / f"{name}.sfz"
    number = 1
    while path.exists():
        number += 1
        path = folder / f"{name}_{number}.sfz"
    folder.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as f:
        f.write(data)
    return path


def flatten(source: Path, root: Path) -> str:
    """
    Return the text of an SFZ file and of the ones that it includes.
    """
    return re.sub(
        r'^#include "([^"]+)".*$',
        lambda m: flatten(root / PureWindowsPath(m[1]).as_posix(), root),
        source.read_text(encoding="utf-8", errors="surrogateescape"),
        flags=re.MULTILINE,
    )


def collect(source: Path, target: Path, settings: str = ""):
    """
    Copy an instrument of a free library with its samples and its license.
    """
    text = flatten(source, source.parent)
    if settings:
        text = text.replace("<global>", f"<global>\n {settings}", 1)
    pattern = re.compile(r"(?<=\bsample=)\S.*?(?=\s+\w+=|\s*//|\s*$)", re.MULTILINE)

    def find(m: re.Match) -> Path:
        path = source.parent / PureWindowsPath(m[0]).as_posix()
        if not path.exists():  # written on a system that ignores the case
            same = [p for p in path.parent.iterdir() if file_slug(p) == file_slug(path)]
            path = same[0] if same else path
        return path.resolve(strict=True)

    names = unique_names(map(find, pattern.finditer(text)))
    text = pattern.sub(lambda m: f"samples/{names[find(m)]}", text)
    for sample, name in names.items():
        copy(sample, target.parent / "samples" / name)
    for folder in source.parents:
        notices = [
            p
            for p in folder.iterdir()
            if re.match("licen|readme", p.name, re.IGNORECASE)
        ]
        if notices:
            break
    for notice in notices:
        copy(notice, target.parent / file_slug(notice))
    store(target.stem, text, target.parent)


if __name__ == "__main__":
    # used by the Makefile
    if len(sys.argv) > 1:
        set_folder(sys.argv[1])
    else:
        print(folder())
