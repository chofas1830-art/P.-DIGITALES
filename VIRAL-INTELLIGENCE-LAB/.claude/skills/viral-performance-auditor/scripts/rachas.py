#!/usr/bin/env python3
"""Tasa de exito y rachas por canal, a partir de los listados capturados.

  rachas.py --raw research/database/raw [--min 15] [--umbral 10] [--perm 2000]

Exito = vistas >= umbral x mediana del canal. Racha = correlacion de rangos entre un video y el siguiente,
con p por permutacion. Una racha puede ser empuje del canal, tendencia o edad: no demuestra causa.
"""
import argparse, collections, glob, json, pathlib, random, statistics as st, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "retention-pattern-analyzer/scripts"))
from patrones import spearman

def cargar(raw):
    C = collections.defaultdict(dict)
    for p in glob.glob(str(pathlib.Path(raw) / "*.jsonl")):
        for l in open(p, encoding="utf-8"):
            d = json.loads(l)
            if d.get("plataforma") == "TikTok":
                if d.get("vistas_ficha") and d.get("mediana_listado"): C["TT " + d["uploader_id"]][d["id"]] = (-(d["timestamp"] or 0), d["vistas_ficha"])
            elif "/@" in d.get("fuente", "") and d.get("view_count") and d.get("posicion") is not None: C["YT @" + d["fuente"].split("@")[1].split("/")[0]][d["id"]] = (d["posicion"], d["view_count"])
    return {c: [v for _, v in sorted(x.values())] for c, x in C.items()}

def tasa(V, umbral=10): m = st.median(V); return sum(v >= umbral * m for v in V) / len(V)

def racha(V, perm=2000, semilla=7):
    r = spearman(V[:-1], V[1:])
    if r is None: return None, None
    rnd = random.Random(semilla); W = V[:]; c = 0
    for _ in range(perm): rnd.shuffle(W); c += (spearman(W[:-1], W[1:]) or 0) >= r - 1e-9
    return round(r, 2), round((c + 1) / (perm + 1), 4)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", required=True); ap.add_argument("--min", type=int, default=15); ap.add_argument("--umbral", type=float, default=10); ap.add_argument("--perm", type=int, default=2000)
    a = ap.parse_args(); C = {c: v for c, v in cargar(a.raw).items() if len(v) >= a.min}; F = []
    for c, V in C.items(): F.append((c, len(V), st.median(V), tasa(V, a.umbral), *racha(V, a.perm)))
    for f in sorted(F, key=lambda f: -f[3]): print(f"{f[0]:32} n={f[1]:3} mediana={f[2]:>12,.0f} exito={100 * f[3]:4.0f}% racha rho={f[4]} p={f[5]}")
    n = sum(f[1] for f in F); h = sum(round(f[3] * f[1]) for f in F); sig = sum(f[5] is not None and f[5] < .05 for f in F)
    print(f"TOTAL canales={len(F)} videos={n} exitos={h} ({100 * h / n:.1f}%) | rachas p<0.05 en {sig} de {len(F)} canales; rho mediana={st.median(f[4] for f in F if f[4] is not None):.2f}")

if __name__ == "__main__": main()
