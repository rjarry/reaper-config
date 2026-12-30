import tempfile
import unittest
from pathlib import Path

from logic_exporter import cockos, collect
from logic_exporter.song import AudioItem, Song, Track


class CollectTest(unittest.TestCase):
    def test_collect(self):
        with tempfile.TemporaryDirectory() as tmp:
            top = Path(tmp)
            for i, name in enumerate(("a/Été 1.wav", "b/Été 1.wav", "c/Lost#1.aif")):
                path = top / name
                path.parent.mkdir()
                path.write_bytes(bytes(i + 1))
            sources = [str(top / "a/Été 1.wav"), str(top / "b/Été 1.wav")]
            items = [AudioItem(0, 0, 1, "x", p) for p in (*sources, "Lost#1.aif", "no")]
            track = Track("t", items=items)
            track.effects = [cockos.reaverb(sources[0], 0, 1)]
            song = Song("s", [(0, 120.0)], [(0, 4, 4)], tracks=[track])
            files = {"lost#1.aif": [str(top / "c/Lost#1.aif")], "no": sources}
            collect.locate(song, files)
            folder = top / "songs/my_song"
            collect.collect(song, folder)
            self.assertEqual(
                [i.path for i in items],
                ["audio/ete_1.wav", "audio/ete_1_2.wav", "audio/losts1.aif", "no"],
            )
            self.assertEqual(track.effects[0].impulse, "audio/ete_1.wav")
            self.assertEqual((folder / "audio/ete_1_2.wav").stat().st_size, 2)
            text = (folder / "my_song.RPP").read_text()
            self.assertIn('FILE "audio/ete_1_2.wav"', text)
            self.assertNotIn(tmp, text)
            with self.assertRaises(FileExistsError):
                collect.collect(song, folder)


if __name__ == "__main__":
    unittest.main()
