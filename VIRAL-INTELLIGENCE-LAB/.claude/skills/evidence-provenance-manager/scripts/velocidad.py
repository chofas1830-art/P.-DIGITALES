#!/usr/bin/env python3
"""Velocidad real: vistas por hora entre dos capturas del mismo video.

  velocidad.py --raw research/database/raw [--min-horas 0.25] [--csv salida.csv]

Usa solo fichas con cifras exactas. Compara la primera y la ultima captura de cada ID. YouTube
actualiza el contador por lotes: con menos de 1 hora entre capturas, un 0 no significa parado.
"""
import argparse, csv, datetime, glob, json, os
def velocidades(filas, min_h=.25):
    S = {}
    for d in filas:
        if d.get("vistas_ficha") and d.get("capturado_utc"): S.setdefault(d["id"], []).append((datetime.datetime.fromisoformat(d["capturado_utc"]), d["vistas_ficha"], d))
    out = []
    for i, c in S.items():
        c.sort(key=lambda x: x[0]); h = (c[-1][0] - c[0][0]).total_seconds() / 3600
        if h < min_h: continue
        dv = c[-1][1] - c[0][1]; out.append({"id": i, "creador": c[-1][2].get("uploader_id"), "publicado": c[-1][2].get("upload_date"), "vistas": c[-1][1], "horas": round(h, 2), "vistas_nuevas": dv, "vistas_por_hora": round(dv / h), "crecimiento_pct_hora": round(100 * dv / c[0][1] / h, 3), "capturas": len(c)})
    return sorted(out, key=lambda r: -r["vistas_por_hora"])
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--raw", required=True); ap.add_argument("--min-horas", type=float, default=.25); ap.add_argument("--csv"); a = ap.parse_args()
    F = [json.loads(l) for p in glob.glob(os.path.join(a.raw, "*.jsonl")) for l in open(p, encoding="utf-8") if '"vistas_ficha"' in l]
    R = velocidades(F, a.min_horas)
    for r in R: print(f"{r['vistas_por_hora']:>9,}/h  {r['crecimiento_pct_hora']:>7}%/h  {r['vistas']:>12,}  {r['publicado']}  {r['id']}  {r['creador']}  ({r['horas']} h)")
    if a.csv and R:
        with open(a.csv, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, R[0].keys()); w.writeheader(); w.writerows(R)
if __name__ == "__main__": main()
