import struct
import tempfile
import unittest
import wave
from pathlib import Path

from logic_exporter import collect, compressors, protools
from logic_exporter.song import AudioItem


def block(kind: int, *parts: bytes) -> bytes:
    data = struct.pack(">H", kind) + b"".join(parts)
    return struct.pack(">BHI", protools.MARK, 1, len(data)) + data


def string(text: str) -> bytes:
    data = text.encode("mac-roman")
    return struct.pack(">I", len(data)) + data


def encrypt(*blocks: bytes) -> bytes:
    data = bytearray(b"\x03" + bytes(16) + b"\1\1\1" + b"".join(blocks))
    key = next(i for i in range(256) if i * 53 & 0xFF == 1)
    for i in range(20, len(data)):
        data[i] ^= i * key & 0xFF
    return bytes(data)


def clip(name: str, offset: int, length: int, file: int) -> bytes:
    sizes = bytes([0, 0, 0, 0x20, 0x20])
    values = struct.pack("<2H", offset, length)
    inner = block(0x1007, string(name), sizes, values)
    return block(0x1008, inner, struct.pack(">I", file))


def fade(kind: int, curve: int, before: int, length: int, bend: int = 0) -> bytes:
    sizes = bytes([0, 0, 0, 0x22, 0])
    values = struct.pack("<2H", before, length)
    inner = block(0x1007, string(""), sizes, values)
    tail = bytes([kind, curve]) + bytes(42) + struct.pack(">h", bend) + bytes(16)
    return block(0x100A, block(0x1008, inner), tail)


def entry(number: int, start: int, is_fade: bool = False, mute: bool = False) -> bytes:
    data = struct.pack(">HIBQ", 0, number, 0, start) + bytes([3, 0, 0, mute, 1, 0])
    return block(0x1050, block(0x104F, data), bytes([is_fade]))


def automation(*points: tuple[int, int]) -> bytes:
    data = struct.pack(">I", len(points))
    for sample, value in points:
        data += struct.pack(">IQHi", 1, sample, 0, value)
    return block(protools.AUTOMATION, data)


def output(path: int | None, volume: int, pan: tuple[int, int], *points) -> bytes:
    values = bytearray(78)
    values[0] = 1
    for offset, value in (1, volume), (13, pan[0]), (41, pan[1]):
        struct.pack_into(">i", values, offset, value)
    route = struct.pack(">IHBB", path is not None, path or 0, 1, 1)
    return block(
        protools.OUTPUT, block(0x1029, bytes(values)), automation(*points), route
    )


def strip(
    kind: int, name: str, stereo: bool, source: int, inserts: bytes, *outputs: bytes
) -> bytes:
    title = block(protools.NAME, block(0x101B, string(name)))
    head = struct.pack(">BHB", stereo, source, 1)
    return block(0x101C, title, head, block(protools.INSERTS, inserts), *outputs)


def session() -> bytes:
    names = "Audio Files", "a.L.wav", "a.R.wav", "b.wav"
    table = b"".join(string(name) + bytes(9) for name in names)
    chunk = b'<x><PresetData Setup="SETUP_A"><P Type="RealWorld">0 -6 -1 </P>'
    chunk = bytes(4 * 4) + b"ksWVL1  N3EUXPst" + b"<Preset " + chunk + b"setA"
    settings = block(
        protools.SETTINGS, bytes(2), block(0x1038, chunk), b"\1\0\0\xff\xff\xff\1\1\1"
    )
    plugin = block(protools.INSERT, block(0x102F, bytes(2), settings), b"\0")
    hard = -100, 100
    tracks = [
        block(
            protools.AUDIO_STRIP,
            strip(0x101C, "drums", True, 0, plugin, output(1, -60, hard)),
            struct.pack(">3I", 0, 1, 0),
        ),
        block(
            protools.AUDIO_STRIP,
            strip(
                0x101C,
                "guitar",
                False,
                0,
                b"",
                output(0, 0, (-100, 0), (0, 0), (44100, -200)),
                output(1, -200, (0, 0), (0, 0), (9, -9)),
            ),
            struct.pack(">3I", 1, 1, 1),
        ),
        block(
            protools.AUX_STRIP, strip(0x101C, "bus", True, 1, b"", output(0, 0, hard))
        ),
    ]
    meters = [
        struct.pack(">Q3I", protools.ORIGIN + tick, bar, num, 4) + bytes(16)
        for tick, bar, num in ((0, 1, 4), (4 * protools.QUARTER, 2, 3))
    ]
    return encrypt(
        block(protools.RATE, bytes(2), struct.pack(">I", 44100)),
        block(protools.TEMPO_MAP, bytes(protools.EMPTY_MAP)),
        block(protools.METERS, bytes(11), struct.pack(">I", 2), *meters),
        block(protools.TEMPO, struct.pack(">d", 90)),
        block(
            protools.FILES,
            block(0x103A, bytes(9), table),
            *(block(0x1003, struct.pack(">I", i)) for i in (1, 2, 3)),
        ),
        block(
            protools.CLIPS,
            clip("beat.L", 100, 1000, 0),
            clip("beat.R", 100, 1000, 1),
            clip("riff", 0, 2000, 2),
            clip("riff-01", 3000, 1000, 2),
        ),
        block(
            protools.FADES,
            fade(protools.CROSSFADE, 1, 100, 200),
            fade(protools.FADE_OUT, 2, 300, 300, -1834),
        ),
        block(
            protools.PLAYLISTS,
            block(0x1014, string("drums"), struct.pack(">BI2H", 1, 2, 0, 1)),
            block(0x1014, string("guitar"), struct.pack(">BIH", 0, 1, 2)),
        ),
        block(
            protools.CHANNELS,
            block(
                0x1052,
                entry(0, protools.MUSICAL + protools.ORIGIN),
                entry(0, 500, mute=True),
            ),
            block(0x1052, entry(1, 0), entry(1, 500, mute=True)),
            block(
                0x1052,
                entry(2, 1000),
                entry(0, 3000, True),
                entry(3, 3000),
                entry(1, 4000, True),
            ),
        ),
        block(
            protools.PLUGINS,
            block(0x1017, b"\0", string("L1 limiter"), b"ksWVL1  N3EU"),
        ),
        block(
            protools.PATHS,
            block(0x1021, b"\1\1", string("Out 1-2")),
            block(0x1021, b"\2\1", string("Bus 1-2")),
        ),
        block(protools.MIDI),
        block(protools.MIXER, *tracks),
    )


class ProToolsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.top = Path(tmp.name)
        (self.top / "Audio Files").mkdir()
        for i, name in enumerate(("a.L.wav", "a.R.wav", "b.wav")):
            with wave.open(str(self.top / "Audio Files" / name), "wb") as f:
                f.setparams((1, 2, 44100, 0, "NONE", ""))
                f.writeframes(bytes([i, i]) * (4 + i))
        (self.top / "x.ptf").write_bytes(session())
        importer = protools.Importer(self.top / "x.ptf")
        self.sample = importer.sample
        self.song = importer.convert()

    def test_mixer(self):
        drums, guitar, bus = self.song.tracks
        self.assertEqual(self.song.tempos, [(0, 90.0)])
        self.assertEqual(self.song.meters, [(0, 4, 4), (3840, 3, 4)])
        tick = protools.MUSICAL + protools.ORIGIN + 3 * protools.QUARTER
        self.assertEqual(self.sample(tick), 88200)
        self.assertAlmostEqual(drums.volume, 0.501, 3)
        self.assertEqual((drums.sends, drums.to_master), ([(bus, 1.0)], False))
        self.assertEqual((guitar.pan, guitar.volume), (-1, 1))
        self.assertAlmostEqual(guitar.sends[0][1], 0.1)
        self.assertEqual(guitar.volume_points[0], (0, 1))
        self.assertAlmostEqual(guitar.volume_points[1][1], 0.1)
        self.assertEqual(guitar.volume_points[1][0], 1440)
        self.assertAlmostEqual(protools.pan_law(0), 0.75, 3)
        warning = "guitar: only the automation of the volume is kept"
        self.assertEqual(self.song.warnings, [warning])
        (plugin,) = drums.plugins
        self.assertEqual((plugin.name, plugin.bypass), ("L1 limiter", False))
        self.assertEqual(compressors.waves(plugin), [0, -6, -1])

    def test_clips(self):
        def samples(item: AudioItem) -> list[int]:
            seconds = self.song.seconds(item.tick), item.offset, item.length
            return [round(44100 * s) for s in (*seconds, item.fade_in, item.fade_out)]

        drums, guitar, _ = self.song.tracks
        # the second clip hides the end of the first one
        self.assertEqual(samples(drums.items[0]), [0, 100, 500, 0, 0])
        self.assertEqual([i.mute for i in drums.items], [False, True])
        self.assertEqual(drums.items[0].name, "beat")
        first, second = guitar.items
        self.assertEqual(samples(first), [1000, 0, 2100, 0, 200])
        self.assertEqual(samples(second), [2900, 2900, 1100, 200, 300])
        self.assertEqual(second.fade_in_shape[0], protools.EQUAL_POWER)
        self.assertAlmostEqual(second.fade_out_shape[1], -0.691, 3)

    def test_stereo(self):
        folder = self.top / "song"
        collect.collect(self.song, folder)
        with wave.open(str(folder / "audio/a_stereo.wav"), "rb") as f:
            self.assertEqual((f.getnchannels(), f.getnframes()), (2, 5))
            self.assertEqual(f.readframes(5), b"\0\0\1\1" * 5)
        self.assertEqual(len(list((folder / "audio").iterdir())), 2)


if __name__ == "__main__":
    unittest.main()
