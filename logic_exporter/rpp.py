"""
REAPER project writer.
"""

import base64
import os
import struct

from . import cockos, sfizz
from .song import TICKS, AudioItem, Effect, MidiItem, Song, Track

CUSTOM = 0x1000000  # flag of custom colors


def quote(s: str) -> str:
    for q in "\"'`":
        if q not in s:
            return q + s + q
    return "`" + s.replace("`", "'") + "`"


def midi_source(item: MidiItem, length: int) -> list[str]:
    evs = []
    for n in item.notes:
        flag = "Em" if n.mute else "E"
        off = min(length, n.tick + n.length)
        evs.append((n.tick, 2, flag, 0x90 | n.channel, n.pitch, n.velocity))
        evs.append((off, 0, flag, 0x80 | n.channel, n.pitch, 0))
    for tick, status, data1, data2 in item.controls:
        evs.append((tick, 1, "E", status, data1, data2))
    lines = ["<SOURCE MIDI", f"HASDATA 1 {TICKS} QN"]
    now = 0
    for tick, _, flag, *data in sorted(evs, key=lambda e: e[:2]):
        lines.append(f"{flag} {tick - now} " + " ".join(f"{b:02x}" for b in data))
        now = tick
    lines += [f"E {length - now} b0 7b 00", ">"]
    return lines


def audio_source(item: AudioItem) -> list[str]:
    kinds = {".flac": "FLAC", ".mp3": "MP3", ".m4a": "VIDEO"}
    kind = kinds.get(os.path.splitext(item.path)[1].lower(), "WAVE")
    lines = [f"<SOURCE {kind}", f"FILE {quote(item.path)}", ">"]
    if item.loop:
        section = ["<SOURCE SECTION", f"LENGTH {item.length * item.speed:.12f}"]
        section += [f"STARTPOS {item.offset:.12f}", "OVERLAP 0"]
        lines = section + lines + [">"]
    return lines


def write_item(song: Song, item: MidiItem | AudioItem) -> list[str]:
    start = song.seconds(item.tick)
    if isinstance(item, MidiItem):
        length = item.length
        if not item.loop:
            # Logic lets notes ring after the end of their region
            length = max([length] + [n.tick + n.length for n in item.notes])
        source = midi_source(item, length)
        seconds = song.seconds(item.tick + length) - start
        offset, speed = 0.0, 1.0
        gain, fade_in, fade_out = 0.0, 0.0, 0.0
        shape_in = shape_out = 0, 0.0
    else:
        source = audio_source(item)
        seconds = item.length
        offset, speed = 0.0 if item.loop else item.offset, item.speed
        gain, fade_in, fade_out = item.gain, item.fade_in, item.fade_out
        shape_in, shape_out = item.fade_in_shape, item.fade_out_shape
    if item.loop:
        seconds = song.seconds(item.tick + item.loop) - start
    return [
        "<ITEM",
        f"POSITION {start:.12f}",
        f"LENGTH {seconds:.12f}",
        f"LOOP {int(bool(item.loop))}",
        f"FADEIN {shape_in[0]} {fade_in:.6f} 0 {shape_in[0]} 0 {shape_in[1]:g} 0",
        f"FADEOUT {shape_out[0]} {fade_out:.6f} 0 {shape_out[0]} 0 {shape_out[1]:g} 0",
        f"MUTE {int(item.mute)} 0",
        f"NAME {quote(item.name)}",
        f"VOLPAN 1 0 {10 ** (gain / 20):.8f} -1",
        f"SOFFS {offset:.12f}",
        # keep the pitch, with the default algorithm of REAPER
        *([] if speed == 1 else [f"PLAYRATE {speed:.12f} 1 0 -1 0 0.0025"]),
        *([] if item.color is None else [f"COLOR {CUSTOM | item.color} B"]),
        *source,
        ">",
    ]


def encode(data: bytes) -> list[str]:
    return [
        base64.b64encode(data[i : i + 96]).decode() for i in range(0, len(data), 96)
    ]


def pins(count: int) -> bytes:
    """
    Connect every pin of a plugin to the track channel of the same number.
    """
    return struct.pack(f"<I{count}Q", count, *(1 << i for i in range(count)))


def write_plugin(effect: Effect) -> list[str]:
    if effect.sliders:
        values = [f"{v:.6g}" for v in effect.sliders]
        values += ["-"] * (64 - len(values))
        return [f'<JS {effect.file} ""', " ".join(values), ">"]
    if effect.ports:
        values = " ".join(f"{k} {v:g}" for k, v in effect.ports.items())
        # the input of a mono plugin also receives the right channel of the track
        pin = ["<IN_PINS", "PIN 0 0 1", ">"] if effect.inputs == 1 else []
        return [f'<LV2 "{effect.name}" {effect.file} ""', *pin, f"P {values}", ">"]
    if effect.name.startswith("LV2"):
        text = effect.state.decode().replace("\n", "\nn|")
        lines = [f'<LV2 "{effect.name}" {effect.file} ""', "<STATE"]
        lines += [f"<S {effect.file}#state 3", *f" |{text}".split("\n")]
        return [*lines, ">", ">", ">"]
    state = effect.state
    if effect.impulse:
        state += cockos.impulse(effect.impulse)
    head = struct.pack("<2I", effect.plugin_id, 0xFEED5EEE)
    head += pins(effect.inputs) + pins(2)
    head += struct.pack("<3I", len(state), effect.chunk, effect.flags)
    return [
        f'<VST "{effect.name}" {effect.file} 0 "" {effect.plugin_id}{effect.ident} ""',
        *encode(head),
        *encode(state),
        *encode(bytes(6)),
        ">",
    ]


def write_effect(song: Song, effect: Effect) -> list[str]:
    source = effect.source
    lines = [f"BYPASS {int(source is not None and source.bypass)} 0 0"]
    lines += write_plugin(effect)
    for param, points in effect.envelopes.items():
        lines += [f"<PARMENV {param} 0 1 0.5", "ACT 1 -1", "VIS 1 1 1"]
        lines += [f"PT {song.seconds(tick):.12f} {v:.8f} 0" for tick, v in points]
        lines.append(">")
    if source and source.bypass_points:
        # REAPER finds the parameter by its name, whatever the number
        lines += ["<PARMENV 0:bypass 0 1 0.5", "ACT 1 -1", "VIS 1 1 1"]
        lines += [
            f"PT {song.seconds(tick):.12f} {int(bypass)} 1"
            for tick, bypass in source.bypass_points
        ]
        lines.append(">")
    return lines


def write_effects(song: Song, tag: str, effects: list[Effect]) -> list[str]:
    if not effects:
        return []
    return [f"<{tag}", *(x for e in effects for x in write_effect(song, e)), ">"]


def write_track(song: Song, track: Track) -> list[str]:
    # REAPER applies the envelopes on top of the fader and the pan
    volume = 1.0 if track.volume_points else track.volume
    pan = 0.0 if track.pan_points else track.pan
    lines = [
        "<TRACK",
        f"NAME {quote(track.name)}",
        f"VOLPAN {volume:.8f} {pan:.6f} -1 -1 1",
        f"MUTESOLO {int(track.mute)} 0 0",
        f"MAINSEND {int(track.to_master)} 0",
    ]
    for i, source in enumerate(song.tracks):
        if source.channel is track:
            lines.append(f"AUXRECV {i} 0 1 0 0 0 0 0 0 -1:U 0 -1 ''")  # with MIDI
        for destination, gain in source.sends:
            if destination is track:
                # after the fader, without MIDI
                lines.append(f"AUXRECV {i} 0 {gain:.8f} 0 0 0 0 0 0 -1:U 31 -1 ''")
    if track.color is not None:
        # unlike items, tracks have the red in the lowest byte
        bgr = int.from_bytes(track.color.to_bytes(3, "little"), "big")
        lines.append(f"PEAKCOL {CUSTOM | bgr}")
    for tag, points, sign in (
        ("VOLENV2", track.volume_points, 1),
        ("PANENV2", track.pan_points, -1),  # REAPER envelopes have left at +1
    ):
        if points:
            lines += [f"<{tag}", "ACT 1 -1", "VIS 1 1 1", "DEFSHAPE 0 -1 -1"]
            for tick, value in points:
                lines.append(f"PT {song.seconds(tick):.12f} {sign * value:.8f} 0")
            lines.append(">")
    instrument = [sfizz.effect(track.sfz)] if track.sfz else []
    lines += write_effects(song, "FXCHAIN", instrument + track.effects)
    for item in track.items:
        lines += write_item(song, item)
    return lines + [">"]


def tempo_envelope(song: Song) -> list[str]:
    """
    Square points. The time signature is only set where it changes.
    """
    meters = {tick: (num, den) for tick, num, den in song.meters}
    lines = ["<TEMPOENVEX", "ACT 1 -1", "VIS 1 0 1", "DEFSHAPE 1 -1 -1"]
    bpm = song.tempos[0][1]
    tempos = dict(song.tempos)
    for tick in sorted(tempos.keys() | meters.keys()):
        bpm = tempos.get(tick, bpm)
        line = f"PT {song.seconds(tick):.12f} {bpm:.10f} 1"
        if tick in meters:
            num, den = meters[tick]
            line += f" {den * 65536 + num} 0 1"
        lines.append(line)
    return lines + [">"]


def write(song: Song) -> str:
    _, num, den = song.meters[0]
    lines = [
        '<REAPER_PROJECT 0.1 "7.0" 0',
        'RECORD_PATH "media" ""',
        f"TEMPO {song.tempos[0][1]:.10f} {num} {den}",
    ]
    if song.master:
        lines.append(
            f"MASTER_VOLUME {song.master.volume:.8f} {song.master.pan:.6f} -1 -1 1"
        )
        lines += write_effects(song, "MASTERFXLIST", song.master.effects)
    if len(song.tempos) > 1 or len(song.meters) > 1:
        lines += tempo_envelope(song)
    for i, (tick, name) in enumerate(song.markers, 1):
        lines.append(f"MARKER {i} {song.seconds(tick):.12f} {quote(name)} 0")
    for track in song.tracks:
        lines += write_track(song, track)
    return "\n".join(lines + [">"]) + "\n"
