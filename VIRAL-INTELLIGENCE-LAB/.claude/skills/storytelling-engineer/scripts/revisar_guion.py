#!/usr/bin/env python3
"""Revisa un guion en Markdown con lineas '[inicio-fin] TIPO: texto' (segundos).

  revisar_guion.py guion.md [--ppm-max 210]

Tipos: VOZ, VISUAL, SFX, TEXTO. Comprueba que la voz quepa en su tiempo, que no haya huecos ni
solapes de voz, que el gancho llegue antes de 1.5 s y que haya un cambio de estado cada <=8 s.
"""
import argparse, re, sys
L = re.compile(r"^\W*\[(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)\]\s*(VOZ|VISUAL|SFX|TEXTO)\s*:\s*(.+)$", re.M)
def analizar(t, ppm_max=210):
    F = [(float(a), float(b), k, x.strip()) for a, b, k, x in L.findall(t)]; E = []
    if not F: return None, ["no hay lineas con formato [inicio-fin] TIPO: texto"]
    V = sorted(f for f in F if f[2] == "VOZ"); I = sorted(f for f in F if f[2] == "VISUAL"); dur = max(f[1] for f in F); n = 0
    for a, b, k, x in F:
        if b <= a: E.append(f"[{a}-{b}] tiempo invertido")
    for a, b, _, x in V:
        w = len(re.findall(r"\w+", x)); n += w
        if b > a and w / (b - a) * 60 > ppm_max: E.append(f"[{a:g}-{b:g}] voz a {w / (b - a) * 60:.0f} ppm: no cabe")
    for p, q in zip(V, V[1:]):
        if q[0] < p[1] - .01: E.append(f"voz solapada en {q[0]:g}s")
        if q[0] - p[1] > 4: E.append(f"hueco de voz de {q[0] - p[1]:.1f}s en {p[1]:g}s (justificalo con accion visual)")
    if V and V[0][0] > 1.5: E.append("la voz entra despues de 1.5 s")
    if not I or I[0][0] > .1: E.append("falta VISUAL desde 0 s")
    for a, b, _, _ in I:
        if b - a > 8: E.append(f"[{a:g}-{b:g}] mas de 8 s sin cambio visual")
    return {"duracion_s": dur, "palabras_voz": n, "ppm_global": round(n / dur * 60) if dur else None, "bloques_visuales": len(I)}, E
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("guion"); ap.add_argument("--ppm-max", type=int, default=210); a = ap.parse_args(); mal = 0
    t = open(a.guion, encoding="utf-8").read(); partes = re.split(r"(?m)^## ", t); partes = [p for p in partes if L.search(p)] or [t]
    for p in partes:
        r, e = analizar(p, a.ppm_max); mal += bool(e); print(p.splitlines()[0][:70] if p.strip() else "?", r); [print("   -", x) for x in e]
    sys.exit(1 if mal else 0)
if __name__ == "__main__": main()
