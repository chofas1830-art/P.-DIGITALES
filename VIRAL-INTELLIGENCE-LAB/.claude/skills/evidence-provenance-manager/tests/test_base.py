import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import csv, json, tempfile, os, argparse
import base
from ficha_publica import leer, entero
class T(unittest.TestCase):
    def test_entero(self): self.assertEqual(entero("View 1,819 comments"), 1819); self.assertIsNone(entero("Comments"))
    def test_ficha_no_inventa(self):
        r = leer("<html></html>"); self.assertTrue(all(r[k] is None for k in ("upload_date", "like_count", "comment_count", "vistas_ficha")))
    def test_construye_y_calcula(self):
        with tempfile.TemporaryDirectory() as d:
            open(d + "/r.jsonl", "w").write(json.dumps({"id": "x", "upload_date": "2026-12-18", "like_count": 20, "comment_count": 1, "vistas_ficha": 1000, "uploader_id": "@c", "url": "u", "capturado_utc": "2026-12-28T00:00:00"}))
            open(d + "/m.tsv", "w").write("x\tA\ny\tB\n"); o = d + "/o.csv"
            base.construir(argparse.Namespace(raw=d, muestra=d + "/m.tsv", notas=None, out=o)); R = list(csv.DictReader(open(o)))
            self.assertEqual((R[0]["vistas_por_dia"], R[0]["tasa_me_gusta_pct"], R[0]["compartidos"]), ("100", "2.0", "")); self.assertEqual(R[1]["vistas"], "")
    def test_validar_detecta(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="") as f:
            w = csv.DictWriter(f, base.COLS); w.writeheader()
            for v in ("10", "10"): w.writerow({"id": "x", "vistas": v, "me_gusta": "50"})
        self.assertEqual(base.validar(f.name), 1); os.unlink(f.name)
    def test_velocidad(self):
        from velocidad import velocidades
        c = lambda h, v: {"id": "x", "vistas_ficha": v, "capturado_utc": f"2026-12-28T{h}:00:00+00:00"}
        self.assertEqual(velocidades([c(12, 1500), c(10, 1000)])[0]["vistas_por_hora"], 250); self.assertEqual(velocidades([c(10, 5)]), [])
if __name__ == "__main__": unittest.main()
