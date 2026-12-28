#!/usr/bin/env python3
"""Compara un texto propio con referencias y avisa si comparte secuencias largas de palabras.

  originalidad.py propio.md --contra ref1.txt DATABASE_VIDEOS.csv ... [--n 5]

Detecta copia literal, no copia de premisa: esa revision es humana. Salida 1 si hay coincidencias.
"""
import argparse, re, sys
def ng(t, n): w = re.findall(r"[a-záéíóúüñ0-9]+", t.lower()); return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("propio"); ap.add_argument("--contra", nargs="+", required=True); ap.add_argument("--n", type=int, default=5); a = ap.parse_args()
    p = ng(open(a.propio, encoding="utf-8").read(), a.n); mal = 0
    for r in a.contra:
        c = sorted(p & ng(open(r, encoding="utf-8").read(), a.n)); mal += len(c); print(f"{r}: {len(c)} coincidencias de {a.n} palabras"); [print("   -", x) for x in c[:10]]
    sys.exit(1 if mal else 0)
if __name__ == "__main__": main()
