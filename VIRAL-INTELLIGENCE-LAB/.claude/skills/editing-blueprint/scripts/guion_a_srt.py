#!/usr/bin/env python3
"""Convierte las lineas VOZ de un guion en subtitulos .srt por grupos cortos y un plan de cortes CSV.

  guion_a_srt.py guion.md --titulo "texto del encabezado ##" --out carpeta [--palabras 4]

El reparto dentro de cada bloque es proporcional a los caracteres: ajustalo a la voz final.
"""
import argparse, csv, pathlib, re, sys
L = re.compile(r"^\W*\[(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)\]\s*(VOZ|VISUAL|SFX|TEXTO)\s*:\s*(.+)$", re.M)
def ts(s): ms = round(s * 1000); return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
def srt(F, n=4):
    o, k = [], 1
    for a, b, t, x in F:
        if t != "VOZ": continue
        w = x.split(); G = [" ".join(w[i:i + n]) for i in range(0, len(w), n)]; tot = sum(map(len, G)); c = a
        for g in G:
            d = (b - a) * len(g) / tot; o.append(f"{k}\n{ts(c)} --> {ts(c + d)}\n{g}\n"); c += d; k += 1
    return "\n".join(o)
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("guion"); ap.add_argument("--titulo"); ap.add_argument("--out", required=True); ap.add_argument("--palabras", type=int, default=4); a = ap.parse_args()
    P = [p for p in re.split(r"(?m)^## ", open(a.guion, encoding="utf-8").read()) if L.search(p) and (not a.titulo or a.titulo.lower() in p.splitlines()[0].lower())]
    if not P: sys.exit("No encontre ese guion")
    F = [(float(x), float(y), k, t) for x, y, k, t in L.findall(P[0])]; o = pathlib.Path(a.out); o.mkdir(parents=True, exist_ok=True)
    (o / "subtitulos.srt").write_text(srt(F, a.palabras), encoding="utf-8")
    with open(o / "plan_de_cortes.csv", "w", newline="", encoding="utf-8") as fh: w = csv.writer(fh); w.writerow(["inicio_s", "fin_s", "capa", "contenido"]); w.writerows(sorted(F))
    print("ok ->", o)
if __name__ == "__main__": main()
