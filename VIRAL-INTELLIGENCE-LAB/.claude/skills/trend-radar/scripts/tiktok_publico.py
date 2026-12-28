#!/usr/bin/env python3
"""Lee perfiles o videos publicos de TikTok con yt-dlp, sin cuenta. Incluye compartidos y guardados.

  tiktok_publico.py --out raw/tt.jsonl [--max 60] @usuario https://www.tiktok.com/@u/video/123 ...

Requiere yt-dlp en el mismo Python (o --ytdlp ruta). Una peticion a la vez; si un perfil falla, lo dice y sigue.
"""
import argparse, datetime, json, statistics, subprocess, sys, time

def normalizar(d, mediana=None, ahora=None):
    v = d.get("view_count"); t = d.get("timestamp")
    return {"id": str(d["id"]), "plataforma": "TikTok", "uploader_id": "@" + (d.get("uploader") or "").lstrip("@"), "title": (d.get("description") or d.get("title") or "")[:200],
        "duration": d.get("duration"), "vistas_ficha": v, "like_count": d.get("like_count"), "comment_count": d.get("comment_count"), "compartidos": d.get("repost_count"),
        "guardados": d.get("save_count"), "upload_date": datetime.datetime.fromtimestamp(t, datetime.timezone.utc).date().isoformat() if t else None, "timestamp": t,
        "multiplo": round(v / mediana, 2) if v and mediana else None, "mediana_listado": mediana,
        "url": f"https://www.tiktok.com/@{(d.get('uploader') or '').lstrip('@')}/video/{d['id']}", "capturado_utc": ahora or datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True); ap.add_argument("--max", type=int, default=60); ap.add_argument("--ytdlp", default=None); ap.add_argument("objetivos", nargs="+")
    a = ap.parse_args(); base = [a.ytdlp] if a.ytdlp else [sys.executable, "-m", "yt_dlp"]
    for o in a.objetivos:
        url = o if o.startswith("http") else f"https://www.tiktok.com/{o}"
        try: p = subprocess.run(base + ["--no-warnings", "--skip-download", "--flat-playlist", "--playlist-end", str(a.max), "-j", url], capture_output=True, text=True, timeout=45)
        except subprocess.TimeoutExpired: print(f"## {o}: sin respuesta en 45 s"); continue
        R = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
        if not R: print(f"## {o}: sin datos | {p.stderr.strip()[-140:]}"); continue
        V = [r["view_count"] for r in R if r.get("view_count")]; m = statistics.median(V) if len(V) >= 5 else None
        N = [normalizar(r, m) for r in R]
        with open(a.out, "a", encoding="utf-8") as f: f.writelines(json.dumps(n, ensure_ascii=False) + "\n" for n in N)
        print(f"## {o}: n={len(N)} mediana={m} max={max(V, default=None)}")
        for n in sorted(N, key=lambda n: -(n["vistas_ficha"] or 0))[:6]: print("|".join(str(n[k]) for k in ("id", "upload_date", "duration", "vistas_ficha", "like_count", "comment_count", "compartidos", "guardados", "multiplo")), n["title"][:70].replace("\n", " "))
        time.sleep(1.5)

if __name__ == "__main__": main()
