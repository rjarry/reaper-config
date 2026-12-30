"""
Merge the two mono files that Pro Tools makes for each stereo recording.
"""

import wave
from pathlib import Path


def chunks(data: bytes) -> dict[bytes, bytes]:
    """
    Parts of an AIFF file by name.
    """
    found = {}
    pos = 12
    while pos + 8 <= len(data):
        size = int.from_bytes(data[pos + 4 : pos + 8], "big")
        found[data[pos : pos + 4]] = data[pos + 8 : pos + 8 + size]
        pos += 8 + size + size % 2
    return found


def read(path: Path) -> tuple[int, int, bytes]:
    """
    Return the bytes per sample, the rate and the samples of a mono file. They are in
    little-endian order.
    """
    data = path.read_bytes()
    if data[:4] != b"FORM":
        with wave.open(str(path), "rb") as f:
            if f.getnchannels() != 1:
                raise ValueError(f"{path} is not mono")
            return f.getsampwidth(), f.getframerate(), f.readframes(f.getnframes())
    if data[8:12] != b"AIFF":
        raise ValueError(f"{path} is not supported")
    parts = chunks(data)
    common = parts[b"COMM"]
    if common[:2] != b"\0\1":
        raise ValueError(f"{path} is not mono")
    width = (int.from_bytes(common[6:8], "big") + 7) // 8
    # 80 bits floating point number
    exponent, fraction = common[8:10], common[10:18]
    shift = 16383 + 63 - int.from_bytes(exponent, "big")
    rate = int.from_bytes(fraction, "big") >> shift
    samples = parts[b"SSND"][8:]
    frames = int.from_bytes(common[2:6], "big")
    swapped = bytearray(frames * width)
    for i in range(width):
        swapped[i::width] = samples[width - 1 - i : frames * width : width]
    return width, rate, bytes(swapped)


def merge(left: Path, right: Path, target: Path):
    """
    Write a stereo WAV file. The shortest side is completed with silence.
    """
    width, rate, first = read(left)
    *layout, second = read(right)
    if layout != [width, rate]:
        raise ValueError(f"{left} and {right} do not have the same format")
    size = max(len(first), len(second))
    data = bytearray(2 * size)
    for start, side in (0, first), (width, second):
        side = side.ljust(size, b"\0")
        for i in range(width):
            data[start + i :: 2 * width] = side[i::width]
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_name(target.name + ".tmp")
    with wave.open(str(partial), "wb") as f:
        f.setnchannels(2)
        f.setsampwidth(width)
        f.setframerate(rate)
        f.writeframes(data)
    partial.rename(target)
