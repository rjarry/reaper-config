import unittest

from logic2reaper import rpp
from logic2reaper.song import AudioItem, MidiItem, Note, Song, Track


class RppTest(unittest.TestCase):
    def test_write(self):
        midi = MidiItem(3840, 960, 'a "b"', [Note(480, 960, 0, 60, 80, mute=True)])
        audio = AudioItem(0, 0.5, 2.0, "x", "/x.wav", gain=-20)
        song = Song("s", [(0, 60.0), (3840, 120.0)], [(0, 3, 4)])
        song.tracks.append(Track("t", items=[audio, midi]))
        lines = rpp.write(song).splitlines()
        self.assertEqual(lines.count(">"), sum(line[0] == "<" for line in lines))
        for line in (
            "NAME 'a \"b\"'",
            "POSITION 4.000000000000",
            "LENGTH 0.750000000000",  # until the end of the last note
            "Em 480 90 3c 50",
            "Em 960 80 3c 00",
            "SOFFS 0.500000000000",
            "VOLPAN 1 0 0.10000000 -1",
            "PT 4.000000000000 120.0000000000 1",
        ):
            self.assertIn(line, lines)


if __name__ == "__main__":
    unittest.main()
