"""
Convert the records of a Logic Pro X song into the neutral song model.
"""

import math
import os
import re
import struct
from collections import Counter
from fractions import Fraction
from pathlib import Path

from . import legacy, lso, palette, projectdata
from .projectdata import (
    END,
    EVENT_ORIGIN,
    REGION_ORIGIN,
    Record,
    events,
    pstr,
    s8,
    s32,
    u16,
    u32,
)
from .song import TICKS, AudioItem, MidiItem, Note, Plugin, Song, Track

ARRANGE = (0x17, 1)
TEMPO = (0x03, 0)
METER = (0x01, 0)
MARKERS = (0x16, 1)
# types of channel strips
AUX = 0x42
MONO_OUTPUT = 0x44
BUS = 0x45
OUTPUT = 0x4C
NO_OUTPUT = 0xFFFF
MIXER = 0x240000  # strips and plugins of the main audio driver
UNITY = 90  # fader value for 0 dB
BYPASS = 56  # automated parameter of a channel that bypasses its first plugin
DYNAMICS = {0: 1.0, 6: 1.0, 8: 1.12, 10: 1.5, 12: 2.0, 14: 4.0, 16: 4.0, 18: 4.0}
CONTAINERS = (b"EVAW", b"FFIA", b"ffac", b" A4M")


class Sequence:
    def __init__(self, header: Record):
        self.header = header.payload
        self.name = pstr(self.header, 0x10)
        size = u16(self.header, 0x10)
        tail = self.header[0x12 + size + size % 2 :]
        self.color = palette.region_color(tail[9])
        self.length = u32(tail, 0x3C)
        self.start = s32(tail, 0xE0)
        self.rows: list[bytes] = []
        self.events: list[bytes] = []


def cstr(b: bytes) -> str:
    return b.split(b"\0")[0].decode("latin-1").strip()


def panning(value: int) -> float:
    """
    REAPER lowers the other side in a straight line. Logic does it with the same curve
    as the one of its faders, measured on a stereo track.
    """
    pan = max(-1.0, (value - 64) / 63)
    return math.copysign(1 - (1 - abs(pan)) ** 2, pan)


def rtf_text(rtf: str) -> str:
    text = re.sub(r"\{\\(fonttbl|colortbl|\*)[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", rtf)
    text = re.sub(
        r"\\'([0-9a-f]{2})", lambda m: bytes.fromhex(m[1]).decode("cp1252"), text
    )
    text = re.sub(r"\\u(\d+) ?", lambda m: chr(int(m[1])), text)
    text = re.sub(r"\\[a-z]+-?\d* ?|[\x00-\x1f]", " ", text)
    return " ".join(re.sub(r"[{}\\]", "", text).split())


def fader(coarse: int, precise: int) -> float:
    """
    Convert the position of a fader to a gain. The precise position is not set
    or damaged in some songs.
    """
    if precise >> 24 != coarse:
        precise = coarse << 24
    return (precise / (UNITY << 24)) ** 2


def read_apple_loop(path: str) -> tuple[int, int] | None:
    """
    Read the number of frames and beats of an AIFF file with the data of an Apple Loop,
    which Logic plays at the tempo of the song.
    """
    if not os.path.isfile(path):
        return None
    frames = beats = 0
    with open(path, "rb") as f:
        if f.read(12)[:4] != b"FORM":
            return None
        while len(head := f.read(8)) == 8:
            kind, size = struct.unpack(">4sI", head)
            end = f.tell() + size + size % 2
            if kind == b"COMM":
                (frames,) = struct.unpack(">2xI", f.read(6))
            elif kind == b"basc":
                count, loop = struct.unpack(">4xI8xH", f.read(18))
                beats = count if loop == 1 else 0  # or it is played once, as it is
            f.seek(end)
    return (frames, beats) if frames and beats else None


class Importer:
    def __init__(self, bundle: str | Path, records: list[Record]):
        self.bundle = Path(bundle)
        self.records = records
        self.warnings: list[str] = []
        self.sequences: dict[tuple[int, int], Sequence] = {}
        self.regions: dict[tuple[int, int], bytes] = {}
        self.files: dict[int, tuple[str, int]] = {}
        self.objects: dict[int, bytes] = {}
        # files by lower case name, per folder
        self.disk: dict[Path, dict[str, Path]] = {}
        self.index()

    def index(self):
        current = None
        strips = []
        # auxiliary channels of recent songs have other input numbers
        self.new_inputs = False
        # destination and gain
        self.sends: dict[int, list[tuple[int, float]]] = {}
        self.plugins: dict[int, list[Plugin]] = {}
        for r in self.records:
            if r.tag == "MSeq":
                current = Sequence(r)
                self.sequences[r.cls, r.idx >> 18] = current
            elif r.tag == "Trak":
                assert current
                current.rows.append(r.payload)
            elif r.tag == "EvSq" and (r.cls, r.idx >> 18) in self.sequences:
                self.sequences[r.cls, r.idx >> 18].events = list(events(r.payload))
            elif r.tag == "Envi":
                self.objects[r.idx >> 16] = r.payload
            elif r.tag == "AuRg":
                self.regions[r.idx >> 18, r.ordinal >> 16] = r.payload
            elif r.tag == "AuFl":
                self.files[r.idx >> 18] = self.audio_file(r.payload)
            elif r.tag == "AuCO" and r.idx == MIXER and len(r.payload) > 0x7C:
                strips.append((r.payload[4], u16(r.payload, 6), r.ordinal, r.payload))
            elif r.tag == "AuCU" and r.idx == MIXER and u16(r.payload, 4) == 0:
                gain = fader(r.payload[0x11], u32(r.payload, 0x18))
                send = u16(r.payload, 0x14), gain
                self.sends.setdefault(r.ordinal, []).append(send)
                self.new_inputs |= r.payload[0x10] == 1
            elif r.tag == "AuCU" and r.idx == MIXER and u16(r.payload, 4) in (1, 2):
                self.plugins.setdefault(r.ordinal, []).append(self.plugin(r))
        # Environment objects refer to strips by their rank per type and number.
        self.strips = [s[2:] for s in sorted(strips)]

    def audio_file(self, p: bytes) -> tuple[str, int]:
        name = p[10 : 10 + 2 * u16(p, 8)].decode("utf-16-le")
        pos = max(p.find(tag) for tag in CONTAINERS)
        if pos < 0:
            self.warnings.append(f"{name}: unknown audio file type")
            return name, 44100
        return name, u32(p, pos + 0x14)

    def plugin(self, r: Record) -> Plugin:
        p = r.payload
        return Plugin(
            slot=u16(p, 6),
            name=cstr(p[0x78:0x84]),
            preset=cstr(p[0x0E:0x4E]),
            vendor=p[0x84:0x88][::-1].decode("latin-1"),
            data=p,
            bypass=u16(p, 0x70) != 0,
        )

    def find_audio(self, name: str) -> str:
        folder = self.bundle.parent
        if folder.name.endswith((" Backups", ".bak")):
            folder = folder.parent
        for root in (self.bundle, folder):
            if root not in self.disk:
                # "Undo Data" has folders named after audio files
                files = [path for path in root.rglob("*") if path.is_file()]
                # exports may hold other versions in deeper folders
                files.sort(key=lambda path: -len(path.parts))
                self.disk[root] = {path.name.lower(): path for path in files}
            if name.lower() in self.disk[root]:
                return str(self.disk[root][name.lower()].resolve())
        self.warnings.append(f"audio file not found: {name}")
        return name

    def convert(self) -> Song:
        # the first bar is not always at the start of the song
        self.origin = EVENT_ORIGIN + self.sequences[ARRANGE].start
        song = Song(
            name=self.bundle.stem,
            tempos=self.tempos(),
            meters=self.meters(),
            markers=self.markers(),
            warnings=self.warnings,
        )
        self.song = song
        self.paths: dict[int, str] = {}
        self.channels: list[tuple[Track, int]] = []  # and channel strip number
        arrange = self.sequences[ARRANGE]
        tracks = []
        channels: dict[int, list[Track]] = {}
        for row in arrange.rows:
            if len(row) <= 12:
                continue  # end of list
            tracks.append(self.track(row))
            channels.setdefault(u32(row, 8), []).append(tracks[-1])
        for ev in arrange.events:
            tracks[u16(ev, 0x14) - 1].items += self.items(ev)
        for row, track in zip(arrange.rows, tracks):
            if track.name.startswith("@") and track.items:
                track.name = track.items[0].name
            # Tracks have their own color but it is almost never set
            colors = Counter(item.color for item in track.items)
            if colors:
                track.color = colors.most_common(1)[0][0]
            if self.is_sections(track):
                # Logic may also have them as markers
                song.markers = [(round(i.tick), i.name) for i in track.items]
                track.items = []
                if not any(track is t for t, _ in self.channels):
                    continue
            if row[0] == 3:
                song.master = track
            else:
                song.tracks.append(track)
        if song.master is None:
            # older songs do not mark it, use the first stereo output
            for number, (_, strip) in enumerate(self.strips):
                if strip[4] == OUTPUT and u16(strip, 6) == 0:
                    song.master = Track(name="Master")
                    self.set_channel(song.master, number)
                    break
        self.unroll_loops()
        self.automation(channels)
        self.route(song)
        self.share_channels(song)
        return song

    def tempos(self) -> list[tuple[int, float]]:
        events = {
            u32(ev, 4) - self.origin: u32(ev, 0x10) / 10000
            for ev in self.sequences[TEMPO].events
            if ev[0] == 0x60
        }
        points = sorted(events.items())
        first = max((p for p in points if p[0] <= 0), default=points[0])
        return [(0, first[1]), *(p for p in points if p[0] > max(0, first[0]))]

    def meters(self) -> list[tuple[int, int, int]]:
        events = {
            u32(ev, 4) - self.origin: (ev[0x0C] & 0x7F, 2 ** ev[0x0B])
            for ev in self.sequences[METER].events
            if ev[0] == 0x30
        }
        points = [(tick, *sig) for tick, sig in sorted(events.items())]
        first = max((p for p in points if p[0] <= 0), default=points[0])
        tick, num, den = first
        meters = [(0, num, den)]
        # the song can start in the middle of a bar
        if pickup := tick % (4 * TICKS * num // den):
            whole = Fraction(pickup, 4 * TICKS)
            beat = max(4, whole.denominator)
            if beat > 64:
                self.warnings.append("bars are not aligned with the regions")
            else:
                meters = [(0, int(whole * beat), beat), (pickup, num, den)]
        later = [p for p in points if p[0] > max(0, tick)]
        return [m for m in meters if not later or m[0] < later[0][0]] + later

    def markers(self) -> list[tuple[int, str]]:
        if MARKERS not in self.sequences:
            return []
        texts = {
            r.idx >> 16: r.payload[0x62:].split(b"\0")[0].decode("latin-1")
            for r in self.records
            if r.tag == "TxSq"
        }
        markers: list[tuple[int, str]] = []
        for ev in self.sequences[MARKERS].events:
            if ev[0] == 0x12:
                name = rtf_text(texts.get(u32(ev, 0x10), ""))
                name = name.replace("##", str(len(markers) + 1))
                markers.append((max(0, u32(ev, 4) - self.origin), name))
        return markers

    def track(self, row: bytes) -> Track:
        obj = self.objects.get(u32(row, 8))
        if obj is None:
            self.warnings.append("track without mixer channel")
            return Track(name="@")
        track = Track(name=pstr(obj, 0x9E))
        size = u16(obj, 0x9E)
        tail = obj[0xA0 + size + size % 2 :]
        if tail[5] != 1:
            if track.name != "No Output":
                self.warnings.append(f"{track.name}: external MIDI track")
            return track
        if u16(tail, 0) > len(self.strips):
            self.warnings.append(f"{track.name}: mixer channel not found")
            return track
        self.set_channel(track, u16(tail, 0) - 1)
        return track

    def is_sections(self, track: Track) -> bool:
        """
        Tell if a track only names the parts of the song with empty regions, as was
        done before Logic had markers. Names that repeat are chords.
        """
        names = {item.name for item in track.items}
        return 1 < len(names) == len(track.items) and not any(
            isinstance(i, AudioItem) or i.notes or i.controls for i in track.items
        )

    def set_channel(self, track: Track, number: int):
        ordinal, strip = self.strips[number]
        track.volume = fader(strip[0x55], u32(strip, 0x74))
        track.pan = panning(strip[0x59])
        track.mute = bool(strip[0x5A] & 1)
        track.plugins = sorted(self.plugins.get(ordinal, []), key=lambda p: p.slot)
        self.channels.append((track, number))

    def receivers(self, bus: int) -> list[int]:
        """
        Return the channel strips that play a bus: auxiliary channels that have
        it as input, or the one of the bus itself.
        """
        found, own = [], []
        first = self.count(OUTPUT)
        if self.new_inputs:
            first = self.count(MONO_OUTPUT) + first // 2
        for number, (_, strip) in enumerate(self.strips):
            if strip[4] == AUX and u16(strip, 0x5E) == first + bus:
                found.append(number)
            elif strip[4] == BUS and u16(strip, 6) == bus:
                own.append(number)
        return found or own

    def count(self, kind: int) -> int:
        return sum(strip[4] == kind for _, strip in self.strips)

    def route(self, song: Song):
        """
        Add a track for every bus that receives something. Destinations are
        numbered from the first hardware output, buses come after them.
        """
        names = {}
        for obj in self.objects.values():
            size = u16(obj, 0x9E)
            tail = obj[0xA0 + size + size % 2 :]
            if tail[5] == 1:
                names[u16(tail, 0) - 1] = pstr(obj, 0x9E)
        tracks = {number: track for track, number in reversed(self.channels)}
        for track, number in self.channels:  # grows in the loop
            if track is song.master:
                continue
            ordinal, strip = self.strips[number]
            routes = []
            for bus, gain in self.sends.get(ordinal, []):
                bus -= self.count(MONO_OUTPUT)
                if not gain:
                    continue
                receivers = self.receivers(bus)
                if not receivers or any(
                    r in names or self.plugins.get(self.strips[r][0]) for r in receivers
                ):
                    routes.append((bus, gain))
                else:
                    # Logic does not play it, it would only double the track
                    self.warnings.append(f"{track.name}: send to unused bus {bus + 1}")
            output = u16(strip, 0x5C)
            if self.count(OUTPUT) <= output < NO_OUTPUT:
                routes.append((output - self.count(OUTPUT), 1.0))
                track.to_master = False
            elif output == NO_OUTPUT:
                track.to_master = False
            for bus, gain in routes:
                receivers = self.receivers(bus)
                if not receivers:
                    self.warnings.append(f"{track.name}: destination of send not found")
                for receiver in receivers:
                    if receiver not in tracks:
                        name = names.get(receiver, f"Bus {bus + 1}")
                        tracks[receiver] = Track(name=name)
                        self.set_channel(tracks[receiver], receiver)
                        song.tracks.append(tracks[receiver])
                    if tracks[receiver] is not track:
                        track.sends.append((tracks[receiver], gain))

    def share_channels(self, song: Song):
        """
        Tracks with the same channel strip are mixed before its instrument and effects.
        """
        first: dict[int, Track] = {}
        for track, number in self.channels:
            if track is song.master or first.setdefault(number, track) is track:
                continue
            track.channel = first[number]
            track.volume, track.pan, track.mute = 1.0, 0.0, False
            track.volume_points, track.pan_points = [], []
            track.plugins, track.sends, track.to_master = [], [], False

    def items(
        self, ev: bytes, origin: float = 0, end: float = END
    ) -> list[MidiItem | AudioItem]:
        """
        Convert a region placement. Take folders yield the active take or comp.
        """
        tick = origin + u32(ev, 4) - REGION_ORIGIN + u16(ev, 2) / 65536
        if ev[0] == 0x24:
            return self.audio_item(ev, tick, end)
        if ev[0] != 0x20:
            self.warnings.append(f"unknown region type {ev[0]:#x}")
            return []
        seq = self.sequences.get((0x17, u32(ev, 0x20) // 4))
        if seq is None:
            self.warnings.append(f"content of a region not found at tick {tick:.0f}")
            return []
        if not seq.rows:
            return [self.midi_item(ev, seq, tick)]
        items: list[MidiItem | AudioItem] = []
        for child in seq.events:
            if not u32(child, 0x0C) & 0x10:
                items += self.items(child, tick, tick + seq.length)
        for item in items:
            item.mute |= bool(u32(ev, 0x0C) & 1)
        return items

    def loop_length(self, ev: bytes) -> int:
        if not u32(ev, 0x0C) & 0x200:
            return 0
        return u32(ev, 0x1C)

    def midi_item(self, ev: bytes, seq: Sequence, tick: float) -> MidiItem:
        item = MidiItem(
            tick=tick,
            length=seq.length,
            name=seq.name,
            mute=bool(u32(ev, 0x0C) & 1),
            loop=self.loop_length(ev),
            color=seq.color,
        )
        dynamics = DYNAMICS.get(ev[0x31] & 0x7F)
        if dynamics is None:
            self.warnings.append(
                f"{seq.name}: unknown dynamics setting {ev[0x31] & 0x7F}"
            )
            dynamics = 1.0
        flagged = 0
        for e in seq.events:
            kind = e[0] & 0xF0
            pos = u32(e, 4) - EVENT_ORIGIN
            if pos < 0 or pos >= seq.length:
                continue
            if kind == 0x90:
                flagged += e[0x0B] >> 7
                velocity = round((e[0x0B] & 0x7F) * dynamics) + s8(ev, 0x34)
                item.notes.append(
                    Note(
                        tick=pos,
                        length=max(1, u32(e, 0x1C)),
                        channel=e[0] & 0x0F,
                        pitch=min(127, max(0, e[0x0C] + s8(ev, 0x35))),
                        velocity=min(127, max(1, velocity)),
                        mute=bool(e[0x0F] & 0x10),
                    )
                )
            elif kind in (0xC0, 0xD0):  # these only have one value
                item.controls.append((pos, e[0], e[0x0B], 0))
            elif kind in (0xA0, 0xB0, 0xE0):
                # the high bits are flags, for example inside of ramps
                item.controls.append((pos, e[0], e[0x0C] & 0x7F, e[0x0B] & 0x7F))
            else:
                self.warnings.append(f"{seq.name}: event {e[0]:#x} ignored")
        if flagged:
            self.warnings.append(f"{seq.name}: {flagged} notes with an unknown flag")
        return item

    def audio_item(
        self, ev: bytes, tick: float, end: float
    ) -> list[MidiItem | AudioItem]:
        index = u32(ev, 0x2C) >> 2
        region = self.regions.get((index, u32(ev, 0x28)))
        if region is None:
            self.warnings.append(f"audio region not found at tick {tick:.0f}")
            return []
        name, rate = self.files[index]
        if index not in self.paths:
            self.paths[index] = self.find_audio(name)
        speed = 1.0
        if apple_loop := read_apple_loop(self.paths[index]):
            frames, beats = apple_loop
            seconds = self.song.seconds(tick + beats * TICKS) - self.song.seconds(tick)
            speed = frames / rate / seconds
        length = u32(region, 0x16) / rate / speed
        # the position is the one of the anchor, it is only set in .lso songs
        if anchor := u32(region, 0x1E):
            start = self.song.seconds(tick) - anchor / rate / speed
            tick = self.song.ticks(start)
        if end != END:
            limit = self.song.seconds(end) - self.song.seconds(tick)
            length = min(length, limit)
        tenths = (ev[0x30] & 0x1F ^ 0x10) - 0x10
        if s8(ev, 0x32) or s8(ev, 0x35):
            self.warnings.append(f"{name}: region transposition ignored")
        item = AudioItem(
            tick=tick,
            offset=u32(region, 6) / rate,
            length=length,
            name=pstr(region, 0x4A),
            path=self.paths[index],
            speed=speed,
            gain=s8(ev, 0x34) + tenths / 10,
            fade_in=(u32(ev, 0x4C) & 0xFFFFFF) / 1000,
            fade_out=(u32(ev, 0x48) & 0xFFFFFF) / 1000,
            mute=bool(u32(ev, 0x0C) & 1),
            loop=self.loop_length(ev),
            color=palette.AUDIO,
        )
        return [item]

    def unroll_loops(self):
        """
        Endless loops stop at the next region of the track or at the end of the
        last region of the song.
        """
        song = self.song

        def end(item: MidiItem | AudioItem) -> float:
            if isinstance(item, MidiItem):
                return item.tick + item.length
            return song.ticks(song.seconds(item.tick) + item.length)

        last = max((end(i) for t in song.tracks for i in t.items), default=0)
        for track in song.tracks:
            track.items.sort(key=lambda i: i.tick)
            for i, item in enumerate(track.items):
                if not item.loop:
                    continue
                stops = [n.tick for n in track.items[i + 1 :] if n.tick > item.tick]
                stop = min(stops, default=max(last, end(item)))
                item.loop = min(item.loop, stop - item.tick)

    def automation(self, channels: dict[int, list[Track]]):
        for root in self.sequences.values():
            for ev in root.events if root.name == "Automation" else []:
                seq = self.sequences.get((0x17, u32(ev, 0x20) // 4))
                if ev[0] != 0x20 or seq is None or seq.name != "*Automation":
                    continue
                volume, pan = [], []
                params: dict[tuple[int, int], list[tuple[int, int]]] = {}
                for e in seq.events:
                    tick = max(0, u32(e, 4) - EVENT_ORIGIN)
                    value = e[0x0B] & 0x7F  # the high bit is set inside of ramps
                    if e[0] == 0xB0 and e[0x0C] == 7:
                        volume.append((tick, (value / UNITY) ** 2))
                    elif e[0] == 0xB0 and e[0x0C] == 10:
                        pan.append((tick, panning(value)))
                    elif e[0] >> 4 == 5:
                        params.setdefault((e[0] & 15, e[0x0C]), []).append(
                            (tick, value)
                        )
                tracks = channels.get(u32(ev, 0x10), [])
                if not tracks and seq.events:
                    self.warnings.append("automation of a channel without track")
                for track in tracks:
                    track.volume_points = volume
                    track.pan_points = pan
                    for p in track.plugins:
                        switch = params.get((0, BYPASS + p.slot), [])
                        p.bypass_points = [(t, v != 0) for t, v in switch]
                        p.automation = {
                            n: v
                            for (slot, n), v in params.items()
                            if slot == p.slot + 1
                        }


def load(path: str | Path) -> Song:
    """
    Load the first alternative of a .logicx bundle, a .logic bundle or a .lso
    file.
    """
    bundle = Path(path)
    alternatives = sorted(bundle.glob("Alternatives/*/ProjectData"))
    documents = sorted(bundle.glob("**/documentData"))
    warnings: list[str] = []
    if alternatives:
        records = projectdata.parse(alternatives[0].read_bytes())
    elif documents:
        records = legacy.parse(documents[0].read_bytes())
    elif bundle.is_file():
        reader = lso.Lso(bundle.read_bytes())
        records = reader.translate()
        warnings = reader.warnings
    else:
        raise ValueError(f"{path}: not a Logic song")
    importer = Importer(bundle, records)
    importer.warnings += warnings
    if len(alternatives) > 1:
        importer.warnings.append(f"{len(alternatives) - 1} other alternatives ignored")
    return importer.convert()
