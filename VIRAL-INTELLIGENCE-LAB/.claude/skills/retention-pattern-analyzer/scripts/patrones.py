#!/usr/bin/env python3
"""Contrasta una hipotesis de titulo/gancho con datos, sin confundir correlacion con causa.

  patrones.py fichas.csv --y vistas --grupo creador --si "titulo~regex" [--perm 5000]
  patrones.py fichas.csv --y vistas --x edad_dias            correlacion de Spearman

Compara medianas (razon) y calcula p por permutacion. Si hay --grupo, permuta DENTRO de cada
creador, para no confundir "buen formato" con "canal grande".
"""
import argparse, csv, random, re, statistics, sys

def rangos(v):
    o = sorted(range(len(v)), key=v.__getitem__); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r

def spearman(x, y):
    a, b = rangos(x), rangos(y); ma, mb = statistics.mean(a), statistics.mean(b)
    d = (sum((i - ma) ** 2 for i in a) * sum((j - mb) ** 2 for j in b)) ** .5
    return sum((i - ma) * (j - mb) for i, j in zip(a, b)) / d if d else None

def contraste(filas, perm=5000, semilla=7):
    """filas: [(y, bool, grupo)] -> resumen. Estadistico: diferencia de rango medio."""
    y = [f[0] for f in filas]; s = [bool(f[1]) for f in filas]; r = rangos(y); n1 = sum(s); n0 = len(s) - n1
    if n1 < 3 or n0 < 3: return {"n_si": n1, "n_no": n0, "veredicto": "muestra insuficiente (minimo 3 por lado)"}
    est = lambda e: sum(a for a, b in zip(r, e) if b) / n1 - sum(a for a, b in zip(r, e) if not b) / n0
    obs = est(s); g = {}
    for i, f in enumerate(filas): g.setdefault(f[2], []).append(i)
    rnd = random.Random(semilla); c = 0
    for _ in range(perm):
        e = s[:]
        for idx in g.values():
            v = [s[i] for i in idx]; rnd.shuffle(v)
            for i, b in zip(idx, v): e[i] = b
        c += abs(est(e)) >= abs(obs) - 1e-9
    p = (c + 1) / (perm + 1); m1 = statistics.median(a for a, b in zip(y, s) if b); m0 = statistics.median(a for a, b in zip(y, s) if not b)
    v = "sin evidencia" if p > .1 else "indicio debil" if p > .05 else "asociacion (no causa)"
    return {"n_si": n1, "n_no": n0, "mediana_si": m1, "mediana_no": m0, "razon": round(m1 / m0, 2) if m0 else None, "p_permutacion": round(p, 4), "veredicto": v}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--y", default="vistas"); ap.add_argument("--x"); ap.add_argument("--si"); ap.add_argument("--grupo"); ap.add_argument("--filtro"); ap.add_argument("--perm", type=int, default=5000)
    a = ap.parse_args(); R = list(csv.DictReader(open(a.csv, encoding="utf-8")))
    if a.filtro: c, _, v = a.filtro.partition("="); R = [r for r in R if r[c] == v]
    R = [r for r in R if r[a.y]]
    if a.x:
        P = [(float(r[a.x]), float(r[a.y])) for r in R if r[a.x]]; print({"n": len(P), "spearman": round(spearman(*zip(*P)), 3) if len(P) > 3 else None}); return
    if not a.si: sys.exit("Indica --x o --si")
    c, _, rx = a.si.partition("~"); print(a.si, contraste([(float(r[a.y]), re.search(rx, r[c], re.I), r[a.grupo] if a.grupo else "") for r in R], a.perm))

if __name__ == "__main__": main()
