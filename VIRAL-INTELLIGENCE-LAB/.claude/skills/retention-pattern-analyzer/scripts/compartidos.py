#!/usr/bin/env python3
"""Compartidos, guardados y comentarios por 1,000 vistas, por cuenta de TikTok.

  compartidos.py raw/a.jsonl [raw/b.jsonl ...] [--min-vistas 1000] [--grupos "LO=@a,@b;PF=@c"]

Compara medianas por cuenta (cada cuenta pesa igual, para que una enorme no decida todo).
"""
import argparse, collections, json, statistics as st
def tasas(R, minimo=1000):
    V = [r for r in R if (r.get("vistas_ficha") or 0) >= minimo and r.get("compartidos") is not None]
    if len(V) < 5: return None
    f = lambda k: round(st.median(1000 * (r.get(k) or 0) / r["vistas_ficha"] for r in V), 2)
    return {"n": len(V), "mediana_vistas": st.median(r["vistas_ficha"] for r in V), "compartidos": f("compartidos"), "guardados": f("guardados"), "comentarios": f("comment_count"), "me_gusta": f("like_count")}
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("raw", nargs="+"); ap.add_argument("--min-vistas", type=int, default=1000); ap.add_argument("--grupos", default=""); a = ap.parse_args()
    U = {}
    for p in a.raw:
        for l in open(p, encoding="utf-8"):
            d = json.loads(l)
            if d.get("plataforma") == "TikTok": U[d["id"]] = d
    G = collections.defaultdict(list); [G[d["uploader_id"]].append(d) for d in U.values()]
    T = {c: t for c, R in G.items() if (t := tasas(R, a.min_vistas))}
    for c, t in sorted(T.items(), key=lambda x: -x[1]["compartidos"]): print(f"{c:30}", t)
    for g in filter(None, a.grupos.split(";")):
        n, cs = g.split("="); v = [T[c]["compartidos"] for c in cs.split(",") if c in T]
        print(f"GRUPO {n}: {len(v)} cuentas utiles, mediana de compartidos por 1,000 =", round(st.median(v), 2) if v else "sin datos")
if __name__ == "__main__": main()
