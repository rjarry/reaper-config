import importlib
import unittest

merge_ini = importlib.import_module("merge-ini")


class MergeTest(unittest.TestCase):
    def merge(self, old: str, prefs: str) -> str:
        prefs = merge_ini.parse(prefs.splitlines())
        new = merge_ini.merge(old.splitlines(True), prefs)
        self.assertEqual(merge_ini.merge(new, prefs), new)
        return "".join(new)

    def test_replace_add_and_keep(self):
        old = "[a]\nX=1 // note\ny=2\n\n[b]\ny=3\n"
        new = "[a]\nX=1 // note\ny=9\nz=5\n\n[b]\ny=3\n\n[c]\nk=v\n"
        self.assertEqual(self.merge(old, "[a]\ny=9\nz=5\n[c]\nk=v\n"), new)

    def test_comments(self):
        prefs = "# vim: ft=dosini\n\n[a]\n# y=1\ny=#9\n"
        self.assertEqual(self.merge("", prefs), "[a]\ny=#9\n")

    def test_empty(self):
        self.assertEqual(self.merge("", "[a]\ny=9\n"), "[a]\ny=9\n")

    def test_no_final_newline(self):
        self.assertEqual(self.merge("[a]\nx=1", "[a]\ny=2\n"), "[a]\nx=1\ny=2\n")


if __name__ == "__main__":
    unittest.main()
