import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from guion_a_srt import srt, ts
class T(unittest.TestCase):
    def test_tiempo(self): self.assertEqual(ts(61.5), "00:01:01,500")
    def test_srt(self):
        s = srt([(0.0, 4.0, "VOZ", "uno dos tres cuatro cinco seis")], 3); self.assertEqual(s.count("-->"), 2); self.assertIn("00:00:04,000", s)
if __name__ == "__main__": unittest.main()
