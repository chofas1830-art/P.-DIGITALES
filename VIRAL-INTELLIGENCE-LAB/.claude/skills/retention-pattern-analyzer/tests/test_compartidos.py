import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))
from compartidos import tasas
class T(unittest.TestCase):
    def test_mediana(self): self.assertEqual(tasas([{"vistas_ficha": 1000, "compartidos": k} for k in (1, 2, 3, 4, 90)])["compartidos"], 3)
    def test_pocos_datos(self): self.assertIsNone(tasas([{"vistas_ficha": 1000, "compartidos": 5}] * 4))
    def test_ignora_sin_dato(self): self.assertIsNone(tasas([{"vistas_ficha": 5000, "compartidos": None}] * 9))
if __name__ == "__main__": unittest.main()
