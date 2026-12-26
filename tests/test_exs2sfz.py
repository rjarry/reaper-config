import struct
import tempfile
import unittest
from pathlib import Path

from logic2reaper import exs, exs2sfz, sfz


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
                output = tmp / "k.sfz"
                self.assertEqual(exs2sfz.convert(tmp / "k.exs", output, files), [])
                lines = output.read_text().splitlines()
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
