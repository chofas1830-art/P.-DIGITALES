#!/usr/bin/env python3
"""Golpes de estimulo por segundo: picos visuales (corte, sacudida, destello) y de sonido.

  estimulo.py video.mp4 [...] --out estimulo.json
Mide cuanto pasa en pantalla; no mide retencion ni si gusta. Necesita ffmpeg y numpy.
"""
import argparse, json, pathlib, subprocess
import numpy as np
FPS, W, H, SR = 12, 54, 96, 8000
def picos(x, umbral, separa):
    """Indices de maximos locales por encima del umbral, separados al menos `separa` muestras."""
    o = []
    for i in range(len(x)):
        if x[i] >= umbral and x[i] == max(x[max(0, i - 1):i + 2]) and (not o or i - o[-1] >= separa): o.append(i)
    return o
def hueco(t, dur):
    t = [0.0] + sorted(t) + [dur]; return max(b - a for a, b in zip(t, t[1:]))
def resumen(tv, ts, dur, mov):
    m = dur / 60
    return dict(dur=round(dur, 1), visual_min=round(len(tv) / m, 1), sonido_min=round(len(ts) / m, 1), hueco_max=round(hueco(tv + ts, dur), 1), hueco_visual=round(hueco(tv, dur), 1), visual_5s=sum(t < 5 for t in tv), movimiento=round(mov, 2))
def mide(ruta):
    ff = ["ffmpeg", "-v", "error", "-threads", "1", "-i", str(ruta)]
    v = np.frombuffer(subprocess.run(ff + ["-vf", f"fps={FPS},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, H, W).astype(np.int16)
    d = np.abs(np.diff(v, axis=0)).mean((1, 2)); tv = [(i + 1) / FPS for i in picos(d, 14, 3)]
    a = np.frombuffer(subprocess.run(ff + ["-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float) / 32768
    n = SR // 20; e = 20 * np.log10(np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-4); s = np.maximum(0, e[2:] - e[:-2]); ts = [(i + 2) / 20 for i in picos(s, 9, 4)]
    return resumen(tv, ts, len(v) / FPS, float(np.median(d)))
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("videos", nargs="+"); ap.add_argument("--out", required=True); a = ap.parse_args()
    R = {pathlib.Path(v).stem: mide(v) for v in a.videos}; pathlib.Path(a.out).write_text(json.dumps(R, indent=0)); print(len(R), "videos")
if __name__ == "__main__": main()
