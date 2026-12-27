import base64
import struct
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from logic2reaper import exs, exs2sfz, rpp, sfz
from logic2reaper.song import Plugin, Song, Track
from logic2reaper.substitutes import PIANO


def block(order: str, kind: int, name: bytes, payload: bytes, flag: int = 0) -> bytes:
    head = struct.pack("<BBBB", order == "<", 0, 0, kind)
    head += struct.pack(order + "III", len(payload) | flag, 0, 0)
    head += b"TBOS" if order == "<" else b"SOBT"
    return (head + name).ljust(exs.HEADER, b"\0") + payload


def zone(
    order: str,
    flags: int,
    key: int,
    low: int,
    high: int,
    group: int,
    volume: int = 0,
    loop: int = 0,
) -> bytes:
    b = bytearray(96)
    struct.pack_into("<BBbbb", b, 0, flags, key, 0, 0, volume)
    b[6:11] = key, key, 0, low, high
    struct.pack_into(order + "4I", b, 12, 0, 1000, 100, 900)
    b[33] = loop
    struct.pack_into(order + "2i", b, 88, group, 0)
    return bytes(b)


def instrument(order: str, flag: int = 0) -> bytes:
    """
    A hi-hat zone in a group limited to one voice and a looped zone without
    group.
    """
    group = bytearray(92)
    struct.pack_into("<bbBBB", group, 0, -2, 0, 1, 1, 0)
    group[5:7] = 0, 127
    sample = bytearray(592)
    struct.pack_into(order + "I", sample, 4, 1000)
    sample[80:90] = b"Disk:Kit A"
    sample[336:343] = b"Hat.wav"
    params = {exs.VOLUME: -1, exs.SUSTAIN: 0, exs.DECAY: 127, exs.VELOCITY: -20}
    keys = bytes(params).ljust(100, b"\0")
    values = struct.pack(order + "4h", *params.values()).ljust(200, b"\0")
    return b"".join(
        (
            block(order, 0, b"kit", bytes(40), flag),
            block(order, exs.ZONE, b"a", zone(order, 11, 42, 1, 89, 0, 12), flag),
            block(order, exs.ZONE, b"b", zone(order, 0, 60, 5, 6, -1, 0, 1), flag),
            block(order, exs.GROUP, b"HiHat", bytes(group), flag),
            block(order, exs.SAMPLE, b"x", bytes(sample), flag),
            block(
                order,
                exs.PARAMETERS,
                b"p",
                struct.pack(order + "I", 100) + keys + values,
                flag,
            ),
        )
    )


class Exs2SfzTest(unittest.TestCase):
    def test_convert(self):
        for order, flag in (("<", 0), (">", 0), (">", 0x8000)):
            with self.subTest(
                order=order, flag=flag
            ), tempfile.TemporaryDirectory() as t:
                tmp = Path(t).resolve()
                for name in ("Kit A", "Kit B"):
                    (tmp / name).mkdir()
                    (tmp / name / "hat.WAV").touch()
                (tmp / "k.exs").write_bytes(instrument(order, flag))
                files = exs2sfz.index([t])
                source = tmp / "k.exs"
                kit = exs.parse(source.read_bytes())
                text, warnings = exs2sfz.convert(kit, source, tmp, files)
                self.assertEqual(warnings, [])
                lines = text.splitlines()
            self.assertIn("global_volume=2.01", lines[1].split())
            self.assertIn("amp_velcurve_1=0.1", lines[1].split())
            loop, hat = (line for line in lines if line.startswith("<region>"))
            self.assertIn(" lovel=0 hivel=127 ", loop)  # range not enabled
            self.assertIn("loop_continuous loop_start=100 loop_end=899", loop)
            self.assertIn(" lovel=1 hivel=89 pitch_keytrack=0 volume=10 ", hat)
            self.assertIn("loop_mode=one_shot", hat)
            self.assertTrue(hat.endswith(" sample=Kit A/hat.WAV"))
            self.assertIn("ampeg_decay=10 ampeg_sustain=0", lines[-2])
            self.assertIn("polyphony=1", lines[-2])

    def test_song(self):
        """
        Three tracks: the last one has other settings than the first ones.
        """
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t).resolve()
            (tmp / "hat.wav").touch()
            (tmp / "Kit.exs").write_bytes(instrument("<"))
            song = Song("s", [(0, 60.0)], [(0, 4, 4)])
            for magic, order, velocity in (
                (b"PMAS1MAS", "<", -40),
                (b"SAMPSAM1", ">", -40),
                (b"PMAS1MAS", "<", -60),
            ):
                data = bytes(40) + magic + b"kit".ljust(64, b"\0")
                data += struct.pack(order + "6i", exs.VELOCITY, velocity, 0, 5, 9, 9)
                plugin = Plugin(0, "EXS24", "", "CLEM", data)
                song.tracks.append(Track("t", plugins=[plugin]))
            exs2sfz.convert_song(song, tmp / "out", exs2sfz.index([t]))
            self.assertEqual(song.warnings, [])
            a, b, c = (track.sfz for track in song.tracks)
            folder = tmp / "out" / tmp.name
            self.assertEqual((a, b), (str(folder / "Kit version 2.sfz"), a))
            self.assertEqual(c, str(folder / "Kit version 3.sfz"))
            self.assertIn("amp_velcurve_1=0.1 ", (folder / "Kit.sfz").read_text())
            # another song with the same settings
            other = Song("o", [(0, 60.0)], [(0, 4, 4)])
            other.tracks = [Track("t", plugins=song.tracks[2].plugins)]
            exs2sfz.convert_song(other, tmp / "out", exs2sfz.index([t]))
            self.assertEqual(other.tracks[0].sfz, c)
            self.assertEqual(len(list(folder.iterdir())), 3)
            self.assertIn("amp_velcurve_1=0.01 ", Path(a).read_text() + " ")
            self.assertIn("amp_velcurve_1=0.001", Path(c).read_text())
        lines = rpp.write(song).splitlines()
        start = lines.index("BYPASS 0 0 0") + 3
        chunk = b"".join(map(base64.b64decode, lines[start : lines.index(">", start)]))
        self.assertIn(a.encode() + b"\0", chunk)

    def test_same_in_all_songs(self):
        name = "DrumKIT Diabeteman"
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t).resolve()
            (tmp / "hat.wav").touch()
            (tmp / f"{name}.exs").write_bytes(instrument("<"))
            song = Song("s", [(0, 60.0)], [(0, 4, 4)])
            # old songs do not store the extension
            for velocity, ext in (-40, ".exs"), (-60, ""):
                data = b"PMAS1MAS" + (name + ext).encode().ljust(64, b"\0")
                data += struct.pack("<4i", exs.VELOCITY, velocity, 0, 0)
                plugin = Plugin(0, "EXS24", "", "CLEM", data)
                song.tracks.append(Track("t", plugins=[plugin]))
            exs2sfz.convert_song(song, tmp / "out", exs2sfz.index([t]))
            a, b = (track.sfz for track in song.tracks)
            self.assertEqual(a, b)
            # the value of the instrument
            self.assertIn("amp_velcurve_1=0.1 ", Path(a).read_text())

    def test_substitute(self):
        with tempfile.TemporaryDirectory() as t:
            tmp = Path(t).resolve()
            (tmp / "hat.wav").touch()
            (tmp / "MUSICMAN 1.exs").write_bytes(instrument("<"))
            files = exs2sfz.index([t])
            out = tmp / "out"
            path, warnings = exs2sfz.convert_plugin("Attitude Bass.exs", {}, out, files)
            self.assertEqual(path, str(out / tmp.name / "MUSICMAN 1.sfz"))
            self.assertIn("hat.wav", Path(path).read_text())
            self.assertEqual(warnings, ["replaced by MUSICMAN 1.exs"])

            with mock.patch.object(exs2sfz, "LIBRARIES", tmp):
                piano = tmp / PIANO
                with self.assertRaises(ValueError):
                    exs2sfz.convert_plugin("Steinway Piano.exs", {}, out, files)
                piano.parent.mkdir(parents=True)
                piano.touch()
                path, _ = exs2sfz.convert_plugin("Steinway Piano.exs", {}, out, files)
                self.assertEqual(path, str(piano))

    def test_old_group(self):
        # bytes 3 and 4 are swapped in old files
        old = bytes([0, 0, 0, 0, 1, 0, 127]) + bytes(85)
        self.assertEqual(exs.group("strings", old, ">").exclusive, 0)

    def test_sustain_offset(self):
        group = exs.Group("g", 0, 0, 0, 0, (0, 127), 0, 50, -10, False, 0)
        ops = sfz.envelope({exs.SUSTAIN: 0, exs.RELEASE: 42}, group)
        self.assertEqual(ops["ampeg_sustain"], 100)
        self.assertAlmostEqual(float(ops["ampeg_release"]), 0.1096, 3)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            exs.parse(b"RIFF" + bytes(100))
        with self.assertRaises(ValueError):
            exs.parse(instrument("<")[:-1])


if __name__ == "__main__":
    unittest.main()
