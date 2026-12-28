import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import datetime
from fase import fase, Z
f = lambda h, m: fase(datetime.datetime(2026, 12, 28, h, m, tzinfo=Z))
class T(unittest.TestCase):
    def test_fases(self): self.assertEqual(f(12, 59)[0], "preparacion"); self.assertEqual(f(13, 0), ("investigacion", 1)); self.assertEqual(f(18, 29)[1], 17); self.assertIn("consolidacion", f(18, 30)[0]); self.assertIn("cierre", f(19, 0)[0])
if __name__ == "__main__": unittest.main()
