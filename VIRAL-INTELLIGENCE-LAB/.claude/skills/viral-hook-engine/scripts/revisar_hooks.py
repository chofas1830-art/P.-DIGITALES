#!/usr/bin/env python3
"""Revisa hooks escritos: longitud hablable, relleno, concrecion, duplicados y cercania a titulos ajenos.

  revisar_hooks.py hooks.txt [--contra DATABASE_VIDEOS.csv]     (un hook por linea)

Es un filtro de higiene, no predice vistas.
"""
import argparse, csv, re, sys
RELLENO = r"^(hola|bienvenid|qu[eé] onda|en este video|hoy (te )?(voy|vamos|vengo)|sab[ií]as que|no vas a creer|incre[ií]ble pero)"
def pal(t): return re.findall(r"[a-záéíóúüñ0-9]+", t.lower())
def parecido(a, b):
    f = lambda t: {tuple(t[i:i + 3]) for i in range(len(t) - 2)}
    x, y = f(pal(a)), f(pal(b)); return len(x & y) / min(len(x), len(y)) if x and y else 0.0
def revisar(h, ppm=170):
    p, a = pal(h), []
    if len(p) / ppm * 60 > 5: a.append(f"largo: ~{len(p) / ppm * 60:.1f}s a {ppm} ppm (ideal <=5s)")
    if len(p) < 4: a.append("demasiado corto para plantear una anomalia")
    if re.search(RELLENO, h.strip().lower()): a.append("empieza con relleno")
    return a
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("hooks"); ap.add_argument("--contra"); a = ap.parse_args()
    H = [re.sub(r"^\s*(?:\d+[.)]|[-*])\s*", "", l).strip() for l in open(a.hooks, encoding="utf-8") if l.strip()]
    T = [r["titulo"] for r in csv.DictReader(open(a.contra, encoding="utf-8")) if r["titulo"]] if a.contra else []; mal = 0
    for i, h in enumerate(H):
        av = revisar(h) + [f"repite el hook {j + 1}" for j in range(i) if parecido(h, H[j]) >= .6]
        m = max(((parecido(h, t), t) for t in T), default=(0, ""))
        if m[0] >= .6: av.append(f"muy cercano a un titulo ajeno: {m[1]!r}")
        if av: mal += 1; print(f"{i + 1}. {h}\n     " + "; ".join(av))
    print(f"{len(H)} hooks, {mal} con avisos"); sys.exit(1 if mal else 0)
if __name__ == "__main__": main()
