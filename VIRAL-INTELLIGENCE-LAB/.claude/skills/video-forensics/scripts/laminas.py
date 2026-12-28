#!/usr/bin/env python3
"""Une los fotogramas publicos (0/25/50/75 %) de varios videos en laminas comparables.

  laminas.py --fotos carpeta --out lamina.jpg [--ancho 4] ID [ID ...]
"""
import argparse, pathlib
from PIL import Image, ImageDraw
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="+"); ap.add_argument("--fotos", required=True); ap.add_argument("--out", required=True); ap.add_argument("--ancho", type=int, default=4); ap.add_argument("--alto", type=int, default=300); a = ap.parse_args()
    W, H = round(a.alto * 9 / 16), a.alto; filas = -(-len(a.ids) // a.ancho); S = Image.new("RGB", (a.ancho * (4 * W + 10), filas * (H + 18)), "white"); D = ImageDraw.Draw(S)
    for k, v in enumerate(a.ids):
        x, y = (k % a.ancho) * (4 * W + 10), (k // a.ancho) * (H + 18); D.text((x + 2, y + 3), v, fill="black")
        for j, pc in enumerate(("0", "25", "50", "75")):
            p = pathlib.Path(a.fotos) / f"{v}_{pc}.jpg"
            if not p.exists(): continue
            im = Image.open(p).convert("RGB"); w, h = im.size
            if w > h: c = round(h * 9 / 16); im = im.crop(((w - c) // 2, 0, (w + c) // 2, h))
            S.paste(im.resize((W, H)), (x + j * W, y + 18))
    S.save(a.out, quality=82); print(a.out, S.size)
if __name__ == "__main__": main()
