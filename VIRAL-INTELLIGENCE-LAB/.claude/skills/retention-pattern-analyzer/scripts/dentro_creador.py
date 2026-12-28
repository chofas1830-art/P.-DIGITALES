#!/usr/bin/env python3
"""Dentro de cada creador: ¿duracion y compartidos por mil van con las vistas?

  dentro_creador.py raw/tiktok.jsonl --creadores @a,@b [--min-dias 3] [--hoy 2026-12-28] [--filtro regex]
Spearman por creador, permutacion estratificada (dos colas) y mediana de duracion en la mitad de arriba y la de abajo.
"""
import argparse, datetime as dt, json, random, re, statistics as st
def rangos(a):
    o = sorted(range(len(a)), key=lambda i: a[i]); r = [0.0] * len(a); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and a[o[j + 1]] == a[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
def rho(x, y):
    x, y = rangos(x), rangos(y); mx, my = st.mean(x), st.mean(y)
    d = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** .5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / d if d else 0.0
def prueba(G, n=4000, semilla=1):
    """G: lista de (x, y) por creador. Devuelve rho medio ponderado y p."""
    rnd = random.Random(semilla); N = sum(len(x) for x, _ in G); f = lambda H: sum(rho(x, y) * len(x) for x, y in H) / N
    o = f(G); c = 0
    for _ in range(n): c += abs(f([(x, rnd.sample(y, len(y))) for x, y in G])) >= abs(o) - 1e-12
    return o, (c + 1) / (n + 1)
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("jsonl", nargs="+"); ap.add_argument("--creadores", required=True); ap.add_argument("--min-dias", type=int, default=3)
    ap.add_argument("--hoy", default=dt.date.today().isoformat()); ap.add_argument("--filtro", default="."); a = ap.parse_args(); S = {}
    for f in a.jsonl:
        for l in open(f, encoding="utf-8"):
            r = json.loads(l); S[r["id"]] = r
    hoy = dt.date.fromisoformat(a.hoy); D, C = [], []
    for u in a.creadores.split(","):
        R = [r for r in S.values() if r.get("uploader_id") == u and r.get("vistas_ficha") and r.get("duration") and (hoy - dt.date.fromisoformat(r["upload_date"])).days >= a.min_dias and re.search(a.filtro, r["title"], re.I)]
        if len(R) < 5: print(u, len(R), "pocos"); continue
        v = [r["vistas_ficha"] for r in R]; d = [r["duration"] for r in R]; c = [1000 * (r.get("compartidos") or 0) / r["vistas_ficha"] for r in R]; D.append((d, v)); C.append((c, v))
        o = sorted(R, key=lambda r: -r["vistas_ficha"]); h = len(o) // 2
        print(f"{u} n={len(R)} rho(duracion)={rho(d, v):+.2f} rho(compartidos/mil)={rho(c, v):+.2f} | duracion mediana: arriba {st.median(r['duration'] for r in o[:h]):.0f}s, abajo {st.median(r['duration'] for r in o[-h:]):.0f}s")
    if D:
        for n, G in (("duracion", D), ("compartidos/mil", C)): r, p = prueba(G); print(f"TOTAL {n}: rho {r:+.2f}, p={p:.4f}")
if __name__ == "__main__": main()
