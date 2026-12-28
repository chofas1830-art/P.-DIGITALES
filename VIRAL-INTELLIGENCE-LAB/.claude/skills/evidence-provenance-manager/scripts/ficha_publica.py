#!/usr/bin/env python3
"""Ficha publica de Shorts: fecha, likes, comentarios, canal, descripcion y 4 fotogramas publicos.

  ficha_publica.py --out fichas.jsonl [--fotos carpeta] ID [ID ...]

Solo lee la pagina publica y las miniaturas. No reproduce ni descarga el video. Lo que no
aparece queda en null: nunca se rellena.
"""
import argparse, datetime, json, pathlib, re, sys, time, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36", "Accept-Language": "en-US,en;q=0.9"}
FOTOS = {"0": "frame0", "25": "oar1", "50": "oar2", "75": "oar3"}

def bajar(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read()

def nodos(x, k):
    if isinstance(x, dict):
        for a, b in x.items():
            if a == k: yield b
            yield from nodos(b, k)
    elif isinstance(x, list):
        for b in x: yield from nodos(b, k)

def entero(t):
    m = re.search(r"\d[\d,]*", t or ""); return int(m[0].replace(",", "")) if m else None

def leer(html):
    m = re.search(r"var ytInitialData\s*=\s*(\{.*?\});</script>", html, re.S); d = json.loads(m[1]) if m else {}
    lk = re.search(r'"([\d,]+) likes?"', html); f = next(nodos(d, "publishDate"), None)
    try: fecha = datetime.datetime.strptime(f["simpleText"], "%b %d, %Y").date().isoformat()
    except Exception: fecha = None
    com = None
    for b in nodos(d, "buttonViewModel"):
        if isinstance(b, dict) and re.search(r"comment", json.dumps(b.get("accessibilityText", "")), re.I):
            com = entero(b.get("accessibilityText")) if re.search(r"\d", b.get("accessibilityText", "")) else entero(b.get("title")); break
    h = re.search(r'"canonicalBaseUrl":"/(@[^"/]+)"', html)
    desc = next(nodos(d, "expandableVideoDescriptionBodyRenderer"), None) or {}
    txt = "".join(r.get("text", "") for r in next(nodos(desc, "runs"), []) or []) or next((c for c in nodos(desc, "content") if isinstance(c, str)), None)
    ia = bool(re.search(r"altered or synthetic|synthetic content|made with AI|AI-generated|significantly edited", html, re.I) and next(nodos(d, "howThisWasMadeSectionViewModel"), None))
    vistas = next((entero(v.get("accessibilityText")) for v in nodos(next(nodos(d, "viewCountFactoidRenderer"), {}), "factoidRenderer") if entero(v.get("accessibilityText") or "")), None)
    return {"upload_date": fecha, "like_count": entero(lk[1]) if lk else None, "comment_count": com, "uploader_id": h[1] if h else None,
            "vistas_ficha": vistas, "descripcion": (txt or "")[:600] or None, "aviso_contenido_sintetico": ia}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="+"); ap.add_argument("--out", required=True); ap.add_argument("--fotos"); ap.add_argument("--pausa", type=float, default=1.0)
    a = ap.parse_args(); malos = 0
    with open(a.out, "a", encoding="utf-8") as fh:
        for i, v in enumerate(a.ids):
            if i: time.sleep(a.pausa)
            u = f"https://www.youtube.com/shorts/{v}"; r = {"id": v, "url": u, "capturado_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
            try: r.update(leer(bajar(u).decode("utf-8", "replace")))
            except Exception as e: r["error"] = str(e)[:120]; malos += 1
            if a.fotos:
                p = pathlib.Path(a.fotos); p.mkdir(parents=True, exist_ok=True); r["fotos"] = []
                for pc, n in FOTOS.items():
                    try: (p / f"{v}_{pc}.jpg").write_bytes(bajar(f"https://i.ytimg.com/vi/{v}/{n}.jpg")); r["fotos"].append(pc)
                    except Exception: pass
            fh.write(json.dumps(r, ensure_ascii=False) + "\n"); print("|".join(str(r.get(k)) for k in ("id", "uploader_id", "upload_date", "like_count", "comment_count", "vistas_ficha", "aviso_contenido_sintetico", "fotos", "error")))
    sys.exit(1 if malos == len(a.ids) else 0)

if __name__ == "__main__": main()
