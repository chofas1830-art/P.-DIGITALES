#!/usr/bin/env python3
"""Radar de tendencias en YouTube con datos publicos (sin cookies ni login).

  radar.py canal @handle [@handle2 ...] [-n 60]      Shorts de cada canal
  radar.py buscar "consulta" ["consulta 2"] [-n 20]  busqueda
  radar.py ficha ID [ID ...]                         fecha, likes, comentarios, seguidores

Escribe JSONL con la hora de captura en --out. Si YouTube pide verificacion anti-bot,
registra el fallo y sigue: nunca intenta saltarse el control.
"""
import argparse, datetime, json, statistics, sys, time

CAMPOS = ("id", "title", "channel", "uploader_id", "upload_date", "duration", "view_count",
          "like_count", "comment_count", "channel_follower_count", "language")

def ahora():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

def fila(e, fuente):
    d = {k: e.get(k) for k in CAMPOS}
    d["capturado_utc"], d["fuente"] = ahora(), fuente
    return d

def atipicos(filas):
    """Anade 'multiplo': vistas / mediana de vistas del mismo listado (None si faltan datos)."""
    v = [f["view_count"] for f in filas if f.get("view_count")]
    med = statistics.median(v) if len(v) >= 5 else None
    for f in filas:
        f["mediana_listado"] = med
        f["multiplo"] = round(f["view_count"] / med, 2) if med and f.get("view_count") else None
    return filas

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modo", choices=["canal", "buscar", "ficha"])
    ap.add_argument("objetivos", nargs="+")
    ap.add_argument("-n", type=int, default=30)
    ap.add_argument("--pausa", type=float, default=2.0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    import yt_dlp
    base = {"quiet": True, "no_warnings": True, "skip_download": True, "extractor_retries": 0,
            "retries": 1, "js_runtimes": {"node": {}}, "socket_timeout": 20}
    fallos = 0
    with open(a.out, "a", encoding="utf-8") as fh:
        for i, o in enumerate(a.objetivos):
            if i: time.sleep(a.pausa)
            if a.modo == "ficha":
                url, opts = f"https://www.youtube.com/watch?v={o}", base
            else:
                url = f"https://www.youtube.com/{o}/shorts" if a.modo == "canal" else f"ytsearch{a.n}:{o}"
                opts = {**base, "extract_flat": True, "playlistend": a.n}
            try:
                with yt_dlp.YoutubeDL(opts) as y:
                    r = y.extract_info(url, download=False)
            except Exception as e:
                fallos += 1
                motivo = "ANTI_BOT" if "not a bot" in str(e) else str(e)[:140]
                fh.write(json.dumps({"error": motivo, "objetivo": o, "capturado_utc": ahora()}) + "\n")
                print(f"FALLO {o}: {motivo}", file=sys.stderr)
                continue
            if a.modo == "ficha":
                filas = [fila(r, url)]
            else:
                filas = [fila(e, url) for e in r.get("entries", []) if e]
                for f in filas:
                    f["channel"] = f["channel"] or r.get("channel")
                    f["uploader_id"] = f["uploader_id"] or r.get("uploader_id")
                    f["channel_follower_count"] = f["channel_follower_count"] or r.get("channel_follower_count")
                if a.modo == "canal": atipicos(filas)
            for f in filas:
                fh.write(json.dumps(f, ensure_ascii=False) + "\n")
                print("|".join(str(f.get(k)) for k in ("id", "uploader_id", "channel_follower_count",
                      "upload_date", "duration", "view_count", "multiplo", "like_count", "comment_count", "title")))
    sys.exit(1 if fallos == len(a.objetivos) else 0)

if __name__ == "__main__":
    main()
