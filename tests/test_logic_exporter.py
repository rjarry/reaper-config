import base64
import json
import plistlib
import struct
import tempfile
import unittest
import zlib
from pathlib import Path
from typing import Any
from unittest import mock
from xml.etree import ElementTree

from logic_exporter import (
    amps,
    battery,
    cockos,
    compressors,
    effects,
    exs,
    exs2sfz,
    fm7,
    guitarrig,
    legacy,
    logicx,
    lso,
    projectdata,
    rpp,
    samplers,
    septima,
    templates,
)
from logic_exporter.song import (
    TICKS,
    AudioItem,
    Effect,
    MidiItem,
    Note,
    Plugin,
    Song,
    Track,
)


def record(tag: str, cls: int, idx: int, payload: bytes, ordinal: int = 0) -> bytes:
    head = tag[::-1].encode() + struct.pack(
        "<HHIIHHII", 1, cls, idx, ordinal, 0, 0, 0, 2
    )
    return (head + struct.pack("<I", len(payload))).ljust(36, b"\0") + payload


def words(*args: bytes) -> bytes:
    """
    Build an event list with one bytes object per event.
    """
    end = struct.pack("<IIII", 0xF1, projectdata.END, 0, 0)
    return b"".join(args) + end


def event(size: int, **fields: bytes) -> bytes:
    ev = bytearray(size)
    for word in range(16, size, 16):
        ev[word + 7] = 0x80
    for key, value in fields.items():
        off = int(key[1:], 16)
        ev[off : off + len(value)] = value
    return bytes(ev)


def le32(value: int) -> bytes:
    return struct.pack("<I", value)


def sequence(name: str, length: int = 0, color: int = 0) -> bytes:
    p = bytes(0x10) + struct.pack("<H", len(name)) + name.encode()
    p += bytes(len(name) % 2 + 9) + bytes([color]) + bytes(0x3C - 10)
    return p + le32(length) + bytes(16)


def project() -> bytes:
    strip = bytearray(0x80)
    strip[4] = 0x43
    strip[0x59] = 127
    strip[0x55] = 45
    strip[0x74:0x78] = le32(45 << 24)
    obj = bytes(0x9E) + struct.pack("<H", 5) + b"piano\0" + bytes([1, 0, 0, 0, 0, 1])
    row = bytes(8) + le32(0x58) + bytes(8)
    placement = event(
        80,
        _00=b"\x20",
        _04=le32(34560 + 3840),
        _0c=le32(0x200),
        _14=b"\1",
        _1c=le32(projectdata.END),
        _20=le32(5 * 4),
        _31=b"\6",
        _35=b"\x02",
    )
    note = event(32, _00=b"\x93", _04=le32(38400 + 480), _0b=b"\x50\x3c", _1c=le32(240))
    outside = event(32, _00=b"\x90", _04=le32(38400 + 960), _0b=b"\x50\x3c")
    tempo = event(32, _00=b"\x60", _04=le32(38400), _10=le32(600000))
    faster = event(32, _00=b"\x60", _04=le32(38400 + 3840), _10=le32(1200000))
    meter = event(80, _00=b"\x30", _04=le32(960), _0b=b"\2\3")
    body = (
        record("MSeq", 3, 0, sequence("tempo"))
        + record("EvSq", 3, 0, words(tempo, faster))
        + record("MSeq", 1, 0, sequence("meter"))
        + record("EvSq", 1, 0, words(meter))
        + record("AuCO", 14, logicx.MIXER, bytes(strip))
        + record("AuCO", 14, logicx.MIXER, event(168, _04=b"\x4c"))
        + record("Envi", 20, 0x58 << 16, obj)
        + record("MSeq", 0x17, 1 << 18, sequence("song"))
        + record("Trak", 0x17, 1 << 18, row)
        + record("EvSq", 0x17, 1 << 18, words(placement))
        + record("MSeq", 0x17, 5 << 18, sequence("riff", 960, 25))
        + record("EvSq", 0x17, 5 << 18, words(note, outside))
    )
    return projectdata.MAGIC + bytes(12) + le32(len(body)) + bytes(4) + body


def directory(
    order: str, header: bytes, start: int, tables: dict[int, dict[int, bytes]]
) -> bytes:
    """
    Memory dump of the objects of a song, preceded by tables of pointers.
    """
    base = 0x2BEA0000
    first = start + 4 * (legacy.TABLES + 1)
    end = first + 4 * sum(max(t) + 1 for t in tables.values())
    starts, pointers, objects = [], b"", b"undo history"
    for i in range(legacy.TABLES):
        starts.append(base + first + len(pointers))
        table = tables.get(i, {})
        for k in range(max(table, default=-1) + 1):
            offset = end + len(objects) if k in table else end
            pointers += struct.pack(order + "I", base + offset)
            objects += table.get(k, b"")
    starts.append(base + end)
    head = header.ljust(12, b"\0") + struct.pack(order + "I", base)
    head = head.ljust(start, b"\0") + struct.pack(f"{order}{len(starts)}I", *starts)
    return head + pointers + objects


def buses(order: str) -> bytes:
    """
    End of a channel strip with a send to the first bus, the strip of that bus
    and two mono outputs that make a stereo one.
    """
    chunks = struct.pack(
        order + "I4H4xxBxxHxxI16x", 44, legacy.SEND, 0, 0, 0x1234, 45, 2, 0
    )
    for kind, number in (0x44, 0), (0x44, 1), (0x45, 0), (0x4C, 0):
        chunk = struct.pack(order + "I4H", 168, kind, number, 0, 0x1235).ljust(
            168, b"\0"
        )
        chunks += chunk[:0x55] + b"\x5a" + chunk[0x56:]
    return chunks


def legacy_project(order: str) -> bytes:
    """
    Same song as project(), in the older format.
    """

    def struct_(size: int, **fields: tuple[str, int]) -> bytearray:
        data = bytearray(size)
        for key, (fmt, value) in fields.items():
            struct.pack_into(order + fmt, data, int(key[1:], 16), value)
        return data

    def swap(evs: bytes) -> bytes:
        if order == "<":
            return evs
        return b"".join(evs[i : i + 8][::-1] for i in range(0, len(evs), 8))

    def seq(
        name: bytes,
        evs: list[bytes],
        rows: bytes = b"",
        length: int = 0,
        color: int = 0,
    ) -> bytes:
        head = struct_(
            814,
            _00=("H", 814 + len(rows)),
            _220=("H", color << 8),
            _254=("I", length),
            _2f8=("i", -960 if rows else 0),
        )
        head[0x10 : 0x10 + len(name)] = name
        return bytes(head) + rows + swap(words(*evs))

    placement = event(
        64,
        _00=b"\x20",
        _04=le32(34560 + 3840),
        _0c=le32(0x200),
        _14=b"\1",
        _1c=le32(projectdata.END),
        _20=le32(5 * 4),
        _31=b"\6",
        _35=b"\x02",
    )
    note = event(32, _00=b"\x93", _04=le32(38400 + 480), _0b=b"\x50\x3c", _1c=le32(240))
    tempo = event(32, _00=b"\x60", _04=le32(38400), _10=le32(600000))
    meter = event(80, _00=b"\x30", _04=le32(960), _0b=b"\2\3")
    row = struct_(60, _08=("I", 4 * 22))
    row[0] = 1
    obj = struct_(
        0x3BA,
        _00=("H", 0x3BA),
        _02=("H", 0x4040),
        _72=("H", 0x3BA),
        _29e=("H", 1),
    )
    obj[0x74:0x7A] = b" piano"
    obj[0x2A3] = 1
    bus = bytearray(obj)
    bus[0x74:0x7A] = b" Bus 1"
    struct.pack_into(order + "H", bus, 0x29E, 4)
    strip = struct_(
        168,
        _00=("I", 168),
        _04=("H", 0x43),
        _0a=("H", 0x1235),
        _55=("B", 45),
        _74=("I", 45 << 24),
    )
    strip[0x59] = 127
    driver = struct.pack(order + "I4H", 12, 0xC0, 0, 0, 0x1234)
    magic = b"\x23\x47\xc0\xab" if order == "<" else b"\xab\xc0\x47\x13"
    return directory(
        order,
        magic + struct.pack(order + "H", 0x05DB),
        0xE84,
        {
            legacy.METER: {0: seq(b"meter", [meter])},
            legacy.TEMPO: {0: seq(b"tempo", [tempo])},
            legacy.MIXERS: {9: driver + strip + buses(order)},
            legacy.OBJECTS: {22: obj, 23: bus},
            legacy.SEQUENCES: {
                1: seq(b"song", [placement], bytes(row)),
                5: seq(b"riff", [note], length=960, color=24),
            },
        },
    )


def lso_project(order: str) -> bytes:
    """
    Same song as project(), in the oldest format, with a marker.
    """

    def seq(
        name: bytes,
        *evs: tuple[int, int],
        rows: bytes = b"",
        length: int = 0,
        color: int = 0,
    ) -> bytes:
        head = bytearray(0xB2)
        struct.pack_into(order + "H", head, 0, 0xB2 + len(rows))
        struct.pack_into(order + "HH", head, 0x20, color << 8, len(rows))
        struct.pack_into(order + "I", head, 0x50, length << 8)
        struct.pack_into(order + "i", head, 0xA8, -960 << 8 if rows else 0)
        head[0x2D : 0x2D + len(name)] = name
        evs += ((0x7FFFFFF1, 0),)
        return head + rows + b"".join(struct.pack(order + "IH", *e) for e in evs)

    def back(value: int) -> int:
        return -value & 0xFFFFFFFF

    placement = (
        ((34560 + 3840) << 8 | 0x20, 0x210),  # looped, unused flag
        (back(projectdata.END << 8 & 0x7FFFFFFF), 0),
        (0xFFFF0000 | 5 * 4, 4 * 22),
        (0x86060200, 0),
    )
    note = ((38400 + 480) << 8 | 0x93, 60 << 8 | 80), (back(240 << 8), 0)
    bend = ((38400 + 600) << 8 | 0xE3, 0xB8)  # with the flag of ramps
    bpm = 600000
    if order == ">":
        value = 0x80000000 | bpm >> 16, bpm & 0xFFFF
    else:
        value = 0x80000000 | bpm, 0
    tempo = (38400 << 8 | 0x60, 0), (0x80000000, 0), value
    meter = (960 << 8 | 0x10, 0x83 << 8 | 2)  # with a flag
    marker = ((38400 + 960) << 8 | 0x12, 0), (0x80000000, 0), (back(4 * 2), 0)
    row = struct.pack(order + "BxxxHH12x", 1, 0xFFFF, 4 * 22)
    obj = bytearray(0xC4)
    obj[0x65:0x6A] = b"piano"
    struct.pack_into(order + "H", obj, 0x8E, 1)
    obj[0x93] = 9
    bus = bytearray(obj)
    bus[0x65:0x6A] = b"Bus 1"
    struct.pack_into(order + "H", bus, 0x8E, 4)
    strip = bytearray(168)
    struct.pack_into(order + "I4H", strip, 0, 168, 0x43, 0, 0, 0x1235)
    strip[0x55] = 45  # without precise volume
    strip[0x59] = 127
    driver = struct.pack(order + "I4H", 12, 0xC0, 0, 0, 0x1234)
    audio = bytearray(lso.AUDIO_FILE + lso.AUDIO_REGION)
    audio[0x1A:0x1F] = b"a.wav"
    struct.pack_into(order + "I", audio, 0x1E8, 1000)
    struct.pack_into(order + "I", audio, 0x1F8, 1)
    struct.pack_into(order + "I4xI4xI", audio, lso.AUDIO_FILE + 6, 200, 3000, 500)
    magic = b"\x13\x47\xc0\xab" if order == "<" else b"\xab\xc0\x47\x13"
    return directory(
        order,
        magic + struct.pack(order + "H", 0x0546),
        0x760,
        {
            legacy.METER: {0: seq(b"meter", meter)},
            legacy.TEMPO: {0: seq(b"tempo", *tempo)},
            6: {2: bytes(0x12) + b"Fin d\x8ebut\0"},
            legacy.AUDIO_FILES: {0: bytes(audio)},
            legacy.MIXERS: {17: driver + strip + buses(order)},
            legacy.OBJECTS: {22: bytes(obj), 23: bytes(bus)},
            legacy.MARKERS: {1: seq(b"markers", *marker)},
            legacy.SEQUENCES: {
                1: seq(b"song", *placement, rows=row),
                5: seq(b"riff", *note, bend, length=960, color=24),
            },
        },
    )


class LegacyTest(unittest.TestCase):
    def check(self, records: list[projectdata.Record]) -> Song:
        song = logicx.Importer("a.logic", records).convert()
        self.assertEqual(song.warnings, [])
        self.assertEqual(song.tempos, [(0, 60.0)])
        self.assertEqual(song.meters, [(0, 1, 4), (960, 3, 4)])
        track, bus = song.tracks
        self.assertEqual((bus.name, bus.volume, bus.sends), ("Bus 1", 1.0, []))
        self.assertEqual(track.sends, [(bus, 0.25)])
        assert song.master
        self.assertEqual((song.master.volume, song.master.sends), (1.0, []))
        self.assertEqual((track.name, track.volume, track.pan), ("piano", 0.25, 1.0))
        (item,) = track.items
        assert isinstance(item, MidiItem)
        self.assertEqual((item.name, item.tick), ("riff", 3840))
        self.assertEqual((item.loop, item.mute), (960, False))
        self.assertEqual((item.color, track.color), (0x852F16, 0x852F16))
        self.assertEqual(item.notes, [Note(480, 240, 3, 62, 80)])
        return song

    def test_logic(self):
        for order in "<>":
            with self.subTest(order=order):
                self.check(legacy.parse(legacy_project(order)))

    def test_lso(self):
        for order in "<>":
            with self.subTest(order=order):
                song = self.check(lso.Lso(lso_project(order)).translate())
                self.assertEqual(song.markers, [(1920, "Fin d\u00e9but")])

    def test_unused_bus(self):
        records = lso.Lso(lso_project("<")).translate()
        records = [r for r in records if r.tag != "Envi" or b"Bus 1" not in r.payload]
        song = logicx.Importer("a.logic", records).convert()
        self.assertEqual([(t.name, t.sends) for t in song.tracks], [("piano", [])])
        self.assertEqual(song.warnings, ["piano: send to unused bus 1"])

    def test_shared_channel(self):
        importer = logicx.Importer("a.logic", [])
        first, second, other = (
            Track("a", volume=0.5),
            Track("b", volume=0.5),
            Track("c"),
        )
        importer.channels = [(first, 1), (second, 1), (other, 2)]
        song = Song("s", [(0, 60.0)], [(0, 4, 4)], tracks=[first, second, other])
        importer.share_channels(song)
        self.assertIs(second.channel, first)
        self.assertEqual((first.volume, second.volume), (0.5, 1.0))
        self.assertEqual((first.to_master, second.to_master), (True, False))
        lines = rpp.write(song).splitlines()
        self.assertEqual(lines.count("AUXRECV 1 0 1 0 0 0 0 0 0 -1:U 0 -1 ''"), 1)

    def test_anchor(self):
        for order in "<>":
            with self.subTest(order=order):
                records = lso.Lso(lso_project(order)).translate()
                importer = logicx.Importer("a.logic", records)
                (track, _) = importer.convert().tracks
                assert isinstance(track.items[0], MidiItem)
                self.assertEqual(track.items[0].controls, [(600, 0xE3, 0, 0x38)])
                (item,) = importer.audio_item(bytes(80), 3840, projectdata.END)
                assert isinstance(item, AudioItem)
                self.assertEqual((item.tick, item.offset, item.length), (3360, 0.2, 3))

    def test_damaged(self):
        for data in (lso_project("<")[:0x800], lso_project("<")[:-9]):
            with self.assertRaises((ValueError, struct.error)):
                lso.Lso(data).translate()


class LogicxTest(unittest.TestCase):
    def test_audio_types(self):
        # REAPER plays nothing if the type does not match the file
        for name, kind in ("a.flac", "FLAC"), ("a.MP3", "MP3"), ("a.aif", "WAVE"):
            item = AudioItem(0, 0, 1.0, "", name)
            self.assertEqual(rpp.audio_source(item)[0], f"<SOURCE {kind}")

    def test_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            alt = Path(tmp, "a.logicx/Alternatives/000")
            alt.mkdir(parents=True)
            (alt / "ProjectData").write_bytes(project())
            song = logicx.load(Path(tmp, "a.logicx"))
        self.assertEqual(song.warnings, [])
        self.assertEqual(song.tempos, [(0, 60.0), (3840, 120.0)])
        self.assertEqual(song.meters, [(0, 3, 4)])
        (track,) = song.tracks
        self.assertEqual((track.name, track.volume, track.pan), ("piano", 0.25, 1.0))
        (item,) = track.items
        assert isinstance(item, MidiItem)
        self.assertEqual((item.name, item.tick, item.length), ("riff", 3840, 960))
        self.assertEqual(item.loop, 960)
        self.assertEqual((item.color, track.color), (0x852F16, 0x852F16))
        self.assertEqual(item.notes, [Note(480, 240, 3, 62, 80)])

    def test_sections(self):
        song = logicx.Importer(Path("song"), [])
        track = Track("Pas de Sortie")
        track.items = [MidiItem(0, 960, "intro"), MidiItem(960, 960, "theme")]
        self.assertTrue(song.is_sections(track))
        track.items.append(MidiItem(1920, 960, "intro"))  # chords
        self.assertFalse(song.is_sections(track))
        track.items[2] = MidiItem(1920, 960, "end", notes=[Note(0, 1, 0, 60, 64)])
        self.assertFalse(song.is_sections(track))

    def test_apple_loop(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "loop.aiff")
            for loop, expected in (1, (70560, 4)), (0, None):
                basc = struct.pack(">2I5H", 1, 4, 0, 3, 4, 4, loop)
                data = b"FORM" + bytes(4) + b"AIFF"
                data += b"odd " + struct.pack(">I", 3) + bytes(4)
                data += b"basc" + struct.pack(">I", len(basc)) + basc
                data += b"COMM" + struct.pack(">IHI", 18, 2, 70560) + bytes(12)
                path.write_bytes(data)
                self.assertEqual(logicx.read_apple_loop(str(path)), expected)
            path.write_bytes(b"RIFF")
            self.assertIsNone(logicx.read_apple_loop(str(path)))
        self.assertIsNone(logicx.read_apple_loop("missing.aiff"))

    def test_truncated(self):
        with self.assertRaises(ValueError):
            projectdata.parse(project()[:-4])


class SeptimaTest(unittest.TestCase):
    def convert(self, name: str, data: bytes) -> tuple[dict[str, str], list[str]]:
        track = Track("t", plugins=[Plugin(0, name, "", "EMAG", data)])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        xml = track.effects[0].state[16:-9].decode() if track.effects else "<x/>"
        return ElementTree.fromstring(xml).attrib, song.warnings

    def test_platinum_verb(self):
        values = [50, 9, 25, 7, 2, 60, 9, 166, 6, 80, 122, 420, 9700, -10, 100, 100]
        data = b"EMAGPPST" + bytes(8) + struct.pack(">16f", *values)
        params, warnings = self.convert("PtVerb", data)
        self.assertEqual(warnings, [])
        expected = {"reverbTime": "6", "size": "25", "preDelay": "9", "mix": "50"}
        expected |= {"lowTime": "1.22", "lowCrossover": "420", "rolloff": "9700"}
        self.assertLessEqual(expected.items(), params.items())

    def space_designer(self, name: bytes, dry: float):
        values = [0, 0, 0, 0, 0, dry, -16, 0, 100, 0, 0, 1, 0, 0, 100]
        data = b"GAMETSPP" + bytes(10) + bytes([len(name)]) + name.ljust(53, b"\0")
        return self.convert("SpaceDsn", data + struct.pack("<15f", *values))

    def test_space_designer(self):
        params, warnings = self.space_designer(b"2.9s_In Concert.SDIR", -100)
        self.assertEqual(warnings, [])
        expected = {"reverbTime": "2.9", "size": "23", "mix": "100", "output": "-6"}
        self.assertLessEqual(expected.items(), params.items())
        params, _ = self.space_designer(b"1.8s_Drum Plate.SDIR", 0)
        expected = {"reverbTime": "1", "size": "10", "output": "0"}
        self.assertLessEqual(expected.items(), params.items())
        self.assertAlmostEqual((float(params["mix"]) / 50) ** 1.5, 10 ** (-6 / 20), 3)

    def test_impulse_file(self):
        name = b"0.9s_Back in Time.SDIR"
        data = b"GAMETSPP" + bytes(10) + bytes([len(name)]) + name.ljust(53, b"\0")
        data += struct.pack("<15f", *[-100] * 6, -6, *[0] * 8)
        plugin = Plugin(0, "SpaceDsn", "", "EMAG", data)
        files = {"0.9s_back in time.sdir.wav": ["/a/b.wav"]}
        effect = septima.convolution(plugin, [], files)
        self.assertEqual(effect.impulse, "/a/b.wav")
        state = b"".join(map(base64.b64decode, rpp.write_plugin(effect)[2:-2]))
        # length of the state and of the module
        self.assertIn(
            struct.pack("<I", 40 + 12 + 13),
            base64.b64decode(rpp.write_plugin(effect)[1]),
        )
        self.assertTrue(state.endswith(b"FILELDR\0\x0d\0\0\0<\0\0\0/a/b.wav\0"))

    def test_two_amplifiers(self):
        plugins = [Plugin(i, "GtrAmpPro", "", "EMAG") for i in range(3)]
        plugins[0].bypass = True
        plugins.insert(1, Plugin(3, "Overdrive", "", "EMAG"))
        effects_ = [Effect(amps.NAME, "f", source=p) for p in plugins]
        track = Track("t", plugins=plugins, effects=effects_)
        effects.drop_amplifiers(track, [])
        self.assertEqual([e.source.slot for e in track.effects], [0, 1])

    def test_unknown_response(self):
        params, warnings = self.space_designer(b"Snare.wav", 0)
        self.assertEqual(params, {})
        self.assertEqual(
            warnings,
            ["t: SpaceDsn not converted, impulse response 'Snare.wav' not found"],
        )


class CockosTest(unittest.TestCase):
    def test_equalizer(self):
        values = [0.0, 1000, 0, 0.71] * 8 + [6.0, 0, 0, 0, 0]
        values[0:4] = [1, 80, 4, 0.7071]
        values[8:12] = [1, 500, -6, 1.4142]
        values[24:28] = [1, 5000, 0, 1]  # no effect
        data = b"GAMETSPP" + bytes(8) + struct.pack("<37f", *values)
        warnings: list[str] = []
        plugin = Plugin(0, "Channel EQ", "", "EMAG", data)
        effect = cockos.equalizer(plugin, warnings)
        self.assertEqual(warnings, [])
        self.assertEqual(struct.unpack_from("<2I", effect.state), (33, 3))
        bands = list(struct.iter_unpack("<2I3dB", effect.state[8 : 8 + 3 * 33]))
        kinds = [(kind, freq) for kind, _, freq, *_ in bands]
        self.assertEqual(kinds, [(4, 80), (4, 80), (8, 500)])
        self.assertAlmostEqual(bands[2][3], 0.501, 3)
        self.assertAlmostEqual(bands[2][4], 1, 3)
        # Butterworth filter of the fourth order
        self.assertAlmostEqual(cockos.bandwidth(0.5412), bands[0][4], 3)
        self.assertAlmostEqual(cockos.bandwidth(1.3066), bands[1][4], 3)


class AutomationTest(unittest.TestCase):
    def event(self, status: int, tick: int, number: int, value: int) -> bytes:
        data = struct.pack(
            "<BxxxIxxxBB3x", status, tick + projectdata.EVENT_ORIGIN, value, number
        )
        return data

    def test_import(self):
        # a ramp on the volume and a filter which is only active for one beat
        events = [
            self.event(0xB0, 0, 7, 45),
            self.event(0xB0, 480, 7, 0x80 | 90),
            self.event(0x50, 0, 57, 1),
            self.event(0x50, 960, 57, 0),
            self.event(0x52, 0, 29, 0x80 | 127),
        ]
        root = struct.pack("<B15xI12xI", 0x20, 3, 4 * 9)
        importer = logicx.Importer("", [])
        importer.sequences = {
            (0x17, 1): mock.Mock(events=[root]),
            (0x17, 9): mock.Mock(events=events),
        }
        importer.sequences[0x17, 1].name = "Automation"
        importer.sequences[0x17, 9].name = "*Automation"
        values = [0.0] * 37
        values[28:32] = [1, 360, 4, 0.71]
        data = b"GAMETSPP" + bytes(8) + struct.pack("<37f", *values)
        plugin = Plugin(1, "ChanEQ", "", "EMAG", data, bypass=True)
        track = Track("t", plugins=[plugin])
        importer.automation({3: [track]})
        self.assertEqual(track.volume_points, [(0, 0.25), (480, 1)])
        self.assertEqual(plugin.bypass_points, [(0, True), (960, False)])
        self.assertEqual(plugin.automation, {29: [(0, 127)]})

        song = Song("s", [(0, 60.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        lines = rpp.write_effect(song, track.effects[0])
        self.assertEqual(lines[0], "BYPASS 1 0 0")
        start = lines.index("<PARMENV 0 0 1 0.5")
        self.assertRegex(lines[start + 3], r"^PT 0\.0+ 0\.9[67]")  # 20 kHz of 24
        self.assertIn("<PARMENV 3 0 1 0.5", lines)  # steep cuts have two bands
        self.assertEqual(lines[-2], "PT 1.000000000000 0 1")

    def test_wah(self):
        magic = b"bcR\xc7" + bytes(16)

        def field(name: bytes, value: float) -> bytes:
            limits = struct.pack("<2f", 0, 1)
            return name + magic + limits + magic + struct.pack("<f", value)

        state = base64.b64encode(field(b"LBP", 0.5) + field(b"Pd", 0.2))
        data = b"<key>vstdata</key>\n<data>" + state + b"</data>"
        plugin = Plugin(0, "GuitarRig2", "", "-NI-", data)
        plugin.automation = {6: [(0, 0), (960, 127)]}
        (effect,) = guitarrig.wah(plugin, [])
        self.assertAlmostEqual(effect.envelopes[0][0][1], cockos.frequency(650))
        self.assertAlmostEqual(effect.envelopes[0][1][1], cockos.frequency(4000))


class AmpsTest(unittest.TestCase):
    def convert(self, name: str, preset: str, model: int, folder: str) -> tuple:
        values = [0] * 40
        values[6], values[15] = 8, model
        data = b"EMAGPPST" + bytes(8) + struct.pack(">40f", *values)
        track = Track(name, plugins=[Plugin(0, "GtrAmpPro", preset, "EMAG", data)])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        with mock.patch.object(amps, "PRESETS", Path(folder)):
            effects.convert_song(song)
        return track.effects, song.warnings

    def test_convert(self):
        chain = amps.Tree("ChainSnapshot", {"data": b"\x08" + bytes(300)}, [])
        params = {"inputLevel": 0.5, "toneBass": 6}
        params = [
            amps.Tree("Param", {"id": f"\5{k}\0".encode(), "value": amps.double(v)}, [])
            for k, v in params.items()
        ]
        preset = amps.Tree("T3KPreset", {}, [chain, amps.Tree("Params", {}, params)])
        with tempfile.TemporaryDirectory() as folder:
            data = b"T3KH" + struct.pack("<I", 3) + b"abc" + amps.write(preset)
            Path(folder, "lead.t3kpreset").write_bytes(data)
            (amp,), _ = self.convert("Guitar", "Kirk On Fire.pst", 11, folder)
            params.append(
                amps.Tree(
                    "Param", {"id": b"\5pitchEnabled\0", "value": amps.double(1)}, []
                )
            )
            Path(folder, "Factory").mkdir()
            data = b"T3KH" + struct.pack("<I", 0) + amps.write(preset)
            Path(folder, "Factory/Mesa Pitch Shift.t3kpreset").write_bytes(data)
            Path(folder, "lead.t3kpreset").unlink()
            (rhythm,), _ = self.convert("Guitar", "", 11, folder)
            missing, warnings = self.convert("Lead Guitar", "", 11, folder)
        state = amps.Reader(rhythm.state, 12).tree()
        pitch = state.child("PARAMETERS").children[-1]
        self.assertEqual(pitch.values["value"], amps.double(0))
        self.assertEqual(amp.state[8:12], b"T3KB")
        state = amps.Reader(amp.state, 12).tree()
        self.assertEqual(state.child("ChainSnapshot"), chain)
        values = [
            struct.unpack("<d", p.values["value"][1:])[0]
            for p in state.child("PARAMETERS").children
        ]
        self.assertEqual(values, [0.625, 6])
        self.assertEqual(missing, [])
        self.assertIn("Bogner Fullstack", warnings[0])

    def test_tone(self):
        for expected, track, preset, model in (
            ("bass", "BASS", "", 7),
            ("lead", "Audio 1", "Solo vai.pst", 2),
            ("lead", "Lead Guitar 2", "Hotrodded DSL 100 W.pst", 11),
            ("clean", "guitare", "Angus On SG.pst", 11),
            ("rhythm", "guitare", "US Stack (Fat).pst", 11),
            ("clean", "Guitare", "Jazzy Twin.pst", 7),
        ):
            plugin = Plugin(0, "GtrAmpPro", preset, "EMAG")
            self.assertEqual(amps.tone(plugin, track, model), expected)


class InstrumentsTest(unittest.TestCase):
    def convert(self, name: str, magic: bytes, *values: float) -> tuple[Any, list[str]]:
        data = magic + bytes(8) + struct.pack(f">{len(values)}f", *values)
        track = Track("t", plugins=[Plugin(0, name, "a.pst", "EMAG", data)])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        (effect,) = track.effects
        self.assertTrue(effect.name.startswith("VST3i: "))
        xml = effect.state[8:-8]
        return (
            ElementTree.fromstring(xml[xml.index(b"<") :].rstrip(b"\0")),
            song.warnings,
        )

    def test_evp88(self):
        # Suitcase MkI Tremolo, with a mono tremolo and some drive
        values = [0, 100, 150, 0.86, 0.94, 1.24, 1.46, 31, 20, 0, 1, -0.5, 4, 5, 2500]
        values += [0, 0, 0, 3, 90, 0, 0, 1, 9.5, 2, 7, 0.69, 0]
        params, warnings = self.convert("EVP88", b"EMAGSAMP", *values)
        params = {p.attrib["id"]: float(p.attrib["value"]) for p in params}
        expected = {"instrument": 0, "voicing_damper_release": 50, "fx_bass": 4}
        expected |= {"fx_drive": 10, "fx_treble": -4.5, "delay_on": 0, "comp_on": 0}
        expected |= {"pan_on": 1, "pan_rate": 3, "chorus_on": 0, "phaser_on": 0}
        self.assertLessEqual(expected.items(), params.items())
        self.assertAlmostEqual(params["volume"], 6.02, 2)
        self.assertAlmostEqual(params["pan_depth"], 50)  # 20 dB
        self.assertEqual(len(warnings), 2)

    def test_evd6(self):
        values = [0.0] * 48
        values[39], values[40], values[45] = 23.5, 5000, 2
        params, _ = self.convert("EVD6", b"EMAGPPST", *values)
        params = {p.attrib["id"]: float(p.attrib["value"]) for p in params}
        expected = {"instrument": 8, "fx_drive": 25, "fx_treble": -2}
        expected |= {"comp_on": 1, "comp_amount": 50}
        self.assertLessEqual(expected.items(), params.items())

    def test_es1(self):
        # Sub Boom, with a pitch envelope, and vibrato from the modulation wheel
        values = [0, 0, 0, 0, -125, 50, 100, 25, 2000, 1, 12.5, 125, 0, 0, 10, 20, 1]
        values += [0, 1, 2, 50, 1, 0, 100, 0, 0, 0, 0, 50, 6, 7, -6, 0, 0, 4]
        patch, warnings = self.convert("ES1", b"EMAGPPST", *values)
        params = patch.find("parameters")
        found = {p.tag: float(p.attrib["value"]) for p in params}
        expected = {"a_octave": -1, "a_osc1_param0": 1, "a_osc2_octave": -1}
        expected |= {"a_polymode": 4, "a_pbrange_up": 7, "a_filter1_type": 10}
        expected |= {"a_env1_decay": -3, "a_env1_release": 1, "a_env1_sustain": 0.125}
        expected |= {"a_lfo0_rate": 2, "a_lfo0_magnitude": 0, "a_lfo1_magnitude": 0.5}
        expected |= {"a_lfo1_decay": -3, "a_lfo1_sustain": 0, "a_filter1_envmod": 12}
        self.assertLessEqual(expected.items(), found.items())
        routes = {
            (p.tag, int(r.attrib["source"])): float(r.attrib["depth"])
            for p in params
            for r in p
        }
        self.assertEqual(
            routes,
            {
                ("a_pitch", 17): 3,
                ("a_pitch", 18): 48,
                ("a_lfo0_magnitude", 6): 1,
                ("a_lfo1_magnitude", 1): 0.5,
                ("a_filter1_envmod", 1): 12,
            },
        )
        self.assertEqual(len(warnings), 1)

    def test_efm1(self):
        # 2:3 ratio, envelope on the FM depth, vibrato and sub oscillator
        values = [0.0] * 59
        values[1], values[3], values[5], values[6] = 8, -12, -9, 0.5
        values[10], values[12], values[18], values[24] = 2, 0.1, 3, 1
        values[31], values[34], values[43], values[48], values[53] = (
            125,
            0.9,
            1,
            4,
            -0.5,
        )
        patch, warnings = self.convert("EFM1", b"EMAGPPST", *values)
        params = {p.tag: p for p in patch.find("parameters")}
        expected = {"a_octave": -1, "a_pitch": 0, "a_osc1_octave": 1, "a_osc1_pitch": 0}
        expected |= {"a_osc2_octave": 2, "a_fm_switch": 1, "a_mute_o3": 0}
        expected |= {"a_vca_level": -9, "a_polymode": 0, "a_lfo0_rate": 2}
        found = {name: float(p.attrib["value"]) for name, p in params.items()}
        self.assertLessEqual(expected.items(), found.items())
        self.assertAlmostEqual(found["a_osc2_pitch"], -4.98, 2)
        depths = {
            int(r.attrib["source"]): float(r.attrib["depth"])
            for r in params["a_fm_depth"]
        }
        self.assertAlmostEqual(found["a_fm_depth"], -13.33, 2)
        self.assertAlmostEqual(depths[18], 6.67, 2)
        self.assertEqual(params["a_pitch"][0].attrib["depth"], "-1.000000")
        self.assertEqual(len(warnings), 1)

    def test_es2(self):
        # PWM oscillators 2 and 3, sine level, and a filter opened by the velocity
        values = [0.0] * 137
        values[2:5] = 12, 0, 2
        values[7], values[10] = -12, 2
        values[12:17] = 0, 4, 0, 28, 0
        values[17:22] = 12, -4, 0, 5, 0
        values[22], values[23], values[25] = 0.5, 0.2887, 1
        values[30:33], values[35] = (2, 1, 0.5), 0.125
        values[37:42] = 3, 16, 2, 0.1, 0.6  # envelope 2 to cutoff 2
        values[42:47] = 0, 1, 3, 0, 0.28  # vibrato with the wheel
        values[47:52] = 6, 16, 0, 0.5, 0.5  # key tracking
        values[52:57] = 5, 16, 0, 0.1, 0.1  # constant
        values[89], values[91], values[99], values[108] = 4, 1, 1000, 1
        values[121] = values[122] = values[128] = 1
        patch, warnings = self.convert("ES2", b"EMAGPPST", *values)
        params = patch.find("parameters")
        found = {p.tag: float(p.attrib["value"]) for p in params}
        expected = {"polylimit": 6, "a_polymode": 0, "a_osc2_param6": 2}
        # the unused first oscillator plays the sine
        expected |= {"a_osc1_type": 1, "a_osc1_octave": -1, "a_level_o1": 0.5}
        expected |= {"a_osc2_param1": 1, "a_osc2_param3": 0.4, "a_osc2_pitch": 0.04}
        expected |= {"a_osc3_param0": 1, "a_osc3_octave": 1, "a_osc3_pitch": -0.04}
        expected |= {"a_filter1_type": 0, "a_filter2_type": 10, "a_env2_decay": 0}
        expected |= {"a_lfo0_shape": 6, "a_lfo1_shape": 1, "a_lfo1_rate": 2}
        for name, value in expected.items():
            self.assertAlmostEqual(found[name], value, 6, name)
        self.assertAlmostEqual(found["a_level_o2"], 0.5 ** (1 / 3), 3)
        self.assertAlmostEqual(found["a_filter2_cutoff"], 18.28, 2)
        routes = {
            (p.tag, int(r.attrib["source"])): float(r.attrib["depth"])
            for p in params
            for r in p
        }
        expected = {
            ("a_filter2_cutoff", 16): 12,
            ("a_filter2_cutoff", 17): 60,
            ("a_filter2_cutoff", 2): 12,
            ("a_lfo0_magnitude", 1): 1,
            ("a_lfo1_magnitude", 6): 1,
            ("a_pitch", 18): 1,
        }
        self.assertEqual(routes.keys(), expected.keys())
        for route, depth in expected.items():
            self.assertAlmostEqual(routes[route], depth, 5, route)
        self.assertEqual(len(warnings), 1)

    def test_evb3(self):
        # 888000000 with vibrato C3 on the upper manual and the third harmonic
        values = [0.0] * 359
        values[242:245], values[260] = (8, 8, 2), 8
        values[262:267] = 1, 0, 6, 1, 1
        values[283], values[284], values[314] = 1, 1, -6.02
        data = b"EMAGPPST" + bytes(8) + struct.pack(">359f", *values)
        item = MidiItem(0, TICKS, "i", [Note(0, TICKS, 4, 100, 80)])
        track = Track("t", plugins=[Plugin(0, "EVB3", "", "EMAG", data)], items=[item])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        self.assertEqual((item.notes[0].channel, item.notes[0].pitch), (0, 88))
        lines = rpp.write_plugin(track.effects[0])
        self.assertIn("<S http://gareus.org/oss/lv2/b_synth#state 3", lines)
        self.assertIn(" |M upper.drawbar16=0", lines)
        expected = {"upper.drawbar8=95", "upper.drawbar4=127", "pedal.drawbar16=0"}
        expected |= {"vibrato.knob=115", "vibrato.upper=127", "vibrato.lower=0"}
        expected |= {"percussion.enable=127", "percussion.harmonic=0"}
        expected |= {"swellpedal1=64", "rotary.speed-preset=127"}
        self.assertLessEqual({f"n|M {x}" for x in expected}, set(lines))
        self.assertEqual(lines[-4:], ["n|", ">", ">", ">"])
        self.assertEqual(len(song.warnings), 2)

    def test_fm7(self):
        def program(name: bytes, ratio: float) -> bytes:
            header = bytearray(434)
            header[9], header[74], header[75], header[76] = 0xF4, 1, 1, 1
            header[92:95], header[128:131] = bytes([1] * 3), bytes([1, 5, 1])
            header[209] = 50  # velocity of A
            struct.pack_into("<3f", header, 137, ratio, 1, 0)
            struct.pack_into("<f", header, 181, 7)
            curves = b""
            for i in range(51):
                values = [500, 100, 50] if i < 9 else [1, 0.5, 0] if i < 18 else [0.5]
                values = [0, 60, 127] if 27 <= i < 35 else values
                values = [0, 0, 0] if i >= 35 else values
                values = values * 3 if len(values) == 1 else values
                curves += struct.pack("<B3f", 2, *values)
            matrix = bytearray(134)
            # A modulates B, and C modulates itself and A, B goes to the left
            matrix[1], matrix[22], matrix[24], matrix[11 + 8] = 100, 50, 100, 50
            matrix[11 + 9] = 0x9D
            texts = b"".join(struct.pack("<I", len(x)) + x for x in (name, b"", b"me"))
            return (
                struct.pack("<2I", 0x66, 0x20BD)
                + texts
                + bytes(4)
                + header
                + (curves + matrix)
            )

        # the last program is the current one
        data = bytes(100) + program(b"Bank", 1) + program(b"Lead", 2)
        track = Track("t", plugins=[Plugin(0, "FM7", "", "", data)])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        (effect,) = track.effects
        root = ElementTree.fromstring(effect.state[8:-8])
        self.assertEqual(root.get("name"), "Lead")
        values = {int(p.get("id")): float(p.get("v")) for p in root.iter("p")}
        place = next(i for i in range(6) if values.get(1500 + 250 * i) == 1)
        # each operator is after the ones that modulate it
        slow = next(i for i in range(6) if values.get(1512 + 250 * i) == 7)
        b = next(i for i in range(6) if values.get(20001 + 100 * i) == 1)
        self.assertLess(slow, place)
        self.assertLess(place, b)
        self.assertEqual(values[1506 + 250 * slow], 0)
        self.assertEqual(values[1682 + 250 * b], 5)
        cell = 30000 + 200 * (b * (b - 1) // 2 + place)
        self.assertEqual(values[cell], 0.5)
        self.assertEqual((values[cell + 70], values[cell + 71]), (5000, 0.5))
        self.assertEqual(values[cell + 6], 0.5)
        self.assertEqual(values[10000 + 100 * slow], 0.4)
        self.assertEqual(values[10028 + 100 * slow], 1)
        self.assertEqual(
            (values[20000 + 100 * b], values[20015 + 100 * b]), (0.25, -0.99)
        )
        self.assertEqual(values[50402], -12)
        # approximate, and the pitch envelope is ignored
        self.assertEqual(len(song.warnings), 2)

    def test_fm7_order(self):
        matrix = [[0] * 11 for _ in range(8)]
        matrix[5][0], matrix[0][5], matrix[2][2] = 80, 20, 50
        order, lost = fm7.best_order(matrix)
        self.assertLess(order.index(5), order.index(0))
        self.assertEqual(lost, ["A to F"])

    def test_fm7_envelope(self):
        # two decays, then a release that does not end
        times, slopes = (10, 100, 1000, 200), (0.5,) * 4
        e = fm7.simplify(times, (1, 0.5, 0.2, 0.1), slopes, 2)
        self.assertEqual((e.first.ms, e.middle, e.decay.ms), (100, 0.5, 1000))
        self.assertAlmostEqual(e.sustain, 0.4)
        self.assertEqual(e.release.ms, fm7.LONGEST)
        e = fm7.simplify(times, (0.9, 1, 0.9, 0), slopes, 2)
        self.assertEqual((e.attack.ms, e.hold, e.first), (110, 1000, None))
        self.assertEqual((e.decay.ms, e.sustain, e.release.ms), (0, 0.9, 200))


class CompressorsTest(unittest.TestCase):
    def convert(self, name: str, data: bytes) -> tuple[list[dict[str, float]], list]:
        track = Track("t", plugins=[Plugin(0, name, "", "", data)])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        states = [e.state for e in track.effects if "VST3" in e.name]
        xml = [ElementTree.fromstring(state[16:-9]) for state in states]
        params = [{p.attrib["id"]: float(p.attrib["value"]) for p in x} for x in xml]
        return params, song.warnings

    def logic(self, *values: float) -> bytes:
        return b"EMAGPPST" + bytes(8) + struct.pack(f">{len(values)}f", *values)

    def test_logic(self):
        # threshold, ratio, attack, release, gain, knee, auto release, auto gain
        data = self.logic(-20, 2, 10, 50, -1, 0.5, 1, 1, 0)
        (params,), warnings = self.convert("Comp", data)
        self.assertEqual(warnings, [])
        expected = {"digital_threshold": -20, "digital_ratio": 2, "digital_attack": 10}
        expected |= {"digital_release": 50, "digital_output": 9, "digital_knee": 6}
        expected |= {"digital_adaptive": 1, "digital_mix": 100, "mode": 6}
        self.assertLessEqual(expected.items(), params.items())

    def test_silver(self):
        (params,), _ = self.convert("SilvComp", self.logic(-20, 2, 10, 50))
        self.assertEqual(params["digital_output"], 8)

    def test_blockfish(self):
        def convert(*knobs: float) -> list[Effect]:
            data = bytes(12) + b"".join(
                struct.pack(">If", i, v) for i, v in enumerate(knobs)
            )
            plugin = Plugin(0, "blockfish", "", "DFP!", plistlib.dumps({"data": data}))
            return compressors.convert(plugin, [])

        (clipper,) = convert(0, 50, 0, 75)
        self.assertEqual(clipper.sliders, [6, 0])
        optical, clipper = convert(50, 50, 1, 25)
        self.assertEqual(optical.name, compressors.multi_comp({}).name)
        self.assertEqual(clipper.sliders, [0, 0])

    def test_logic_limiter(self):
        values = [-20, 2, 10, 50, 0, 0.5, 0, 2, 0, 0, 0, -3, 1] + [0] * 11 + [80]
        track = Track("t")
        track.plugins = [Plugin(0, "Compressor", "", "EMAG", self.logic(*values))]
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        compressor, limiter = track.effects
        self.assertIn(b'"digital_output" value="4"', compressor.state)
        self.assertIn(b'"digital_mix" value="80"', compressor.state)
        self.assertEqual(struct.unpack_from("<2d", limiter.state, 8), (-3, -3))

    def waves(self, *values: float) -> bytes:
        text = " ".join(map(str, values))
        data = (
            b"\0" * 12
            + b"XXXXsetA"
            + f"""<PresetData Setup="SETUP_A">
            <Parameters Type="RealWorld">{text}</Parameters>""".encode()
        )
        return b"header" + plistlib.dumps({"WavesData": data})

    def test_waves(self):
        data = self.waves(160, -12, 3, 0, 0, 0, 0, 0, 16, 4)
        (params,), warnings = self.convert("RCompresso", data)
        self.assertEqual(warnings, [])
        expected = {"digital_threshold": -12, "digital_ratio": 4, "digital_attack": 16}
        expected |= {"digital_release": 160, "digital_output": 3}
        self.assertLessEqual(expected.items(), params.items())
        (params,), warnings = self.convert(
            "RVox (m)", self.waves(-8, -60, 130, 0, 0, 0, 0, -2)
        )
        self.assertEqual(warnings, ["t: gate of RVox (m) is approximate"])
        expected = {"mode": 2, "vca_threshold": -8, "vca_release": 130, "vca_output": 2}
        self.assertLessEqual(expected.items(), params.items())

    def test_c1(self):
        values = [10, 0, 2, 25, 0.1, -20, -23, 0] + [0] * 30
        values[14:20] = 5, 50, 0, -30, 3, 1
        track = Track("t", plugins=[Plugin(0, "C1 comp", "", "", self.waves(*values))])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        gate, compressor = track.effects
        expected = cockos.gate(-20, -3, -20, 2, 10, 25)
        self.assertEqual(gate.state, expected.state)
        self.assertIn(b'"digital_ratio" value="3', compressor.state)
        values[4], values[7], values[37] = 4, 1, 2  # raise quiet sounds in one band
        values[25] = -9
        values[34:37] = 2, 3000, 0.5
        track.plugins = [Plugin(0, "C1 comp", "", "", self.waves(*values))]
        track.effects = []
        effects.convert_song(song)
        band, compressor = track.effects
        self.assertIn(b'"digital_output" value="-8', compressor.state)
        expected = [2, 3000, 0.5, 0, 1, 2, 50, 0, -20, 12.04, 2, 25, 0]
        for value, wanted in zip(band.sliders, expected, strict=True):
            self.assertAlmostEqual(value, wanted, 2)
        lines = rpp.write_plugin(band)
        self.assertEqual(lines[0], '<JS reaper-config/band-dynamics.jsfx ""')
        self.assertEqual(len(lines[1].split()), 64)
        values[23] = 2  # compress the same band
        track.plugins = [Plugin(0, "C1 comp", "", "", self.waves(*values))]
        track.effects = []
        effects.convert_song(song)
        (band,) = track.effects
        self.assertEqual(band.sliders[3:8], [-30, 3, 5, 50, 1])
        self.assertEqual(band.sliders[12], -9)
        self.assertEqual(song.warnings, [])

    def test_gate(self):
        values = [-20, -3, -40, 5, 100, 50, 10000, 200, 25, 0]
        track = Track("t", plugins=[Plugin(0, "Gate", "", "EMAG", self.logic(*values))])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        self.assertEqual(song.warnings, [])
        self.assertFalse(track.effects[0].chunk)
        state = struct.unpack_from("<13f", track.effects[0].state, 8)
        expected = [0.1, 0.01, 0.01, 0.1, 0.1, 0.5, 0.01, 0, 0, 0.01, 0.99, 0, 0.708]
        for value, wanted in zip(state, expected, strict=True):
            self.assertAlmostEqual(value, wanted, 3)

    def test_mjuc(self):
        xml = b'<KlanghelmMJUCjr Compress="0.25" Makeup="0.5" Timing="0" Bypass="1"/>'
        data = plistlib.dumps({"jucePluginState": b"VC2!" + bytes(4) + xml + b"\0"})
        (params,), _ = self.convert("MJUCjr", data)
        expected = {"inGain": 5.5, "thrA": -14.5, "outGain": 6.5, "bypass": 1}
        expected |= {"relModeA": 2, "scFreq": 200}
        self.assertLessEqual(expected.items(), params.items())

    def test_uad(self):
        bank = bytes(20 + 112 + 32) + struct.pack("<6f", 1, 0.5, 0.5, 0.2, 0.2, 0.4)
        data = plistlib.dumps({"data": bank, "program_num": 1})
        (params,), warnings = self.convert("UAD Fairch", data)
        self.assertEqual(warnings, ["t: levels of UAD Fairch are approximate"])
        expected = {"inGain": 5, "thrA": -6, "thrB": -6, "relModeA": 4}
        self.assertLessEqual(expected.items(), params.items())
        data = plistlib.dumps(
            {"data": bytes(28) + struct.pack(">5f", 0.4, 0.5, 0, 1, 1)}
        )
        (params,), _ = self.convert("UAD LA2A", data)
        self.assertEqual(params["mode"], 0)
        self.assertAlmostEqual(params["opto_peak_reduction"], 40, 3)
        self.assertAlmostEqual(params["opto_gain"], 55, 3)


class EffectsTest(unittest.TestCase):
    def convert(self, name: str, data: bytes) -> tuple[list[Effect], list[str]]:
        track = Track("t", plugins=[Plugin(0, name, "", "", data)])
        song = Song("s", [(0, 90.0)], [(0, 4, 4)], tracks=[track])
        effects.convert_song(song)
        return track.effects, song.warnings

    def logic(self, *values: float) -> bytes:
        return b"EMAGPPST" + bytes(8) + struct.pack(f">{len(values)}f", *values)

    def params(self, effect: Effect) -> dict[str, float]:
        xml = ElementTree.fromstring(effect.state[16:-9])
        return {p.attrib["id"]: float(p.attrib["value"]) for p in xml.iter("PARAM")}

    def check(self, params: dict[str, float], **expected: float):
        for name, value in expected.items():
            self.assertAlmostEqual(params[name], value, 3, name)

    def test_stereo_delay(self):
        values = [30, 30, 120, 130, 40, 40, 10, 10, 5000, 490, 1, 8, 74.33, 4, 40]
        (delay,), warnings = self.convert("St-Delay", self.logic(*values, *[1] * 7))
        self.assertEqual(warnings, ["t: feedback of St-Delay is approximate"])
        params = self.params(delay)
        self.check(params, sync_l=3, rate_sync_l=3, sync_r=0, rate_r=0.533)
        self.check(params, feedback=0.5, mix=0.214, out_gain=-3.098)
        self.check(params, inputeq_band1_freq=490, inputeq_band4_freq=5000)
        # newer version: deviation in percents, filters at the end
        values[4:15] = [40, 40, 0, 0, 0, 0, 1, 2, -25, 4, 50]
        values += [1] * 7 + [20000, 20, 20000, 20, 0]
        (delay,), warnings = self.convert("St-Delay", self.logic(*values))
        self.assertEqual(warnings, [])
        params = self.params(delay)
        self.check(params, sync_l=0, rate_l=1, sync_r=3, rate_sync_r=4)
        self.assertNotIn("inputeq_band1_mode", params)

    def test_tape_delay(self):
        values = [100, 340, 2.9, 34, 10000, 20, 1, 4, 50, 40, 1.5, 36] + [0] * 10
        (delay,), warnings = self.convert("Tape Delay", self.logic(*values))
        self.assertEqual(warnings, [])
        params = self.params(delay)
        self.check(params, sync_l=1, rate_sync_r=4, feedback=0.34, mix=1, out_gain=0)
        self.check(params, decayeq_band4_freq=10000, mod_rate=1.5, mod_depth=0.36)

    def test_modulation(self):
        (chorus,), _ = self.convert("Chorus", self.logic(50, 20, 1))
        for value, wanted in zip(
            chorus.sliders, [20, -120, -6.02, -120, -6.02, 500, 2], strict=True
        ):
            self.assertAlmostEqual(value, wanted, 2)
        (tremolo,), _ = self.convert("Tremolo", self.logic(50, 3, 0, 0, 90))
        self.assertAlmostEqual(tremolo.sliders[1], -6.02, 2)
        self.assertEqual(tremolo.sliders[2], 0.5)

    def test_scanner(self):
        (vibrato,), _ = self.convert("ScanVib", self.logic(3, 0, 5, 0, 0))
        self.assertEqual(vibrato.sliders[4:6], [-120, 100])
        (chorus,), _ = self.convert("ScanVib", self.logic(6, 0, 5, 0, 0))
        self.assertAlmostEqual(chorus.sliders[4], -6.02, 2)

    def test_rotor(self):
        (rotor,), _ = self.convert("Rotor", self.logic(0, 1, 0, 0, 5, 1, 0.6, 120))
        self.assertEqual(rotor.ports["hornrpmfast"], 300)
        lines = rpp.write_plugin(rotor)
        self.assertEqual(lines.count(">"), sum(x[0] == "<" for x in lines))
        self.assertTrue(any(x.startswith("P rt_speed 8 ") for x in lines))

    def test_delay_designer(self):
        # evenly spaced quarter notes at 90 bpm
        values = [0, 50, 0, 0, -6] + [0] * 15
        for i in range(1, 4):
            tap = [666.7 * i, 0, 6 - 6 * i] + [0] * 11 + [8000 / i] + [0] * 7
            values += tap
        (delay,), _ = self.convert("DlyDesign", self.logic(*values))
        params = self.params(delay)
        self.check(params, sync_l=1, rate_sync_l=4, feedback=0.501, out_gain=-6)
        self.check(params, decayeq_band4_freq=4000)
        values[20 + 22] = 900
        delays, warnings = self.convert("DlyDesign", self.logic(*values))
        self.assertEqual(delays, [])
        self.assertIn("not evenly spaced", warnings[0])

    def test_modulation_delay(self):
        values = [44, 19, 1, 0, 0.33, 58, -93, 40]
        (delay,), _ = self.convert("ModDel", self.logic(*values))
        params = self.params(delay)
        self.check(params, sync_l=0, rate_l=0.005, feedback=0.44, mod_depth=0.58)

    def waves(self, *values: float) -> bytes:
        text = " ".join(map(str, values))
        data = (
            bytes(12)
            + b"XXXXsetA"
            + f"""<PresetData Setup="SETUP_A">
            <Parameters Type="RealWorld">{text}</Parameters>""".encode()
        )
        return plistlib.dumps({"WavesData": data})

    def test_waves_eq(self):
        left = [1, 4, 0, 77, 7, 1, 0, 14.7, 1456, 1.7, 1, 2, 12.7, 10300, 7]
        left += [1, 2, -2.7, 8787, 7] + [0, 0, 5, 1000, 7] * 6
        data = self.waves(*left, *left, -7.5, -7.5)
        (multi_q, shelf), warnings = self.convert("Q6 (s)", data)
        self.assertEqual(warnings, [])
        params = self.params(multi_q)
        self.check(params, master_gain=-7.5, band1_enabled=1, band1_freq=77)
        self.check(params, band3_gain=14.7, band3_q=1.7, band7_shape=0, band7_gain=12.7)
        self.assertNotIn("band4_freq", params)  # disabled
        kind, _, freq, *_ = struct.unpack_from("<2I3dB", shelf.state, 8)
        self.assertEqual((kind, freq), (cockos.HIGH_SHELF, 8787))
        left = [1, 0, 2.2, 59, 0.59] + [0] * 20 + [1, 1, 7.4, 4932, 0.71]
        data = self.waves(*left, *left, -0.6, -0.6)
        (multi_q,), _ = self.convert("REQ 4 (m)", data)
        params = self.params(multi_q)
        self.check(params, band3_freq=59, band7_freq=4932, master_gain=-0.6)

    def test_fat_eq(self):
        values = [1, 1, 80, 3, 0, 1, 0, 300, 0.74, 3, 1, 550, 10, -16]
        values += [1, 0, 3900, 0.74, 6, 1, 0, 20000, 10, -14, -3.5]
        (multi_q, narrow), _ = self.convert("Fat EQ", self.logic(*values))
        params = self.params(multi_q)
        self.check(params, eq_type=2, british_hpf_freq=80, british_hpf_enabled=1)
        self.check(params, british_lm_freq=300, british_lm_q=0.74, british_lm_gain=3)
        self.check(params, british_hm_freq=3900, british_hf_freq=16000)
        self.check(params, british_hf_gain=-14, british_output_gain=-3.5)
        self.assertNotIn("british_lf_gain", params)
        kind, _, freq, *_ = struct.unpack_from("<2I3dB", narrow.state, 8)
        self.assertEqual((kind, freq), (cockos.BELL, 550))

    def test_strip_pro(self):
        values = dict.fromkeys(range(47), 0.0) | {13: 50, 14: 1, 20: 1, 43: 1}
        values |= {22: 3, 23: 60, 26: 1, 28: 2, 29: 500, 30: 1, 31: 0}
        values |= {5: 2, 6: 130, 7: 7.5, 8: -18, 9: 10, 10: 1, 12: 1}
        data = bytes(8) + struct.pack(">I", len(values))
        data += b"".join(struct.pack(">If", *item) for item in values.items())
        settings = plistlib.dumps({"data": data})
        (multi_comp, multi_q), _ = self.convert("Strip Pro", settings)
        params = self.params(multi_comp)
        self.check(params, digital_ratio=4, digital_knee=7.5, digital_release=130)
        params = self.params(multi_q)
        self.check(params, british_hpf_freq=50, british_lf_gain=3)
        self.assertNotIn("british_lm_gain", params)  # disabled

    def test_pultec(self):
        knobs = [0.3, 0.1, 2 / 3, 0.5, 0.4, 1 / 3, 0, 0.5, 1, 1]
        knobs += [0.25, 0.5, 0.1, 0, 0, 0, 1]
        bank = bytes(20 + 108 + 32) + struct.pack("<17f", *knobs)
        plist = {"data": bank, "program_num": 1, "subtype": int.from_bytes(b"B3AU")}
        (pultec, mids), _ = self.convert("UAD Pultec", plistlib.dumps(plist))
        params = json.loads(pultec.state[8:-8])["params"]
        self.assertEqual(params["lofreq"], {"string": "60"})
        self.assertEqual(params["hifreq"], {"string": "5k"})
        self.assertEqual(params["loboost"], {"f32": 3})
        self.assertEqual(params["hiboost"], {"f32": 4})
        count, kind, _, freq = struct.unpack_from("<3Id", mids.state, 4)
        self.assertEqual((count, kind, freq), (1, cockos.BELL, 300))


class ExtrasTest(unittest.TestCase):
    def convert(self, name: str, *values: float, vendor: str = "EMAG") -> list[Effect]:
        data = b"EMAGPPST" + bytes(8) + struct.pack(f">{len(values)}f", *values)
        return effects.convert(Plugin(0, name, "", vendor, data), "t", [], {}, 120)

    def test_vocal_transformer(self):
        (effect,) = self.convert("VocalTrf", -9, 12, 80, 0)
        header = struct.unpack_from("<IiIII", effect.state)
        self.assertEqual(header, (0, -1, 1, 44, 2))
        _, wet, dry, *voice = struct.unpack_from("<14f", effect.state, 20)
        self.assertAlmostEqual(wet, 0.8)
        self.assertAlmostEqual(dry, 0.2)
        self.assertEqual(voice[1:3], [1, 0.5 - 9 / 48])
        self.assertEqual(voice[6], 0.75)
        self.assertEqual(len(effect.state), 32 + 44)

    def test_stereo(self):
        self.assertEqual(self.convert("DirMixer", 0, 0, 1), [])
        (effect,) = self.convert("DirMixer", 0, 10, 0.2)
        self.assertEqual([round(x) for x in effect.sliders], [10, 20, 0, 0])

    def test_sample_delay(self):
        def convert(left: int, right: int) -> list[Effect]:
            data = b"DLY1" + bytes(28) + struct.pack(">4I", left, 0, 0, right)
            return effects.convert(
                Plugin(0, "SampleDly", "", "CLEM", data), "t", [], {}, 120
            )

        self.assertEqual(convert(0, 0), [])
        (effect,) = convert(0, 441)
        self.assertIn(b'id="rate_l" value="0.001"', effect.state)
        self.assertIn(b'id="rate_r" value="0.011"', effect.state)


class SamplersTest(unittest.TestCase):
    def test_names(self):
        for name, preset, track, expected, note in (
            ("Sculpture", "Marimba.pst", "", "Marimba.exs", 60),
            ("Sculpture", "Dark Night Pad.pst", "", "", 60),
            ("Sculpture", "#default.pst", "", samplers.CLEAN_GUITAR, 60),
            ("Clav", "", "", samplers.CLEAN_GUITAR, 48),
            ("EVD6", "Guitar2.pst", "", samplers.CLEAN_GUITAR, 48),
            ("EVD6", "", "clav", "", 60),
            ("Ultrabeat", "Analog Snare Bank.pst", "", "EXS 808.exs", 38),
            ("Battery", "", "kick adds", samplers.DRUMS, 60),
            ("TheGrand", "", "", "pianos/salamander", 60),
        ):
            result, _, notes = samplers.choose(Plugin(0, name, preset, ""), track)
            self.assertEqual((result, notes.get(60, 60)), (expected, note))
        plugin = Plugin(0, "Trilogy", "", "", b"..Hollow Fretless..")
        name, _, notes = samplers.choose(plugin, "")
        self.assertEqual((name, notes[30]), ("FRETLESS 2.exs", 42))
        plugin = Plugin(0, "Trilogy", "", "", b"..Minimoog Sawtooth..")
        _, params, notes = samplers.choose(plugin, "")
        self.assertEqual((params[exs.BEND_UP], notes[60]), (24, 48))
        self.assertEqual(
            [samplers.superior(n) for n in (24, 36, 61, 67)], [38, 36, 42, 46]
        )

    def test_battery(self):
        cell = (
            '<SampleSlot lowKey="49" highKey="49" rootKey="42" volume="0.5" pan="0.5"'
            ' pitch="2.0" sstart="{}" muteGroup="1"><Sample file="D:\\Kits\\{}"'
            ' lowVelo="1" highVelo="127" layerVolume="1.0"/></SampleSlot>'
        )
        patch = f"<BatteryPatch>{cell.format(100, 'Hat 1.wav')}</BatteryPatch>\0"
        data = b"Battery" + zlib.compress(patch.encode())
        track = Track("drums", plugins=[Plugin(0, "Battery", "", "", data)])
        track.items = [MidiItem(0, 960, "", [Note(0, 1, 0, 49, 100)])]
        song = Song("My song", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "Hat 1.wav"
            source.write_bytes(b"x")
            top = Path(tmp) / "library"
            exs2sfz.convert_song(song, top, {"hat 1.wav": [str(source)]})
            self.assertEqual(track.sfz, "drums/battery_my_song/battery_my_song.sfz")
            text = (top / track.sfz).read_text()
            self.assertIn("lokey=49 hikey=49", text)
            self.assertIn("volume=-3.01 tune=1200 offset=100 group=1", text)
            self.assertTrue((top / "drums/battery_my_song/samples/hat_1.wav").exists())
        self.assertEqual(song.warnings, [])
        layers = [
            battery.Layer("", name, (key, key), (low, low + 9), 1, 0.5, 1)
            for name, key, low in (("a", 40, 1), ("b", 40, 10), ("c", 41, 1))
        ]
        text, missing = battery.write(layers, ["a.wav", None, None], {40, 41})
        self.assertEqual((text.count("sample=a.wav"), missing), (2, ["c"]))
        self.assertEqual(
            battery.split("@v001Gd004KitsF-0001008000kick.wav"), ("Kits", "kick.wav")
        )

    def test_guitar(self):
        self.assertEqual(
            [samplers.guitar(n) for n in (23, 24, 35, 36, 86, 87, 99)],
            [47, 36, 47, 36, 86, 75, 75],
        )

    def test_lower(self):
        notes = [Note(0, 1, 0, pitch, 100) for pitch in (90, 109)]
        self.assertEqual(samplers.lower("Glockenspiel.exs", notes), 0)
        self.assertEqual(samplers.lower("Xylophone.exs", notes), 2)
        self.assertEqual([note.pitch for note in notes], [66, 85])

    def test_lost_instruments(self):
        def sampler(name: str) -> Plugin:
            data = b"SAMPSAM1" + name.encode().ljust(64, b"\0")
            return Plugin(0, "EXS24", "", "CLEM", data)

        for name, expected, note, new in (
            ("Percussion Kit.exs", samplers.PERCUSSION, 81, 57),
            ("Grosse Caisse.exs", samplers.PERCUSSION, 36, 38),
            ("Heavy Metal POWERCHORDS.exs", samplers.CLEAN_GUITAR, 24, 36),
            ("Clavinet ECO.exs", "", 60, 60),
            ("Fretless Bass.exs", "Fretless Bass.exs", 60, 60),
        ):
            result, _, notes = samplers.choose(sampler(name), "")
            self.assertEqual((result, notes.get(note, note)), (expected, new))
        clavinet = sampler("Clavinet ECO.exs")
        (effect,) = effects.convert(clavinet, "t", [], {}, 120)
        self.assertIn("ToneWerk", effect.name)

        track = Track("t", plugins=[sampler("Heavy Metal POWERCHORDS.exs")])
        track.items = [MidiItem(0, 960, "", [Note(0, 1, 0, 24, 100)])]
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        with mock.patch.object(exs2sfz, "convert_plugin", return_value=("", [])):
            exs2sfz.convert_song(song, Path(), {})
        self.assertEqual([n.pitch for n in song.notes(track)], [36, 43])

    def test_guitar_amplifier(self):
        """
        The amplifier is added when neither the track nor its bus has one.
        """
        data = b"SAMPSAM1" + b"Lead Guitar".ljust(64, b"\0")
        bus = Track("b", plugins=[Plugin(0, "Amplitube", "", "")])
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[bus])
        for sends in [], [(bus, 1.0)]:
            plugin = Plugin(0, "EXSP24", "", "", data)
            track = Track("t", plugins=[plugin], sends=sends)
            track.sfz = f"{samplers.CLEAN_GUITAR}/x.sfz"
            song.tracks.append(track)
        with mock.patch.object(
            amps,
            "load",
            return_value=(amps.Tree("ChainSnapshot", {}, []), {"inputLevel": 0.5}),
        ):
            effects.convert_song(song)
        names = [[e.name.split()[1] for e in t.effects] for t in song.tracks]
        self.assertEqual(names, [["TONE3000"], ["TONE3000"], []])


class TemplatesTest(unittest.TestCase):
    def test_captures(self):
        known = {b"\1\2": b"\x08" + bytes(300)}
        model = {"modelId": b"\1\2", "data": known[b"\1\2"]}
        chain = amps.Tree("ChainSnapshot", {}, [amps.Tree("CachedModel", model, [])])
        with mock.patch.object(amps, "load", return_value=(chain, {"inputLevel": 0.5})):
            effect = amps.capture("x", "clean", 5, [])
        text = "\n".join(["<TRACK", *rpp.write_plugin(effect), ">", ""])
        stripped = templates.strip(text, known)
        self.assertLess(len(stripped), len(text) - 300)
        self.assertEqual(templates.restore(stripped, known), text)
        with self.assertRaises(ValueError):
            templates.strip(text, {})
        with self.assertRaises(ValueError):
            templates.restore(stripped, {})


class RppTest(unittest.TestCase):
    def test_speed(self):
        song = Song("s", [(0, 155.0)], [(0, 4, 4)])
        item = AudioItem(0, 0, 3.0, "x", "/x.aiff", speed=1.25, loop=9600)
        lines = rpp.write_item(song, item)
        self.assertIn("LENGTH 3.750000000000", lines)  # of the source
        self.assertIn("PLAYRATE 1.250000000000 1 0 -1 0 0.0025", lines)

    def test_write(self):
        midi = MidiItem(
            3840, 960, 'a "b"', [Note(480, 960, 0, 60, 80, mute=True)], color=0x123456
        )
        audio = AudioItem(0, 0.5, 2.0, "x", "/x.wav", gain=-20)
        song = Song("s", [(0, 60.0), (3840, 120.0)], [(0, 3, 4)])
        bus = Track("bus")
        track = Track("t", items=[audio, midi], color=0x123456, sends=[(bus, 0.5)])
        song.tracks += [track, bus]
        lines = rpp.write(song).splitlines()
        self.assertEqual(lines.count(">"), sum(line[0] == "<" for line in lines))
        for line in (
            "NAME 'a \"b\"'",
            "POSITION 4.000000000000",
            "LENGTH 0.750000000000",  # until the end of the last note
            "Em 480 90 3c 50",
            "Em 960 80 3c 00",
            "SOFFS 0.500000000000",
            "COLOR 17970262 B",
            "PEAKCOL 22426642",
            "VOLPAN 1 0 0.10000000 -1",
            "PT 4.000000000000 120.0000000000 1",
            "AUXRECV 0 0 0.50000000 0 0 0 0 0 0 -1:U 31 -1 ''",
        ):
            self.assertIn(line, lines)

    def test_envelopes_replace_fader_and_pan(self):
        track = Track("t", volume=0.5, pan=-0.5)
        song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
        self.assertIn("VOLPAN 0.50000000 -0.500000 -1 -1 1", rpp.write(song))
        track.volume_points = [(0, 0.25)]
        self.assertIn("VOLPAN 1.00000000 -0.500000 -1 -1 1", rpp.write(song))
        track.pan_points = [(0, 0.5)]
        self.assertIn("VOLPAN 1.00000000 0.000000 -1 -1 1", rpp.write(song))


if __name__ == "__main__":
    unittest.main()
