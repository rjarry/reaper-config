import tempfile
import unittest
from pathlib import Path
from unittest import mock

from logic_exporter import library


class FolderTest(unittest.TestCase):
    def test_folder(self):
        with tempfile.TemporaryDirectory() as t:
            settings = Path(t, "sfizz/settings.xml")
            with mock.patch.object(library, "SETTINGS", settings):
                self.assertEqual(library.folder(), "")
                library.set_folder("/a & b/é")
                self.assertEqual(library.folder(), "/a & b/é")
                settings.write_text('<properties><entry key="x">1</entry></properties>')
                library.set_folder("/c")
                self.assertEqual(library.folder(), "/c")
                self.assertIn('<entry key="x">1</entry>', settings.read_text())


if __name__ == "__main__":
    unittest.main()
