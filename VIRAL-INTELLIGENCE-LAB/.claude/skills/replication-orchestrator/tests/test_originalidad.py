import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from originalidad import ng
class T(unittest.TestCase):
    def test_copia(self): self.assertTrue(ng("el perro cruza la calle solo hoy", 5) & ng("ayer el perro cruza la calle", 5))
    def test_distinto(self): self.assertFalse(ng("el gato duerme en la barda", 5) & ng("la feria abre temprano los lunes", 5))
if __name__ == "__main__": unittest.main()
