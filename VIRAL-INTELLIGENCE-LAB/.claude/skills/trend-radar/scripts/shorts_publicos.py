#!/usr/bin/env python3
"""Lee Shorts con sus vistas visibles desde paginas publicas de YouTube.

  shorts_publicos.py --out f.jsonl canal:@handle "buscar:mi consulta" hashtag:enmipueblo

Las vistas son las que muestra YouTube, REDONDEADAS ("1.2M"); se guardan como texto y como numero.
"""
import argparse, datetime, json, re, statistics, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}

def numero(t):
    """'1.2M views' -> 1200000; '953 views' -> 953; sin numero -> None"""
    m = re.search(r"([\d.,]+)\s*(K|M|B|thousand|million|billion)?\b", t or "", re.I)
    if not m or not re.search(r"\d", m[1]): return None
    mult = {"k": 1e3, "t": 1e3, "m": 1e6, "b": 1e9}.get((m[2] or " ")[0].lower(), 1)
    return round(float(m[1].replace(",", "")) * mult)

def url_de(obj):
    tipo, _, v = obj.partition(":")
    q = urllib.parse.quote_plus(v)
    return {"canal": f"https://www.youtube.com/{v}/shorts", "hashtag": f"https://www.youtube.com/hashtag/{q}/shorts",
            "buscar": f"https://www.youtube.com/results?search_query={q}&sp=EgIQCQ%253D%253D"}[tipo]

def nodos(x, clave):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == clave: yield v
            yield from nodos(v, clave)
    elif isinstance(x, list):
        for v in x: yield from nodos(v, clave)

def extraer(html):
    m = re.search(r"var ytInitialData\s*=\s*(\{.*?\});</script>", html, re.S)
    if not m: return None, []
    d = json.loads(m[1]); subs = re.search(r'"([\d.,]+(?:[KMB]| thousand| million)?) subscribers?\b', html)
    out, vistos = [], set()
    for s in nodos(d, "shortsLockupViewModel"):
        vid = next((r.get("videoId") for r in nodos(s, "reelWatchEndpoint")), None)
        if not vid or vid in vistos: continue
        vistos.add(vid); o = s.get("overlayMetadata", {})
        acc = s.get("accessibilityText") or ""   # "Titulo, 2.1 million views - play Short"
        m2 = re.search(r"^(.*), ([\d.,]+(?: thousand| million| billion)? views?)\b", acc, re.S)
        vt = o.get("secondaryText", {}).get("content") or (m2[2] if m2 else None)
        out.append({"id": vid, "title": o.get("primaryText", {}).get("content") or (m2[1] if m2 else acc), "vistas_texto": vt, "view_count": numero(vt)})
    return (subs[1] if subs else None), out

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("objetivos", nargs="+"); ap.add_argument("--out", required=True); ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    with open(a.out, "a", encoding="utf-8") as fh:
        for i, o in enumerate(a.objetivos):
            if i: time.sleep(1.5)
            u = url_de(o); t = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
            try:
                html = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read().decode("utf-8", "replace")
                subs, fs = extraer(html)
            except Exception as e:
                print(f"FALLO {o}: {str(e)[:120]}"); fh.write(json.dumps({"error": str(e)[:120], "objetivo": o, "capturado_utc": t}) + "\n"); continue
            v = [f["view_count"] for f in fs if f["view_count"]]; med = statistics.median(v) if len(v) >= 5 else None
            print(f"\n## {o} subs={subs} n={len(fs)} mediana={med} max={max(v, default=None)}")
            for n, f in enumerate(fs):
                f.update(posicion=n, subs_texto=subs if o.startswith("canal") else None, mediana_listado=med,
                         multiplo=round(f["view_count"] / med, 2) if med and f["view_count"] else None, capturado_utc=t, fuente=u)
                fh.write(json.dumps(f, ensure_ascii=False) + "\n")
            for f in sorted(fs, key=lambda f: -(f["view_count"] or 0))[:a.top]:
                print(f"{f['posicion']:>3} {f['id']} {f['vistas_texto']} x{f['multiplo']} {(f['title'] or '')[:90]}")

if __name__ == "__main__":
    main()
