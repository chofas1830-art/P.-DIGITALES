#!/usr/bin/env python3
"""Copia analisis forenses sin la transcripcion completa (contenido ajeno). publicar_metricas.py origen destino"""
import json, pathlib, sys
def limpiar(r):
    r = json.loads(json.dumps(r))
    for k in ("texto", "palabras", "texto_0_5s", "texto_0_3s"): (r.get("voz") or {}).pop(k, None)
    return r
if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    o, d = map(pathlib.Path, sys.argv[1:]); d.mkdir(parents=True, exist_ok=True)
    for f in sorted(o.glob("*.json")): (d / f.name).write_text(json.dumps(limpiar(json.loads(f.read_text("utf-8"))), ensure_ascii=False), encoding="utf-8"); print(f.stem)
