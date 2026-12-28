#!/usr/bin/env python3
"""
Set the keys of one ini file into another one, leaving everything else as is.

configparser cannot be used: it drops the comments of reaper.ini and lowercases
its keys.
"""

import os
import re
import shutil
import sys
from collections.abc import Iterable
from typing import Any

Prefs = dict[str, dict[str, str]]


def parse(lines: Iterable[str]) -> Prefs:
    prefs: Prefs = {}
    section = ""
    for line in lines:
        line = line.strip()
        if m := re.fullmatch(r"\[(.+)\]", line):
            section = m[1]
            prefs.setdefault(section, {})
        elif "=" in line and not line.startswith("#"):
            key, value = line.split("=", 1)
            prefs[section][key] = value
    return prefs


def merge(lines: list[str], prefs: Prefs) -> list[str]:
    todo = {name: dict(keys) for name, keys in prefs.items()}
    out: list[str] = []

    def flush(section: str):
        # insert the missing keys before the blank lines that end the section
        end = len(out)
        while end > 0 and not out[end - 1].strip():
            end -= 1
        out[end:end] = [f"{k}={v}\n" for k, v in todo.pop(section, {}).items()]

    section = ""
    for line in lines:
        if m := re.fullmatch(r"\[(.+)\]", line.strip()):
            flush(section)
            section = m[1]
        key = line.split("=", 1)[0]
        if "=" in line and key in todo.get(section, {}):
            line = f"{key}={todo[section].pop(key)}\n"
        out.append(line if line.endswith("\n") else line + "\n")
    flush(section)
    for name in list(todo):
        if out:
            out.append("\n")
        out.append(f"[{name}]\n")
        flush(name)
    return out


def main():
    src, dst = sys.argv[1:]
    with open(src) as f:
        # REAPER does not expand variables, nor ~ in all settings
        prefs = parse(map(os.path.expandvars, f))
    # surrogateescape: paths stored by REAPER may not be valid UTF-8
    mode: dict[str, Any] = {
        "encoding": "utf-8",
        "errors": "surrogateescape",
        "newline": "",
    }
    old = []
    if os.path.exists(dst):
        with open(dst, **mode) as f:
            old = f.readlines()
    new = merge(old, prefs)
    if new == old:
        return
    if old:
        shutil.copy2(dst, dst + ".bak")
    with open(dst + ".tmp", "w", **mode) as f:
        f.writelines(new)
    if old:
        shutil.copymode(dst, dst + ".tmp")
    os.replace(dst + ".tmp", dst)


if __name__ == "__main__":
    main()
