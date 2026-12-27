import struct
import unittest
import zlib

import theme


class ThemeTest(unittest.TestCase):
    def test_color(self):
        self.assertEqual(theme.color("#ff8001"), str(0x0180FF))
        self.assertEqual(theme.color("196608"), "196608")

    def test_font(self):
        self.assertEqual(theme.font("F5FFFFFF0102F5", "13"), "F3FFFFFF0102F3")

    def test_parameters(self):
        text = "define_parameter bg\t'Background' 51 0 255\n"
        self.assertEqual(
            theme.set_parameters(text, {"bg": "20"}),
            "define_parameter bg\t'Background' 20 0 255\n",
        )
        with self.assertRaises(ValueError):
            theme.set_parameters(text, {"fg": "20"})

    def test_velocity_colors(self):
        def chunk(name, data):
            return struct.pack(">I", len(data)) + name + data + b"\0" * 4

        head = struct.pack(">2I5B", 157, 2, 8, 2, 0, 0, 0)
        rows = zlib.compress(bytes(2 * (1 + 3 * 157)))
        png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IDAT", rows)
        png = theme.set_velocity_colors(png, {"1": "#000000", "127": "#7e0000"})
        start = png.index(b"IDAT") + 4
        pixels = zlib.decompress(png[start:-16])
        self.assertEqual(pixels[1 + 3 * 11 :][:3], bytes(3))
        self.assertEqual(pixels[1 + 3 * (12 + 64) :][:3], bytes([63, 0, 0]))
        self.assertEqual(pixels[472 + 1 + 3 * (12 + 127) :][:3], bytes([190, 127, 127]))
        self.assertEqual(pixels[1 + 3 * 140 :][:3], bytes(3))
