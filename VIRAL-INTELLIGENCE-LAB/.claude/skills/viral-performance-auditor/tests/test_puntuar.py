import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from puntuar import total, MAX
class T(unittest.TestCase):
    def test_suma(self): self.assertEqual(sum(MAX.values()), 100); self.assertEqual(total({k: str(v) for k, v in MAX.items()}), 100)
    def test_fuera_de_rango(self): self.assertRaises(ValueError, total, {**{k: "0" for k in MAX}, "gancho": "21"})
if __name__ == "__main__": unittest.main()
