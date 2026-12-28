"""Genera un video sintetico con cortes conocidos y comprueba que se midan bien."""
import json, pathlib, shutil, subprocess, sys, tempfile, unittest
S = pathlib.Path(__file__).resolve().parents[1] / "scripts/forense.py"
try: import cv2
except ImportError: cv2 = None
@unittest.skipUnless(cv2 and shutil.which("ffmpeg"), "requiere opencv y ffmpeg (usa el .venv del laboratorio)")
class T(unittest.TestCase):
    def test_cortes_y_silencio(self):
        with tempfile.TemporaryDirectory() as d:
            v = d + "/v.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y"] + sum([["-f", "lavfi", "-i", f"color={c}:s=180x320:r=24:d=2"] for c in ("red", "blue", "green")], []) + ["-f", "lavfi", "-i", "sine=440:d=3", "-filter_complex", "[0][1][2]concat=n=3:v=1:a=0[v];[3]apad=whole_dur=6[a]", "-map", "[v]", "-map", "[a]", v], check=True)
            subprocess.run([sys.executable, "-I", str(S), v, "--id", "t", "--out", d, "--sin-voz", "--laminas", d + "/l"], check=True, capture_output=True)
            r = json.load(open(d + "/t.json")); self.assertEqual(r["video"]["n_cortes"], 2)
            for a, b in zip(r["video"]["cortes_s"], (2, 4)): self.assertAlmostEqual(a, b, delta=.15)
            self.assertAlmostEqual(r["audio"]["silencios_s"][0][0], 3, delta=.3); self.assertTrue(pathlib.Path(d, "l/t.jpg").exists())
    def test_muestras_rango(self):
        sys.path.insert(0, str(S.parent)); import forense
        with tempfile.TemporaryDirectory() as d:
            w = d + "/a.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=440:d=1", "-ac", "1", "-ar", "16000", "-fflags", "+bitexact", "-map_metadata", "-1", w], check=True)
            x = forense.muestras(w); self.assertEqual(str(x.dtype), "float32"); self.assertAlmostEqual(len(x), 16000, delta=2)
if __name__ == "__main__": unittest.main()
