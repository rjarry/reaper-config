"""
Replace modulation effects with the JSFX of REAPER and the rotary speaker of setBfree.
The settings that Logic shows in percents are converted with a guess.
"""

import math

from .song import Effect, Plugin

OFF = -120


def level(gain: float) -> float:
    return max(OFF, 20 * math.log10(max(gain, 1e-6)))


def chorus(plugin: Plugin) -> Effect:
    mix, intensity, rate = plugin.values()[:3]
    # delay, feedback, chorus, clean delay, dry, half of the period, depth
    sliders = [20, OFF, level(mix / 100), OFF, level(1 - mix / 100)]
    sliders += [500 / max(rate, 0.01), intensity / 10]
    return Effect("JS: Delay w/Chorus", "delay/delay_chorus", sliders=sliders)


def ensemble(plugin: Plugin, warnings: list[str]) -> Effect:
    mix, _, voices, rate, intensity, *_ = plugin.values()
    warnings.append("Ensemble is mono, with only its first modulation")
    depth = intensity / 100
    sliders = [15, voices, max(rate, 0.1), depth, level(mix / 100)]
    sliders.append(level(1 - mix / 100))
    return Effect("JS: Chorus", "guitar/chorus", sliders=sliders)


def flanger(plugin: Plugin) -> Effect:
    mix, intensity, rate, feedback = plugin.values()[:4]
    # the length must be a few samples at least
    sliders = [max(1, intensity / 10), level(abs(feedback) / 100), level(mix / 100)]
    sliders += [level(1 - mix / 100), rate]
    return Effect("JS: Flanger", "guitar/flanger", sliders=sliders)


def phaser(plugin: Plugin, warnings: list[str]) -> Effect:
    v = plugin.values()
    warnings.append("Phaser has one modulation, 4 stages and no stereo")
    rate = v[0] + (v[1] - v[0]) * v[2] / 100
    mix = min(abs(v[9]) / 100, 0.5)
    sliders = [
        rate,
        v[4],
        v[5],
        min(-1, level(abs(v[7]) / 100)),
        level(mix / (1 - mix)),
    ]
    return Effect("JS: 4-Tap Phaser", "guitar/phaser", sliders=sliders)


def tremolo(plugin: Plugin, tempo: float, warnings: list[str]) -> Effect:
    depth, rate, _, _, phase = plugin.values()[:5]
    if rate < 0:
        warnings.append("synchronized speed of Tremolo unknown, set to 1/8")
        rate = tempo / 30
    sliders = [rate, max(-60, level(depth / 100)), phase / 180]
    return Effect("JS: Tremolo", "guitar/tremolo", sliders=sliders)


def scanner(plugin: Plugin) -> Effect:
    """
    Vibrato of the Hammond: V1, C1, V2, C2, V3 or C3, as in EVB3. It is a short delay
    that moves, C also has the dry signal. The scanner of the organ moves by 1.1 ms.
    """
    kind, _, rate = plugin.values()[:3]
    kind = int(kind)
    dry = OFF if kind % 2 else level(0.5)
    wet = 0 if kind % 2 else level(0.5)
    if not kind:
        dry, wet = 0, OFF
    depth = 1.1 * ((kind + 1) // 2) / 3
    sliders = [5, OFF, wet, OFF, dry, 500 / max(rate, 0.01), depth]
    return Effect("JS: Delay w/Chorus", "delay/delay_chorus", sliders=sliders)


def rotor(plugin: Plugin, warnings: list[str]) -> Effect:
    """
    The speeds of Logic are in rotations per second. The input is mono: it is the sum of
    both channels, lower the output to have their average.
    """
    _, fast, _, _, speed, *_ = plugin.values()
    warnings.append("Rotor replaced with setBfree, check its speed")
    ports = {
        "rt_speed": 8 if fast else 4,  # both rotors
        "hornlvl": -6,
        "drumlvl": -6,
        "hornrpmfast": max(100, min(1000, 60 * speed)),
        "drumrpmfast": max(60, min(600, 60 * speed * 357.3 / 423.36)),
    }
    name = "LV2: x42 Whirl - Rotary Speaker (Robin Gareus) (1->2ch)"
    uri = "http://gareus.org/oss/lv2/b_whirl#extended"
    return Effect(name, uri, inputs=1, ports=ports)
