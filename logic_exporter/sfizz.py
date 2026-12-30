"""
State of the sfizz VST3 plugin in a REAPER project.
"""

import struct

from .song import Effect, vst3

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


def effect(sfz: str) -> Effect:
    return vst3(
        "sfizz (SFZTools)", "sfizz.vst3", PLUGIN_ID, CLASS_ID, state(sfz), inputs=0
    )
