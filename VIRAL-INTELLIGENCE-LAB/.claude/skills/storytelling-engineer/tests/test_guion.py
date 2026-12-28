import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from revisar_guion import analizar
B = "[0-3] VOZ: en mi pueblo nadie puede decir domingo\n[0-3] VISUAL: plaza\n[3-6] VOZ: porque alguien siempre desaparece ese dia\n[3-6] VISUAL: banca vacia"
class T(unittest.TestCase):
    def test_bueno(self): r, e = analizar(B); self.assertEqual(e, []); self.assertEqual(r["duracion_s"], 6)
    def test_no_cabe(self): self.assertTrue(any("no cabe" in x for x in analizar("[0-1] VISUAL: a\n[0-1] VOZ: " + "uno " * 12)[1]))
    def test_visual_largo(self): self.assertTrue(any("8 s" in x for x in analizar("[0-12] VISUAL: a\n[0-3] VOZ: uno dos")[1]))
    def test_sin_formato(self): self.assertIsNone(analizar("texto")[0])
if __name__ == "__main__": unittest.main()
