#!/usr/bin/env python3
"""
Create a theme from the default one of REAPER and a list of changes.

Only the changes are stored in this repository: the default theme belongs to
Cockos.
"""

import importlib
import re
import sys
import zipfile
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
            new.writestr(name, data)


if __name__ == "__main__":
    main()
