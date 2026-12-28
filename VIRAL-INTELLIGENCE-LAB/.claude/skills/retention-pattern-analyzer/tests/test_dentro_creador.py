import json, pathlib, subprocess, sys, tempfile, unittest
S = pathlib.Path(__file__).resolve().parents[1] / "scripts"; sys.path.insert(0, str(S))
from dentro_creador import rho, prueba
class T(unittest.TestCase):
    def test_rho_y_empates(self): self.assertAlmostEqual(rho([1, 2, 3], [5, 6, 9]), 1); self.assertEqual(rho([1, 1, 1], [1, 2, 3]), 0)
    def test_senal(self): self.assertLess(prueba([(list(range(12)), list(range(12)))] * 2, 500)[1], .02)
    def test_tamano_de_creador_no_engana(self):
        r, p = prueba([([1, 2, 3, 4], [900, 100, 100, 900]), ([11, 12, 13, 14], [9e6, 1e6, 1e6, 9e6])], 500); self.assertAlmostEqual(r, 0); self.assertGreater(p, .5)
    def test_ciego_no_filtra_id(self):
        with tempfile.TemporaryDirectory() as d:
            for i in ("tt_111", "tt_222"): pathlib.Path(d, i + ".json").write_text(json.dumps({"id": i, "video": {"duracion_s": 9}, "voz": {"palabras": [[0, "hola"], [5, "adios"]]}}))
            subprocess.run([sys.executable, str(S / "ciego.py"), "--ids", "tt_111,tt_222", "--forense", d, "--salida", d + "/s.txt", "--clave", d + "/k.json"], check=True, capture_output=True)
            t = pathlib.Path(d, "s.txt").read_text(); self.assertNotIn("tt_", t); self.assertIn("[5s] adios", t); self.assertEqual(sorted(json.loads(pathlib.Path(d, "k.json").read_text()).values()), ["tt_111", "tt_222"])
if __name__ == "__main__": unittest.main()
