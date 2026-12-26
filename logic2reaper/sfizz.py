"""
State of the sfizz VST3 plugin in a REAPER project.
"""

import base64
import struct

PLUGIN_ID = 0x42313E22
CLASS_ID = "E8FAB71815ED46E38B5983101E12993F"


def state(sfz: str) -> bytes:
    """
    Session of the plugin, see plugins/clap/Session.cpp in sfizz-ui. Everything
    but the file has its default value.
    """
    path = sfz.encode("utf-8", "surrogateescape") + b"\0"
    return b"".join(
        (
            struct.pack("<Qi", 6, len(path)) + path,
            struct.pack("<f3i", 0, 64, 1, 8192),  # volume, voices, preload size
            struct.pack("<i", 1) + b"\0",  # no scale file
            struct.pack("<iff", 60, 440, 0),  # tuning
            struct.pack("<4i", 2, 1, 10, 3),  # quality
            struct.pack("<hiI", 0, -1, 0),  # pedal, keyswitch, controllers
            struct.pack("<i", 1) + b"\0",  # no keyboard mapping file
            struct.pack("<hhff", 0, 1, 0, 0),  # enabled
        )
    )


def encode(data: bytes) -> list[str]:
    return [
        base64.b64encode(data[i : i + 96]).decode() for i in range(0, len(data), 96)
    ]


def fx_chain(sfz: str) -> list[str]:
    session = state(sfz)
    chunk = struct.pack("<2I", len(session), 1) + session + bytes(8)
    # no input, two outputs
    pins = struct.pack("<6I", 0, 2, 1, 0, 2, 0)
    head = struct.pack("<2I", PLUGIN_ID, 0xFEED5EEE) + pins
    head += struct.pack("<3I", len(chunk), 1, 0xFFFF)
    return [
        "<FXCHAIN",
        "BYPASS 0 0 0",
        f'<VST "VST3i: sfizz (SFZTools)" sfizz.vst3 0 "" {PLUGIN_ID}{{{CLASS_ID}}} ""',
        *encode(head),
        *encode(chunk),
        *encode(bytes(6)),
        ">",
        ">",
    ]
