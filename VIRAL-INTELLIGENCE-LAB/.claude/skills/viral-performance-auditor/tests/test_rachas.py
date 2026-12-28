import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))
from rachas import racha, tasa
class T(unittest.TestCase):
    def test_tasa(self): self.assertAlmostEqual(tasa([1, 1, 1, 1, 50]), .2)
    def test_racha_clara(self): r, p = racha(list(range(1, 31)), 300); self.assertGreater(r, .9); self.assertLess(p, .05)
    def test_alternancia_no_es_racha(self): r, p = racha([1, 100] * 12, 300); self.assertLess(r, 0); self.assertGreater(p, .5)
if __name__ == "__main__": unittest.main()
