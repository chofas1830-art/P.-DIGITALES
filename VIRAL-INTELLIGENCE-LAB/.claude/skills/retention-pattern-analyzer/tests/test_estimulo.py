import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
try: from estimulo import picos, hueco, resumen
except ImportError: picos = None
@unittest.skipIf(picos is None, "falta numpy")
class T(unittest.TestCase):
    def test_picos_separados(self): self.assertEqual(picos([0, 20, 0, 0, 0, 30, 29, 0], 14, 3), [1, 5])
    def test_hueco(self): self.assertEqual(hueco([1, 2, 7], 10), 5); self.assertEqual(hueco([], 8), 8)
    def test_por_minuto(self): self.assertEqual(resumen([1, 2, 6], [], 30, 1)["visual_min"], 6)
if __name__ == "__main__": unittest.main()
