import sys, pathlib, unittest; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from shorts_publicos import numero, extraer, url_de
from radar import atipicos
class T(unittest.TestCase):
    def test_numero(self):
        for t, v in [("2.1 million views", 2100000), ("963 views", 963), ("1,819 views", 1819), ("54 thousand views", 54000), ("7.4M", 7400000), ("1.1 billion views", 1100000000), (None, None), ("No views", None)]: self.assertEqual(numero(t), v, t)
    def test_extraer(self):
        h = """<script>var ytInitialData = {"a":[{"shortsLockupViewModel":{"accessibilityText":"Hola, mundo, 2.1 million views - play Short","onTap":{"reelWatchEndpoint":{"videoId":"abc"}}}}]};</script>"265 thousand subscribers, 1 videos" """
        s, f = extraer(h); self.assertEqual(s, "265 thousand"); self.assertEqual((f[0]["id"], f[0]["title"], f[0]["view_count"]), ("abc", "Hola, mundo", 2100000))
    def test_pagina_sin_datos(self): self.assertEqual(extraer("<html></html>"), (None, []))
    def test_atipicos_requiere_muestra(self):
        self.assertIsNone(atipicos([{"view_count": 5}])[0]["multiplo"]); self.assertEqual(atipicos([{"view_count": v} for v in (1, 2, 2, 2, 20)])[4]["multiplo"], 10)
    def test_url(self): self.assertIn("en+mi+pueblo", url_de("buscar:en mi pueblo"))
if __name__ == "__main__": unittest.main()
