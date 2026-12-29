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

    def test_elements(self):
        text = "set mcp.fxlist.font \t+ [1]\n\tset mcp.fxlist.margin [3]\n"
        text += "masterMcpFollow master.mcp.io 20 32\n"
        self.assertEqual(
            theme.set_elements(
                text, {"mcp.fxlist.font": "[16]", "master.mcp.io": "[0]"}
            ),
            "set mcp.fxlist.font [16]\n\tset mcp.fxlist.margin [3]\n"
            "set master.mcp.io [0]\n",
        )
        with self.assertRaises(ValueError):
            theme.set_elements(text, {"fxlist.font": "[16]"})

    def png(self, width, height, kind, rows):
        def chunk(name, data):
            return struct.pack(">I", len(data)) + name + data + b"\0" * 4

        head = struct.pack(">2I5B", width, height, 8, kind, 0, 0, 0)
        return (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", head)
            + chunk(b"IDAT", zlib.compress(rows))
        )

    def pixels(self, png):
        return zlib.decompress(png[png.index(b"IDAT") + 4 : -16])

    def test_key(self):
        pixels = self.pixels(theme.draw_key("#bebebe #5d5d5d"))
        self.assertEqual(pixels[17 + 1 + 4 :][:4].hex(), "bebebeff")
        self.assertEqual(pixels[34 + 1 + 4 :][:8].hex(), "5d5d5dff" * 2)

    def test_velocity_colors(self):
        png = self.png(157, 2, 2, bytes(2 * (1 + 3 * 157)))
        png = theme.set_velocity_colors(png, {"1": "#000000", "127": "#7e0000"})
        pixels = self.pixels(png)
        self.assertEqual(pixels[1 + 3 * 11 :][:3], bytes(3))
        self.assertEqual(pixels[1 + 3 * (12 + 64) :][:3], bytes([63, 0, 0]))
        self.assertEqual(pixels[472 + 1 + 3 * (12 + 127) :][:3], bytes([190, 127, 127]))
        self.assertEqual(pixels[1 + 3 * 140 :][:3], bytes(3))

    def test_image_color(self):
        # white, black, magenta (used by REAPER for margins)
        old = bytes([0, 255, 255, 255, 100, 0, 0, 0, 100, 255, 0, 255, 255])
        new = bytes([0, 1, 2, 3, 255, 0, 0, 0, 100, 255, 0, 255, 255])
        png = theme.set_image_color(self.png(3, 1, 6, old), "#ffffff #010203ff")
        self.assertEqual(self.pixels(png), new)

    def test_meter(self):
        prefs = {"background": "#383838", "0": "#00ff00", "100": "#ff0000"}
        pixels = self.pixels(theme.draw_meter(prefs))
        self.assertEqual(pixels[1 + 9 : 1 + 15], bytes([0x38] * 3 + [255, 0, 0]))
        self.assertEqual(pixels[-3:], bytes([0, 255, 0]))

    def test_macros(self):
        text = "macro a X\nset x 1\nendLayout\n\nendMacro\nmacro ab\nendMacro\n"
        self.assertEqual(
            theme.extend_macros(text, "; comment\nmacro a\nset x 2\nendMacro\n"),
            "macro a X\nset x 1\nset x 2\nendLayout\n\nendMacro\nmacro ab\nendMacro\n",
        )
        with self.assertRaises(ValueError):
            theme.extend_macros(text, "macro b\nendMacro\n")

    def test_pills(self):
        png = self.png(22, 62, 6, bytes(62 * (1 + 4 * 22)))
        pixels = self.pixels(theme.draw_pills(png, "#102030 #405060"))

        def pixel(x, y):
            return pixels[y * 89 + 1 + 4 * x :][:4]

        self.assertEqual(pixel(0, 10), bytes(4))
        self.assertEqual(pixel(1, 2), bytes([0x40, 0x50, 0x60, 0]))
        self.assertEqual(pixel(1, 10), bytes([0x40, 0x50, 0x60, 255]))
        self.assertEqual(pixel(10, 59), bytes([0x40, 0x50, 0x60, 255]))
        self.assertEqual(pixel(10, 10), bytes([0x10, 0x20, 0x30, 255]))

    def test_highlight(self):
        # green, gray, magenta (used by REAPER for margins)
        old = bytes([0, 0, 200, 100, 9, 80, 80, 80, 255, 255, 0, 255, 255])
        new = bytes([0, 0, 100, 200, 9, 80, 80, 80, 255, 255, 0, 255, 255])
        png = theme.set_highlight(self.png(3, 1, 6, old), "#0080ff")
        self.assertEqual(self.pixels(png), new)
        with self.assertRaises(ValueError):
            theme.set_highlight(self.png(3, 1, 6, b"\1" + old[1:]), "#0080ff")
