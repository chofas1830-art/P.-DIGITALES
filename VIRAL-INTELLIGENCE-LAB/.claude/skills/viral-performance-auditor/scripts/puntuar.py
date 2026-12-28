#!/usr/bin/env python3
"""Suma la rubrica de 100 puntos y comprueba si se relaciona con el resultado real.

  puntuar.py puntuaciones.csv [--resultado vistas]

CSV: nombre + las nueve columnas de la rubrica. Con --resultado calcula Spearman entre puntaje y
resultado: si es cercano a 0 o negativo, la rubrica NO sirve para predecir y hay que decirlo.
"""
import argparse, csv, pathlib, sys
MAX = {"gancho": 20, "curiosidad": 15, "escalada": 15, "claridad": 10, "novedad_visual": 10, "emocion_compartir": 10, "comentarios": 5, "replicacion": 10, "viabilidad": 5}
def total(r):
    s = 0
    for c, m in MAX.items():
        v = float(r[c])
        if not 0 <= v <= m: raise ValueError(f"{r.get('nombre')}: {c}={v} fuera de 0-{m}")
        s += v
    return s
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("csv"); ap.add_argument("--resultado"); a = ap.parse_args()
    R = [(total(r), r) for r in csv.DictReader(open(a.csv, encoding="utf-8"))]
    for t, r in sorted(R, key=lambda x: -x[0]): print(f"{t:5.0f}  {r['nombre']}" + (f"  ({a.resultado}={r[a.resultado]})" if a.resultado else ""))
    if a.resultado:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "retention-pattern-analyzer/scripts")); from patrones import spearman
        P = [(t, float(r[a.resultado])) for t, r in R if r[a.resultado]]; print("n =", len(P), "Spearman puntaje-resultado =", round(spearman(*zip(*P)), 3) if len(P) > 3 else "muestra insuficiente")
if __name__ == "__main__":
    assert sum(MAX.values()) == 100; main()
