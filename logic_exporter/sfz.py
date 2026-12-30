"""
SFZ writer for EXS24 instruments.
"""

from . import exs

UNSUPPORTED = {
    0x0A: "mono/legato",
    0x14: "glide",
    0x2C: "filter",
    0x61: "velocity crossfade",
    0xA3: "random sample selection",
    0xA4: "random velocity",
    0xAB: "unison",
}

Opcodes = dict[str, str | int | float]


def seconds(value: int) -> float:
    """
    Envelope times go from 0 to 10 seconds with a power curve.
    """
    return 10 * (value / 127) ** 4


def clamp(value: float, low: float, high: float) -> float:
    return min(high, max(low, value))


def global_opcodes(params: dict[int, int]) -> Opcodes:
    get = params.get
    bend_up = 100 * get(exs.BEND_UP, 2)
    ops: Opcodes = {
        "loop_mode": "no_loop",  # ignore the loops stored in the audio files
        # +3 dB because sfizz plays centered sounds 3 dB lower
        "global_volume": get(exs.VOLUME, 0) + 3.01,
        "polyphony": get(exs.POLYPHONY, 0),
        "bend_up": bend_up,
        "pitch_random": get(exs.RANDOM_PITCH, 0),
        "ampeg_attack": seconds(get(exs.ATTACK, 0)),
        "ampeg_hold": seconds(get(exs.HOLD, 0)),
        # Logic fades in a straight line, the default of SFZ is much faster.
        "ampeg_decay_shape": 0,
        # The parameter is the level of the lowest velocity in dB. The curve up
        # to the highest one is a guess: a straight line.
        "amp_velcurve_1": 10 ** (get(exs.VELOCITY, 0) / 20),
    }
    down = get(exs.BEND_DOWN, 2)
    ops["bend_down"] = -bend_up if down == -1 else -100 * down
    if not ops["polyphony"]:
        del ops["polyphony"]
    return ops


def envelope(params: dict[int, int], group: exs.Group | None) -> Opcodes:
    decay = seconds(params.get(exs.DECAY, 0))
    sustain = 100 * params.get(exs.SUSTAIN, 127) / 127
    release = seconds(params.get(exs.RELEASE, 0))
    if group:
        decay += group.decay / 1000
        release += group.release / 1000
        if group.sustain:
            # Instruments imported into EXS24 from other samplers have a
            # sustain of 0 and offsets between -50 and 50.
            sustain = (sustain or 50) + group.sustain
    return {
        "ampeg_decay": max(0, decay),
        "ampeg_sustain": clamp(sustain, 0, 100),
        "ampeg_release": max(0, release),
    }


def round_robin(groups: list[exs.Group], number: int) -> list[int]:
    """
    Return the groups that play in turn up to this one, the first one first.
    """
    turn: list[int] = []
    while 0 <= number < len(groups) and number not in turn:
        turn.insert(0, number)
        number = groups[number].previous
    return turn


def selection(groups: list[exs.Group], number: int) -> Opcodes:
    """
    Opcodes that make a group play only when its conditions are met.
    """
    group = groups[number]
    ops: Opcodes = {}
    if exs.CONTROLLER in group.conditions:
        controller, low, high = group.controller
        ops[f"locc{controller}"] = low
        ops[f"hicc{controller}"] = high
    if exs.ROUND_ROBIN in group.conditions:
        turn = round_robin(groups, number)
        turns = [
            round_robin(groups, i)
            for i, g in enumerate(groups)
            if exs.ROUND_ROBIN in g.conditions
        ]
        length = max(len(t) for t in turns if t[0] == turn[0])
        if length > 1:
            ops["seq_length"] = length
            ops["seq_position"] = len(turn)
    return ops


def region_opcodes(
    zone: exs.Zone, group: exs.Group | None, frames: int, tune: int
) -> Opcodes | None:
    keys, velocities = zone.keys, zone.velocities
    volume, pan = zone.volume, zone.pan
    ops: Opcodes = {}
    if group:
        low, high = group.velocities
        velocities = max(low, velocities[0]), min(high, velocities[1])
        volume += group.volume
        pan += group.pan
        if group.exclusive:
            ops["group"] = ops["off_by"] = group.exclusive
        if group.release_trigger:
            ops["trigger"] = "release"
    if velocities[0] > velocities[1]:
        return None
    ops |= {
        "lokey": keys[0],
        "hikey": keys[1],
        "pitch_keycenter": zone.key,
        "lovel": velocities[0],
        "hivel": velocities[1],
    }
    if not zone.pitch:
        ops["pitch_keytrack"] = 0
    if volume:
        ops["volume"] = volume
    if pan:
        ops["pan"] = clamp(pan, -100, 100)
    if tune + zone.tune:
        ops["tune"] = tune + zone.tune
    if zone.reverse:
        ops["direction"] = "reverse"
    if zone.start:
        ops["offset"] = zone.start
    if zone.end < frames:
        ops["end"] = zone.end - 1
    if zone.one_shot:
        ops["loop_mode"] = "one_shot"
    elif zone.loop:
        ops["loop_mode"] = "loop_continuous"
        ops["loop_start"] = zone.loop[0]
        ops["loop_end"] = zone.loop[1] - 1
        if zone.crossfade:
            ops["loop_crossfade"] = zone.crossfade / 1000
    return ops


def header(name: str, ops: Opcodes) -> str:
    values = (
        f"{k}={v:.6g}" if isinstance(v, float) else f"{k}={v}" for k, v in ops.items()
    )
    return " ".join([f"<{name}>", *values])


def write(instrument: exs.Instrument, paths: list[str | None]) -> tuple[str, list[str]]:
    """
    Return the text of the SFZ file and a list of warnings. paths has one entry
    per sample, None for missing ones.
    """
    params = instrument.params
    warnings = [
        f"{name} ignored" for key, name in UNSUPPORTED.items() if params.get(key)
    ]
    tune = 100 * (params.get(exs.COARSE_TUNE, 0) + params.get(exs.TRANSPOSE, 0))
    tune += params.get(exs.FINE_TUNE, 0)
    # By default, players apply the initial MIDI volume, which is -4 dB.
    lines = [header("control", {"set_cc7": 127})]
    lines.append(header("global", global_opcodes(params)))
    for number in sorted({z.group for z in instrument.zones}):
        group = (
            instrument.groups[number] if 0 <= number < len(instrument.groups) else None
        )
        ops = envelope(params, group)
        if group:
            if group.name:
                lines.append(f"\n// {group.name}")
            if group.polyphony:
                ops["polyphony"] = group.polyphony
            if group.conditions - {exs.ROUND_ROBIN, exs.CONTROLLER}:
                warnings.append(f"{group.name}: conditional group always plays")
            ops |= selection(instrument.groups, number)
        lines.append(header("group", ops))
        for zone in instrument.zones:
            if zone.group != number:
                continue
            if not 0 <= zone.sample < len(instrument.samples):
                warnings.append(f"zone on key {zone.key} has no sample")
                continue
            path = paths[zone.sample]
            if path is None:
                continue
            frames = instrument.samples[zone.sample].frames
            region = region_opcodes(zone, group, frames, tune)
            if region:
                # the path may contain spaces, keep it last
                lines.append(header("region", region) + f" sample={path}")
    return "\n".join(lines) + "\n", warnings
