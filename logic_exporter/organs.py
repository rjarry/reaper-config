"""
Replace the organ of Logic with setBfree.
"""

from .song import Effect, Plugin

URI = "http://gareus.org/oss/lv2/b_synth"
DRAWBARS = ("16", "513", "8", "4", "223", "2", "135", "113", "1")


def evb3(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The names of the settings are deduced from the presets of Logic. The controls of
    setBfree have the values of MIDI controllers.
    """
    v = [int(x) for x in plugin.values()[:293]]
    volume = 10 ** (min(plugin.values()[314], 0) / 20)

    # setBfree is louder when the value of its drawbars is lower
    bars = [f"upper.drawbar{bar}" for bar in DRAWBARS]
    bars += [f"lower.drawbar{bar}" for bar in DRAWBARS]
    bars += ["pedal.drawbar16", "pedal.drawbar8"]
    values = {bar: 127 - round(x * 127 / 8) for bar, x in zip(bars, v[242:262])}

    # the vibrato goes from V1 to C3, or is disabled
    upper, lower, vibrato, percussion, third, *_ = v[262:]
    values |= {
        "percussion.enable": 127 * bool(percussion),
        "percussion.decay": 127,
        "percussion.harmonic": 0 if third else 127,
        "percussion.volume": 0,
        "vibrato.knob": 23 * max(vibrato - 1, 0),
        "vibrato.upper": 127 * bool(upper and vibrato),
        "vibrato.lower": 127 * bool(lower and vibrato),
        "swellpedal1": round(127 * volume),
        "rotary.speed-preset": 127 * bool(v[284]),
        "overdrive.enable": 0,
        "reverb.mix": 0,
    }
    state = "".join(f"M {name}={value}\n" for name, value in values.items())
    if not v[283]:
        state = "C whirl.bypass=1\n" + state
    if any(v[290:293]):
        warnings.append("equalizer of EVB3 ignored")
    warnings.append("EVB3 replaced with setBfree, check its percussion and rotor speed")
    name = "LV2i: setBfree DSP Tonewheel Organ (Robin Gareus)"
    return [Effect(name, URI, state=state.encode())]
