import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from patrones import spearman, contraste
class T(unittest.TestCase):
    def test_spearman(self): self.assertAlmostEqual(spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1); self.assertAlmostEqual(spearman([1, 2, 3], [3, 2, 1]), -1)
    def test_senal_clara(self): self.assertLess(contraste([(i, i >= 10, "") for i in range(20)], 1000)["p_permutacion"], .01)
    def test_muestra_chica(self): self.assertIn("insuficiente", contraste([(1, True, ""), (2, False, "")])["veredicto"])
    def test_efecto_de_canal_no_engana(self):
        f = [(1000 + i, True, "grande") for i in range(8)] + [(i, False, "chico") for i in range(8)]
        self.assertEqual(contraste(f, 500)["veredicto"], "sin evidencia")
if __name__ == "__main__": unittest.main()
