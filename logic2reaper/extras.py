"""
Replace the plugins that are only used in a few songs with the effects of REAPER.
"""

import math
import struct

from . import cockos
from .compressors import waves
from .modulation import OFF, level
from .song import Effect, Plugin


def stereo_field(width: float, rotation: float, balance: float = 0) -> list[Effect]:
    """
    Width from 0 to 2 and rotation in degrees, to the right if positive.
    """
    if width == 1 and not rotation and not balance:
        return []
    width = max(0, min(2, width))
    sliders = [rotation, 100 * width, 0, max(-100, min(100, balance))]
    name = "JS: Stereo Field Manipulator"
    return [Effect(name, "loser/StereoField", sliders=sliders)]


def imager(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Waves S1. The strings of an orchestra show that the rotation has the same direction.
    """
    _, width, _, _, rotation, asymmetry, *rest = waves(plugin)
    if asymmetry or rest[-1]:
        warnings.append(f"asymmetry and shuffling of {plugin.name} ignored")
    return stereo_field(width, rotation)


def direction(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    middle_side, rotation, width = plugin.values()[:3]
    if middle_side:
        warnings.append("middle and side input of DirMixer ignored")
    return stereo_field(width, rotation)


def spreader(warnings: list[str]) -> Effect:
    """
    Both plugins move bands of the sound to the left and to the right.
    """
    warnings.append("settings of Spreader ignored")
    sliders = [50, 20, 0, 0]
    return Effect("JS: MDA Pseudo-Stereo", "Liteon/pseudostereo", sliders=sliders)


def pitch(voices: list[tuple], dry: float, wet: float) -> Effect:
    """
    ReaPitch. Each voice has a shift and a formant shift in semitones, a gain and a pan
    from -1 to 1.
    """
    state = struct.pack("<IiIII", 0, -1, len(voices), 44, 2)
    state += struct.pack("<3f", 0, wet, dry)
    for shift, formant, gain, pan in voices:
        state += struct.pack("<2f", 0, 1)
        state += struct.pack("<4f", 0.5 + shift / 48, 0.5, 0.5, 0.5)
        state += struct.pack("<3f", 0.5 + formant / 48, 0.5, 0.5)
        state += struct.pack("<2f", gain, (1 + pan) / 2)
    ident = "<56535472657063726561706974636800>"
    name = "VST: ReaPitch (Cockos)"
    return Effect(name, "reapitch.vst.so", 1919250531, ident, state)


def doubler(plugin: Plugin, warnings: list[str]) -> Effect:
    """
    Waves Doubler: up to four voices, each one with its gain, pan, pitch and delay.
    """
    v = waves(plugin)
    voices = []
    for i in range(26, 66, 10):
        enabled, gain, pan, _, cents, _ = v[i : i + 6]
        if enabled:
            voices.append((cents / 100, 0, 10 ** (gain / 20), pan / 45))
    warnings.append(f"delays and modulation of {plugin.name.split()[0]} ignored")
    return pitch(voices, 10 ** (v[2] / 20) if v[1] else 0, 1)


def vocal_transformer(plugin: Plugin, warnings: list[str]) -> Effect:
    shift, formant, mix, robot, *_ = plugin.values()
    if robot:
        warnings.append("robot mode of VocalTrf ignored")
    return pitch([(shift, formant, 1, 0)], 1 - mix / 100, mix / 100)


def exciter(plugin: Plugin) -> Effect:
    freq, _, harmonics, _ = plugin.values()[:4]
    sliders = [freq, 0, harmonics, -6]
    return Effect("JS: Exciter", "loser/Exciter", sliders=sliders)


def bitcrusher(plugin: Plugin) -> Effect:
    sliders = list(plugin.values()[:4])
    return Effect("JS: Bitcrusher", "reaper-config/bitcrusher.jsfx", sliders=sliders)


def ring_shifter(plugin: Plugin, warnings: list[str]) -> Effect:
    """
    In my songs, it moves the frequencies by less than 1 Hz, which sounds like a phaser
    of the same speed.
    """
    shift = abs(plugin.values()[1])
    if shift > 10:
        raise ValueError("the shift is too large for a phaser")
    warnings.append("Ringshift replaced with a phaser")
    sliders = [shift, 200, 7000, OFF, level(1)]
    return Effect("JS: 4-Tap Phaser", "guitar/phaser", sliders=sliders)


def deesser(plugin: Plugin) -> Effect:
    freq, _, threshold = waves(plugin)[:3]
    # stereo, high pass, no monitoring, then bandwidth, ratio, times and gain
    sliders = [0, 1, 0, max(1500, min(12000, freq)), 1.5, threshold, 4, 0, 0]
    return Effect("JS: De-esser", "Liteon/deesser", sliders=sliders)


def pitch_correction(warnings: list[str]) -> Effect:
    warnings.append("settings of PitchCor ignored, ReaTune has to be set by hand")
    ident = "<5653547265746E72656174756E650000>"
    return Effect("VST: ReaTune (Cockos)", "reatune.vst.so", 1919251566, ident)
