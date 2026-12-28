#!/usr/bin/env python3
"""Construye y valida DATABASE_VIDEOS.csv a partir de capturas crudas (JSONL).

  base.py construir --raw carpeta --muestra muestra.tsv --out DATABASE_VIDEOS.csv
  base.py validar DATABASE_VIDEOS.csv

Reglas: un ID aparece una vez; cada cifra viene de una captura con hora y URL; lo desconocido queda
vacio. Las metricas derivadas (tasas, vistas/dia) se calculan, no se estiman.
"""
import argparse, csv, datetime, glob, json, os, statistics, sys

COLS = ["id", "url", "creador", "plataforma", "territorio", "fecha_publicacion", "duracion_s", "vistas", "me_gusta", "comentarios",
        "compartidos", "seguidores", "titulo", "edad_dias", "vistas_por_dia", "tasa_me_gusta_pct", "comentarios_por_1000",
        "vistas_por_seguidor", "multiplo_canal", "nivel", "formato", "estructura", "veracidad", "observaciones", "fuente", "capturado_utc"]
NUM = ("vistas", "me_gusta", "comentarios", "compartidos", "seguidores", "duracion_s")

def subs(t):
    if not t: return None
    n = float(t.replace(",", "").split()[0].rstrip("KMB")); u = t.lower()
    return round(n * (1e6 if "million" in u or u.endswith("m") else 1e3 if "thousand" in u or u.endswith("k") else 1))

def nivel(v):
    """Niveles por vistas absolutas: util para describir la muestra, no para juzgar merito."""
    return "" if v is None else "alto" if v >= 1_000_000 else "medio" if v >= 50_000 else "bajo"

def construir(a):
    L, F, seg = {}, {}, {}
    for p in sorted(glob.glob(os.path.join(a.raw, "*.jsonl"))):
        for l in open(p, encoding="utf-8"):
            d = json.loads(l)
            if d.get("error") or not d.get("id"): continue
            if "like_count" in d and "vistas_ficha" in d:
                F[d["id"]] = d
                if d.get("plataforma") == "TikTok": L.setdefault(d["id"], []).append(d)
            else:
                L.setdefault(d["id"], []).append(d)
                if d.get("subs_texto") and "/@" in d.get("fuente", ""): seg[d["fuente"].split("/")[3].lower()] = subs(d["subs_texto"])
    notas = {}
    if a.notas and os.path.exists(a.notas):
        for r in csv.DictReader(open(a.notas, encoding="utf-8"), delimiter="\t"): notas[r["id"]] = r
    filas = []
    for l in open(a.muestra, encoding="utf-8"):
        if not l.strip(): continue
        i, terr = l.split("\t")[:2]; terr = terr.strip(); f = F.get(i, {}); ls = L.get(i, []); n = notas.get(i, {})
        v = f.get("vistas_ficha") or next((x["view_count"] for x in ls if x.get("view_count")), None)
        cap = f.get("capturado_utc") or (ls[0]["capturado_utc"] if ls else ""); fp = f.get("upload_date")
        edad = max(1, (datetime.date.fromisoformat(cap[:10]) - datetime.date.fromisoformat(fp)).days) if fp and cap else None
        s = seg.get((f.get("uploader_id") or "").lower()); lk, co = f.get("like_count"), f.get("comment_count")
        canal = next((x for x in ls if "/@" in x.get("fuente", "")), {})
        tt = f.get("plataforma") == "TikTok"
        if tt: canal = f
        filas.append({"id": i, "url": f["url"] if tt else f"https://www.youtube.com/shorts/{i}", "creador": f.get("uploader_id") or "", "plataforma": "TikTok" if tt else "YouTube Shorts",
            "territorio": terr, "fecha_publicacion": fp or "", "duracion_s": next((x["duration"] for x in ls if x.get("duration")), ""), "vistas": v, "me_gusta": lk,
            "comentarios": co, "compartidos": f.get("compartidos") if tt else "", "seguidores": s, "titulo": next((x["title"] for x in ls if x.get("title")), ""), "edad_dias": edad,
            "vistas_por_dia": round(v / edad) if v and edad else None, "tasa_me_gusta_pct": round(100 * lk / v, 2) if v and lk is not None else None,
            "comentarios_por_1000": round(1000 * co / v, 2) if v and co is not None else None, "vistas_por_seguidor": round(v / s, 1) if v and s else None,
            "multiplo_canal": canal.get("multiplo"), "nivel": nivel(v), "formato": n.get("formato", ""), "estructura": n.get("estructura", ""),
            "veracidad": n.get("veracidad", ""), "observaciones": n.get("observaciones", ""), "fuente": f.get("url") or (ls[0]["fuente"] if ls else ""), "capturado_utc": cap})
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(filas)
    print(f"{len(filas)} filas -> {a.out}"); return validar(a.out)

def validar(ruta):
    R = list(csv.DictReader(open(ruta, encoding="utf-8"))); E = []
    vistos = set()
    for k, r in enumerate(R, 2):
        if r["id"] in vistos: E.append(f"linea {k}: duplicado {r['id']}")
        vistos.add(r["id"])
        for c in NUM:
            if r[c] and not r[c].replace(".", "", 1).isdigit(): E.append(f"linea {k}: {c} no numerico: {r[c]!r}")
        if any(r[c] for c in NUM) and not (r["fuente"] and r["capturado_utc"]): E.append(f"linea {k}: cifras sin fuente u hora de captura")
        if r["vistas"] and r["me_gusta"] and float(r["me_gusta"]) > float(r["vistas"]): E.append(f"linea {k}: mas me gusta que vistas")
        if r["me_gusta"] and r["vistas"] and r["tasa_me_gusta_pct"] and abs(100 * float(r["me_gusta"]) / float(r["vistas"]) - float(r["tasa_me_gusta_pct"])) > .02: E.append(f"linea {k}: tasa mal calculada")
    por = {}
    for r in R: por[r["nivel"] or "sin dato"] = por.get(r["nivel"] or "sin dato", 0) + 1
    print("niveles:", por, "| errores:", len(E)); [print("  -", e) for e in E]
    return 1 if E else 0

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest="c", required=True)
    c = sp.add_parser("construir"); c.add_argument("--raw", required=True); c.add_argument("--muestra", required=True); c.add_argument("--notas"); c.add_argument("--out", required=True)
    v = sp.add_parser("validar"); v.add_argument("csv"); a = ap.parse_args()
    sys.exit(construir(a) if a.c == "construir" else validar(a.csv))

if __name__ == "__main__": main()
