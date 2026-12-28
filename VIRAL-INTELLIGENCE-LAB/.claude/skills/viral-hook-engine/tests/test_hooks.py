import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from revisar_hooks import revisar, parecido
class T(unittest.TestCase):
    def test_bueno(self): self.assertEqual(revisar("En mi casa nadie puede decir la palabra domingo."), [])
    def test_malos(self): self.assertTrue(revisar("Hola amigos en este video les cuento algo")); self.assertTrue(revisar("Mira esto")); self.assertTrue(revisar(" ".join(["palabra"] * 30)))
    def test_parecido(self): self.assertGreaterEqual(parecido("En mi pueblo si mientes te encoges", "En mi pueblo si mientes te encoges hoy"), .6)
if __name__ == "__main__": unittest.main()
