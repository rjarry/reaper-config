"""
Gather a converted song and its audio files in a folder which can be moved.
"""

import os
from pathlib import Path

from . import library, rpp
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


def collect(song: Song, folder: Path):
    """
    Copy the audio files, and write the project last: if it is there, all files are.
    """
    project = folder / f"{folder.name}.rpp"
    if project.exists():
        raise FileExistsError(f"{project} already exists")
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
        library.copy(source, folder / "audio" / name)
    for user, key in users:
        setattr(user, key, f"audio/{names[Path(getattr(user, key))]}")
    folder.mkdir(parents=True, exist_ok=True)
    with open(project, "x", encoding="utf-8") as f:
        f.write(rpp.write(song))
