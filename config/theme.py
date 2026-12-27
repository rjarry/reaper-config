#!/usr/bin/env python3
"""
Create a theme from the default one of REAPER and a list of changes.

Only the changes are stored in this repository: the default theme belongs to
Cockos.
"""

import importlib
import re
import struct
import sys
import zipfile
import zlib
from pathlib import Path

ini = importlib.import_module("merge-ini")


def color(value: str) -> str:
    """
    Convert #rrggbb to the 0xbbggrr integer used in theme files. Other values are
    left as they are.
    """
    if not value.startswith("#"):
        return value
    return str(int.from_bytes(bytes.fromhex(value[1:]), "little"))


def font(value: str, size: str) -> str:
    """
    Change the size of a Windows LOGFONT structure, stored in hexadecimal and
    followed by the sum of its bytes. REAPER ignores it if the sum is wrong.
    """
    data = bytes.fromhex(value)[4:-1]
    data = (-int(size)).to_bytes(4, "little", signed=True) + data
    return (data + bytes([sum(data) & 0xFF])).hex().upper()


def set_parameters(text: str, params: dict[str, str]) -> str:
    for name, value in params.items():
        text, n = re.subn(
            rf"^(define_parameter\s+{name}\s+'[^']*'\s+)\d+",
            rf"\g<1>{value}",
            text,
            flags=re.M,
        )
        if n != 1:
            raise ValueError(f"{name}: not a parameter of this theme")
    return text


def gradient(stops: dict[int, bytes], value: int) -> bytes:
    """
    Return the color between the two closest stops.
    """
    low = max((v for v in stops if v <= value), default=min(stops))
    high = min((v for v in stops if v >= value), default=max(stops))
    part = (value - low) / (high - low) if high > low else 0
    return bytes(round(a + (b - a) * part) for a, b in zip(stops[low], stops[high]))


def set_velocity_colors(png: bytes, colors: dict[str, str]) -> bytes:
    """
    Change the color map of the notes: 12 columns for the pitches, 128 for the
    velocities, then the channels. The bottom half is for the selected notes.
    """
    stops = {int(k): bytes.fromhex(v[1:]) for k, v in colors.items()}
    width, height, depth, kind = struct.unpack_from(">2I2B", png, 16)
    chunks = []
    position = 8
    while position < len(png):
        (size,) = struct.unpack_from(">I", png, position)
        end = position + 8 + size
        chunks.append((png[position + 4 : position + 8], png[position + 8 : end]))
        position = end + 4
    pixels = bytearray(zlib.decompress(b"".join(d for n, d in chunks if n == b"IDAT")))
    stride = 1 + 3 * width
    if (depth, kind) != (8, 2) or any(pixels[::stride]):
        raise ValueError("unexpected format of the note color map")
    for y in range(height):
        for x in range(128):
            color = gradient(stops, x)
            if y >= height // 2:
                color = bytes((c + 255) // 2 for c in color)
            offset = y * stride + 1 + 3 * (12 + x)
            pixels[offset : offset + 3] = color
    new = [(n, d) for n, d in chunks if n not in (b"IDAT", b"IEND")]
    new += [(b"IDAT", zlib.compress(pixels)), (b"IEND", b"")]
    return png[:8] + b"".join(
        struct.pack(">I", len(d)) + n + d + struct.pack(">I", zlib.crc32(n + d))
        for n, d in new
    )


def main():
    changes, src, dst = map(Path, sys.argv[1:])
    prefs = ini.parse(changes.read_text().splitlines())
    colors = {k: color(v) for k, v in prefs["color theme"].items()}
    with zipfile.ZipFile(src) as old, zipfile.ZipFile(
        dst, "w", zipfile.ZIP_DEFLATED
    ) as new:
        for name in old.namelist():
            data = old.read(name)
            if name.endswith(".ReaperTheme"):
                lines = data.decode("latin-1").splitlines(keepends=True)
                old_fonts = ini.parse(lines)["REAPER"]
                fonts = {k: font(old_fonts[k], v) for k, v in prefs["fonts"].items()}
                lines = ini.merge(lines, {"color theme": colors, "REAPER": fonts})
                data = "".join(lines).encode("latin-1")
                name = f"{dst.stem}.ReaperTheme"
            elif name.endswith("/rtconfig.txt"):
                text = data.decode("latin-1")
                data = set_parameters(text, prefs["rtconfig"]).encode("latin-1")
            elif name.endswith("/midi_note_colormap.png"):
                data = set_velocity_colors(data, prefs["velocity"])
            new.writestr(name, data)


if __name__ == "__main__":
    main()
