"""
Replace the synthesizers of Logic with Surge XT.
"""

import math
from xml.sax.saxutils import quoteattr

from .song import Effect, Plugin, vst3

# oscillators and polyphony modes of Surge XT
SINE_OSCILLATOR, MODERN = 1, 8
POLY, MONO, LEGATO = 0, 1, 4
CHORUS = 9
# modulation sources
VELOCITY, MOD_WHEEL, LFO1, LFO2 = 1, 6, 17, 18
_, TRIANGLE, SQUARE, RAMP, SMOOTH_RANDOM, RANDOM, ENVELOPE = range(7)

# Names of the settings of ES1, deduced from the presets of Logic.
ES1 = (
    "tune",
    "glide",
    "key",
    "drive",
    "form",  # ms, attack of the modulation envelope or decay if negative
    "mod_low",
    "mod_high",
    "resonance",
    "release",
    "attack",
    "sustain",
    "decay",
    "cutoff",
    "unknown",
    "env_low",
    "env_high",
    "wave",  # triangle, saw, then from square to thin pulse
    "sub",
    "octave",
    "slope",
    "mix",
    "amp_env",
    "level_low",
    "level_high",
    "mod_target",
    "lfo_target",
    "lfo_wave",
    "lfo_low",
    "lfo_high",
    "analog",
    "bend",
    "volume",
    "voices",
    "chorus",
    "rate",
)
SUB_NOISE, SUB_OFF = 6, 5
# octaves below the main oscillator and pulse width
SUBS = {0: (1, 0.5), 1: (2, 0.5), 2: (2, 0.25), 3: (1, 0.35), 4: (2, 0.35)}
# type and variant of the low pass filters: 12 dB, 18 dB, 24 dB classic and fat
SLOPES = ((1, 1), (3, 2), (10, 0), (10, 1))
LFO_WAVES = (TRIANGLE, RAMP, RAMP, SQUARE, RANDOM, SMOOTH_RANDOM)
FILTER_FM, LFO_LEVEL = 6, 7


class Patch:
    def __init__(self, name: str):
        self.name = name
        self.values: dict[str, float] = {}
        self.routes: dict[str, list[tuple[int, float]]] = {}

    def set(self, **values: float):
        self.values.update(values)

    def modulate(self, source: int, target: str, depth: float):
        """
        The depth has the unit of the target.
        """
        if depth:
            self.routes.setdefault(target, []).append((source, depth))

    def effect(self) -> Effect:
        """
        Parameters that are not set have the value of the initial patch of Surge XT.
        """
        xml = '<?xml version="1.0" encoding="UTF-8"?><patch revision="31">'
        xml += f"<meta name={quoteattr(self.name)}/><parameters>"
        for name, value in self.values.items():
            kind = 0 if isinstance(value, int) else 2
            routes = "".join(
                f'<modrouting source="{source}" depth="{depth:.6f}"/>'
                for source, depth in self.routes.get(name, [])
            )
            # some parameters are off by default
            xml += f'<{name} type="{kind}" value="{value}" deactivated="0">'
            xml += f"{routes}</{name}>"
        xml += "</parameters></patch>"
        return vst3(
            "Surge XT (Surge Synth Team)",
            "Surge-XT.vst3",
            661331015,
            "ABCDEF019182FAEB566D624153675854",
            xml.encode(),
            inputs=0,
        )


def clamp(value: float, low: float, high: float) -> float:
    return float(max(low, min(high, value)))


def seconds(ms: float) -> float:
    return clamp(math.log2(max(ms, 0.01) / 1000), -8, 5)


def level(gain: float) -> float:
    """
    Position of a level control of Surge XT.
    """
    return clamp(gain, 0, 1) ** (1 / 3)


def semitones(percent: float) -> float:
    """
    Cutoff frequency from 20 Hz to 20 kHz, relative to 440 Hz. Logic stores the square
    of the position of the slider.
    """
    position = math.sqrt(percent / 100)
    return clamp(12 * math.log2(20 * 1000**position / 440), -60, 70)


def modulator(patch: Patch, lfo: int, control: int, low: float, high: float) -> float:
    """
    Make the level of an LFO go from low to high with a controller. Return the
    largest of both.
    """
    peak = max(low, high, key=abs)
    if peak:
        name = f"a_lfo{lfo}_magnitude"
        patch.set(**{name: clamp(low / peak, 0, 1)})
        patch.modulate(control, name, (high - low) / peak)
    return peak / 100


def route(patch: Patch, source: int, target: int, amount: float, pitch: float):
    """
    The ranges of the modulations are guesses, except that small amounts of pitch
    modulation make a vibrato.
    """
    match target:
        case 0:
            patch.modulate(source, "a_pitch", pitch * amount * abs(amount))
        case 1:
            patch.modulate(source, "a_osc1_param3", amount / 2)
        case 2:
            patch.modulate(source, "a_level_o1", amount)
        case 3:
            patch.modulate(source, "a_filter1_cutoff", 60 * amount)
        case 4:
            patch.modulate(source, "a_filter1_resonance", amount)
        case 5:
            patch.modulate(source, "a_vca_level", 24 * amount)


def chorus(patch: Patch, depth: float):
    patch.set(
        fx1_type=CHORUS,
        fx1_p0=-7.0,
        fx1_p1=-1.0,
        fx1_p2=depth,
        fx1_p3=0.0,
        fx1_p6=0.5,
    )


def es1(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The cutoff frequency, the drive and the depths of the modulations are estimates.
    """
    values = plugin.values()
    v = dict(zip(ES1, values))
    patch = Patch(plugin.preset.rsplit(".", 1)[0] or "ES1")

    wave, mix = int(v["wave"]), v["mix"] / 100
    bend = int(v["bend"])
    down = int(values[35]) if len(values) > 35 and values[35] >= 0 else bend
    voices = int(v["voices"])
    patch.set(
        volume=0.0,
        polylimit=max(2, voices),
        a_polymode={0: LEGATO, 1: MONO}.get(voices, POLY),
        a_octave=int(v["octave"]) - 2,
        a_pitch=v["tune"] / 100,
        a_portamento=seconds(v["glide"]) if v["glide"] else -8.0,
        a_drift=clamp(v["analog"] / 20, 0, 1),
        a_pbrange_up=bend,
        a_pbrange_dn=down,
        a_osc1_type=MODERN,
        a_osc1_param0=float(wave == 1),
        a_osc1_param1=float(wave > 1),
        a_osc1_param2=float(wave == 0),
        a_osc1_param3=clamp(0.5 - (wave - 2) / 220, 0.03, 0.5),
        a_level_o1=level(mix),
        a_mute_o1=int(mix == 0),
    )
    sub = int(v["sub"])
    if sub in SUBS:
        octave, width = SUBS[sub]
        patch.set(
            a_osc2_type=MODERN,
            a_osc2_octave=-octave,
            a_osc2_param0=0.0,
            a_osc2_param1=1.0,
            a_osc2_param2=0.0,
            a_osc2_param3=width,
            a_level_o2=level(1 - mix),
            a_mute_o2=0,
        )
    elif sub == SUB_NOISE:
        patch.set(a_level_noise=level(1 - mix), a_mute_noise=0)
    elif sub != SUB_OFF:
        warnings.append("side chain input of ES1 ignored")

    kind, variant = SLOPES[int(v["slope"])]
    drive = 0.24 * v["drive"]
    env = 1.2 * v["env_low"]
    patch.set(
        a_level_pfg=drive,
        a_filter1_type=kind,
        a_filter1_subtype=variant,
        a_filter1_cutoff=semitones(v["cutoff"]),
        # the ladder filters are unstable above when their cutoff is high
        a_filter1_resonance=clamp(v["resonance"] / 100, 0, 0.75),
        a_filter1_keytrack=clamp(v["key"] / 100, 0, 1),
        a_filter1_envmod=clamp(env, -96, 96),
        a_env2_attack=seconds(v["attack"]),
        a_env2_decay=seconds(v["decay"]),
        a_env2_sustain=clamp(v["sustain"] / 100, 0, 1),
        a_env2_release=seconds(v["release"]),
    )
    patch.modulate(VELOCITY, "a_filter1_envmod", 1.2 * v["env_high"] - env)

    # the amplifier follows the envelope (1), or stays open while the key is down
    # with (0) or without (2) the attack
    follow = v["amp_env"] == 1
    low, high = v["level_low"], max(v["level_high"], 1)
    patch.set(
        a_env1_attack=seconds(0 if v["amp_env"] == 2 else v["attack"]),
        a_env1_decay=seconds(v["decay"]),
        a_env1_sustain=clamp(v["sustain"] / 100, 0, 1) if follow else 1.0,
        a_env1_release=seconds(v["release"]),
        # same level as ES1 at the middle velocity, if it is linear there
        a_vca_velsense=clamp(40 * math.log10((1 + low / high) / 2), -48, 0),
        a_vca_level=v["volume"] + 6 + 20 * math.log10(high / 100) - drive / 2,
    )

    target = int(v["mod_target"])
    lfo = modulator(patch, 0, MOD_WHEEL, v["lfo_low"], v["lfo_high"])
    if v["rate"] <= 0:
        warnings.append("tempo of the LFO of ES1 ignored")
    patch.set(
        a_lfo0_shape=LFO_WAVES[int(v["lfo_wave"])],
        a_lfo0_rate=clamp(math.log2(v["rate"]) if v["rate"] > 0 else 0, -7, 9),
        a_lfo0_trigmode=0,
    )
    route(patch, LFO1, int(v["lfo_target"]), -lfo if v["lfo_wave"] == 2 else lfo, 12)

    form = v["form"]
    index = 0 if target == LFO_LEVEL else 1
    patch.set(
        **{
            f"a_lfo{index}_attack": seconds(max(form, 0)),
            f"a_lfo{index}_decay": seconds(max(-form, 0)),
            f"a_lfo{index}_sustain": 0.0 if form < 0 else 1.0,
        }
    )
    if target == FILTER_FM and v["mod_high"]:
        warnings.append("filter FM of ES1 ignored")
    elif target != LFO_LEVEL:
        amount = modulator(patch, 1, VELOCITY, v["mod_low"], v["mod_high"])
        patch.set(a_lfo1_shape=ENVELOPE)
        route(patch, LFO2, target, amount, 48)

    if v["chorus"]:
        chorus(patch, 0.15 * v["chorus"])
    warnings.append("ES1 replaced with Surge XT, check its tone and level")
    return [patch.effect()]


def harmonic(number: float) -> tuple[int, float]:
    """
    Octave and semitones of an oscillator from the number of its harmonic. As on the
    DX7, 0 is one octave below the note.
    """
    pitch = 12 * math.log2(number or 0.5)
    octave = round(pitch / 12)
    return octave, pitch - 12 * octave


def fm_depth(intensity: float) -> float:
    """
    FM depth of Surge XT in dB. The modulation index is about 100 at 0 dB and follows
    its cube, the one of EFM1 is supposed to be 10 at the maximum.
    """
    return clamp(20 / 3 * math.log10(max(intensity, 1e-9) / 10), -48, 24)


def efm1(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Two sine oscillators of Surge XT, the first one is the carrier. The names of the
    settings are deduced from the presets of Logic. Only the sine waveform of the
    modulator is available.
    """
    v = plugin.values()
    patch = Patch(plugin.preset.rsplit(".", 1)[0] or "EFM1")
    voices, transpose = int(v[1]), round(v[3])
    detune, copies = v[13] / 100, (2 if v[13] else 1) * (2 if v[2] else 1)
    octave, pitch = harmonic(v[10])
    patch.set(
        volume=0.0,
        polylimit=max(2, voices),
        a_polymode={0: MONO, 1: LEGATO}.get(voices, POLY),
        a_octave=transpose // 12,
        a_pitch=transpose % 12 + v[4] / 100,
        a_portamento=seconds(v[8]) if v[8] else -8.0,
        a_osc1_octave=octave,
        a_osc1_pitch=pitch,
        a_osc1_keytrack=int(not v[15]),
        a_filter1_type=0,
        a_fm_switch=1,
        a_fm_depth=fm_depth(v[12]),
    )
    octave, pitch = harmonic(v[18])
    patch.set(a_osc2_octave=octave, a_osc2_pitch=pitch + v[19], a_osc3_octave=-1)
    for osc in 1, 2, 3:
        patch.set(
            **{
                f"a_osc{osc}_type": SINE_OSCILLATOR,
                f"a_osc{osc}_param0": 0,
                f"a_osc{osc}_param1": 0.0,
                f"a_osc{osc}_param2": 1,
                f"a_osc{osc}_param3": -60.0,
                f"a_osc{osc}_param4": 70.0,
                f"a_osc{osc}_param5": max(detune, 0.05) if osc < 3 else 0.0,
                f"a_osc{osc}_param6": copies if osc == 1 else 1,
            }
        )
    patch.set(a_level_o3=level(v[24]), a_mute_o3=int(not v[24]))

    velocity = 6 * v[6]
    patch.set(
        a_env1_attack=seconds(v[40]),
        a_env1_decay=seconds(v[42]),
        a_env1_sustain=clamp(v[43], 0, 1),
        a_env1_release=seconds(v[44]),
        a_vca_level=v[5],
        a_vca_velsense=-2 * velocity,
        a_lfo1_shape=ENVELOPE,
        a_lfo1_attack=seconds(v[29]),
        a_lfo1_decay=seconds(v[31]),
        a_lfo1_sustain=clamp(v[32], 0, 1),
        a_lfo1_release=seconds(v[33]),
        a_lfo0_shape=TRIANGLE,
        a_lfo0_rate=clamp(math.log2(max(v[48], 0.01)), -7, 9),
    )
    patch.modulate(LFO2, "a_fm_depth", fm_depth(v[12] + v[34]) - fm_depth(v[12]))
    patch.modulate(LFO2, "a_osc2_pitch", 24 * v[35])
    patch.modulate(VELOCITY, "a_fm_depth", velocity / 3)
    if v[53] > 0:
        patch.modulate(LFO1, "a_fm_depth", 12 * v[53])
    else:
        patch.modulate(LFO1, "a_pitch", 2 * v[53])
    if v[20]:
        warnings.append("waveform of the modulator of EFM1 replaced with a sine")
    warnings.append("EFM1 replaced with Surge XT, check its tone and level")
    return [patch.effect()]


def subtractive(
    name: str,
    waves: tuple[float, float, float],  # saw, pulse, triangle
    cutoff: float,  # semitones
    times: tuple[float, float, float],  # attack, decay, release in ms
    sustain: float = 1,
    octave: int = 0,
    width: float = 0.5,
    detune: float = 0,
    subs: tuple[float, float] = (0, 0),  # squares, 1 and 2 octaves below
    noise: float = 0,
    resonance: float = 0,
    key: float = 0,
    env: float = 0,  # semitones
    volume: float = 0,
) -> Patch:
    """
    Oscillator, 24 dB low pass filter, and the same envelope for it and the amplifier.
    """
    patch = Patch(name)
    patch.set(
        volume=0.0,
        a_octave=octave,
        a_osc1_type=MODERN,
        a_osc1_param3=width,
        a_level_o1=1.0,
        a_mute_o1=int(not any(waves)),
        a_level_noise=level(noise),
        a_mute_noise=int(not noise),
        a_filter1_type=SLOPES[2][0],
        a_filter1_subtype=SLOPES[2][1],
        a_filter1_cutoff=clamp(cutoff, -60, 70),
        a_filter1_resonance=clamp(resonance, 0, 0.75),
        a_filter1_keytrack=clamp(key, 0, 1),
        a_filter1_envmod=clamp(env, -96, 96),
        a_vca_level=float(volume),
    )
    for i, wave in enumerate(waves):
        patch.set(**{f"a_osc1_param{i}": float(wave)})
    if detune:
        patch.set(a_osc1_param5=detune, a_osc1_param6=3)
    for osc, sub in (2, subs[0]), (3, subs[1]):
        patch.set(
            **{
                f"a_osc{osc}_type": MODERN,
                f"a_osc{osc}_octave": 1 - osc,
                f"a_osc{osc}_param0": 0.0,
                f"a_osc{osc}_param1": 1.0,
                f"a_osc{osc}_param2": 0.0,
                f"a_level_o{osc}": level(sub),
                f"a_mute_o{osc}": int(not sub),
            }
        )
    attack, decay, release = map(seconds, times)
    for i in 1, 2:
        patch.set(
            **{
                f"a_env{i}_attack": attack,
                f"a_env{i}_decay": decay,
                f"a_env{i}_sustain": clamp(sustain, 0, 1),
                f"a_env{i}_release": release,
            }
        )
    return patch


def lfo(patch: Patch, rate: float, target: str, depth: float):
    patch.set(
        a_lfo0_shape=TRIANGLE, a_lfo0_rate=clamp(math.log2(max(rate, 0.01)), -7, 9)
    )
    patch.modulate(LFO1, target, depth)


def es_p(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    v = plugin.values()
    patch = subtractive(
        plugin.preset.rsplit(".", 1)[0] or "ES P",
        (v[2] / 100, v[3] / 100, v[1] / 100),
        semitones(v[7]),
        (v[14], v[15], v[17]),
        sustain=v[16] / 100,
        octave=int(v[0]) - 1,
        subs=(v[4] / 100, v[5] / 100),
        noise=v[6] / 100,
        resonance=v[8] / 100,
        key=v[9] / 100,
        env=1.2 * v[10],
        volume=v[20],
    )
    patch.modulate(VELOCITY, "a_filter1_envmod", 1.2 * v[11])
    # a single slider: vibrato on a side and wah on the other one
    if v[22] < 0:
        lfo(patch, v[21], "a_pitch", 12 * (v[22] / 100) ** 2)
    elif v[22]:
        lfo(patch, v[21], "a_filter1_cutoff", 0.6 * v[22])
    if v[18]:
        chorus(patch, 0.3 * v[18] / 100)
    if v[19]:
        patch.set(a_level_pfg=0.24 * v[19])
    warnings.append("ES P replaced with Surge XT, check its tone and level")
    return [patch.effect()]


def es_e(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    The first wave is a saw, the other ones are pulses that become thinner. The LFO
    changes their width.
    """
    v = plugin.values()
    pulse = v[1] > 0
    width = 0.5 - 0.45 * v[1] / 100
    patch = subtractive(
        plugin.preset.rsplit(".", 1)[0] or "ES E",
        (float(not pulse), float(pulse), 0),
        semitones(v[2]),
        (v[7], v[7], v[8]),
        octave=int(v[0]) - 1,
        width=width,
        resonance=v[3] / 100,
        env=1.2 * v[4],
        volume=v[10],
    )
    patch.modulate(VELOCITY, "a_filter1_envmod", 1.2 * v[5])
    if pulse:
        lfo(patch, v[11], "a_osc1_param3", (width - 0.05) * abs(v[12]) / 100)
    else:
        lfo(patch, v[11], "a_pitch", (v[12] / 100) ** 2)
    if v[9]:
        chorus(patch, 0.05 * v[9])
    warnings.append("ES E replaced with Surge XT, check its tone and level")
    return [patch.effect()]


def pro_53(warnings: list[str]) -> list[Effect]:
    """
    Emulation of the Prophet-5. Its settings cannot be read, use a neutral sound.
    """
    warnings.append("settings of Pro-53 unknown, choose another sound in Surge XT")
    waves = 1, 0, 0
    patch = subtractive("Pro-53", waves, 10, (5, 800, 300), 0.7, detune=0.1, env=24)
    return [patch.effect()]


def sculpture(plugin: Plugin, warnings: list[str]) -> list[Effect]:
    """
    Imitate the sounds that are not real instruments. The setting 10 is a transposition.
    """
    octave = int(plugin.values()[10]) // 12
    name = plugin.preset.rsplit(".", 1)[0]
    match name:
        case "Dark Night Pad":
            patch = subtractive(
                name, (1, 0, 0), -5, (900, 2000, 2500), detune=0.15, octave=octave
            )
            chorus(patch, 0.2)
            lfo(patch, 0.15, "a_filter1_cutoff", 8)
        case "Bowed Bass":
            patch = subtractive(
                name, (1, 0, 0), 12, (150, 500, 300), noise=0.02, octave=octave
            )
            lfo(patch, 5, "a_pitch", 0.1)
        case "Organic Matter":
            patch = subtractive(
                name, (0, 0, 1), 8, (300, 3000, 1500), 0.6, noise=0.1, octave=octave
            )
            lfo(patch, 0.3, "a_filter1_cutoff", 18)
        case _:
            raise ValueError(f"unknown sound {name!r}")
    warnings.append(f"{name} imitated with Surge XT, check its tone and level")
    return [patch.effect()]
