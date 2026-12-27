import unittest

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
