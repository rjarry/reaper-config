"""
Gather a converted song and its audio files in a folder which can be moved.
"""

import os
from pathlib import Path

from . import library, rpp, stereo
from .song import AudioItem, Song


def locate(song: Song, files: dict[str, list[str]]):
    """
    Search the audio files that are not next to the song by their name. Many songs have
    recordings with the same name: do not choose between different ones.
    """
    for track in song.tracks:
        for item in track.items:
            if not isinstance(item, AudioItem) or os.path.isabs(item.path):
                continue
            name = item.path
            found = files.get(name.lower(), [])
            if len({os.path.getsize(path) for path in found}) == 1:
                item.path = found[0]
                song.warnings.append(f"audio file {name} taken from {found[0]}")
            elif found:
                text = f"audio file {name} may be one of {', '.join(found)}"
                song.warnings.append(text)


def sides(song: Song) -> dict[Path, tuple[Path, Path]]:
    """
    Return the files of each stereo recording made of two mono files, by the path of a
    stereo one that does not exist. The items will use it.
    """
    found = {}
    for track in song.tracks:
        for item in track.items:
            if not isinstance(item, AudioItem) or not item.right:
                continue
            left, right = Path(item.path), Path(item.right)
            item.right = ""
            if not left.is_absolute() or not right.is_absolute():
                song.warnings.append(f"only one side of {item.name} found")
                continue
            name = f"{left.stem.removesuffix('.L')}.stereo.wav"
            item.path = str(left.with_name(name))
            found[Path(item.path)] = left, right
    return found


def collect(song: Song, folder: Path):
    """
    Copy the audio files, and write the project last: if it is there, all files are.
    """
    project = folder / f"{folder.name}.RPP"
    if project.exists():
        raise FileExistsError(f"{project} already exists")
    pairs = sides(song)
    users = [
        (item, "path")
        for track in song.tracks
        for item in track.items
        if isinstance(item, AudioItem) and os.path.isabs(item.path)
    ]
    users += [
        (effect, "impulse")
        for track in song.tracks + ([song.master] if song.master else [])
        for effect in track.effects
        if effect.impulse
    ]
    names = library.unique_names(Path(getattr(user, key)) for user, key in users)
    for source, name in names.items():
        target = folder / "audio" / name
        if source in pairs:
            stereo.merge(*pairs[source], target)
        else:
            library.copy(source, target)
    for user, key in users:
        setattr(user, key, f"audio/{names[Path(getattr(user, key))]}")
    folder.mkdir(parents=True, exist_ok=True)
    with open(project, "x", encoding="utf-8") as f:
        f.write(rpp.write(song))
