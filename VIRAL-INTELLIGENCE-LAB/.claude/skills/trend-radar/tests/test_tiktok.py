import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))
from tiktok_publico import normalizar
class T(unittest.TestCase):
    def test_normaliza(self):
        n = normalizar({"id": 9, "uploader": "a", "view_count": 300, "repost_count": 4, "timestamp": 1798202313, "description": "x"}, 100)
        self.assertEqual((n["multiplo"], n["compartidos"], n["upload_date"], n["uploader_id"]), (3.0, 4, "2026-12-25", "@a"))
    def test_dato_ausente_no_es_cero(self):
        n = normalizar({"id": 9, "uploader": "a"}); self.assertIsNone(n["vistas_ficha"]); self.assertIsNone(n["compartidos"])
if __name__ == "__main__": unittest.main()
