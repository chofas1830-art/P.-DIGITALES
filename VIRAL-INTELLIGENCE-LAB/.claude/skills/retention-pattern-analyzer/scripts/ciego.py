#!/usr/bin/env python3
"""Prepara historias para codificarlas a ciegas: barajadas, sin id, creador ni cifras.

  ciego.py --ids a,b,c --forense carpeta --salida ciego.txt --clave clave.json [--semilla 7]
La clave (letra -> id) va aparte: quien codifica no debe abrirla.
"""
import argparse, json, pathlib, random
def texto(palabras, cada=4):
    o, u = [], -99
    for t, w in palabras:
        if t - u >= cada: o.append(f"[{t:.0f}s]"); u = t
        o.append(w)
    return " ".join(o)
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", required=True); ap.add_argument("--forense", required=True); ap.add_argument("--salida", required=True); ap.add_argument("--clave", required=True); ap.add_argument("--semilla", type=int, default=7); a = ap.parse_args()
    ids = a.ids.split(","); random.Random(a.semilla).shuffle(ids); S, C = [], {}
    for n, i in enumerate(ids):
        r = json.loads((pathlib.Path(a.forense) / f"{i}.json").read_text(encoding="utf-8")); k = f"H{n + 1:02d}"; C[k] = i
        S.append(f"## {k} | duracion {r['video']['duracion_s']:.0f} s\n{texto(r['voz']['palabras'])}\n")
    pathlib.Path(a.salida).write_text("\n".join(S), encoding="utf-8"); pathlib.Path(a.clave).write_text(json.dumps(C, indent=1), encoding="utf-8"); print(len(ids), "historias")
if __name__ == "__main__": main()
