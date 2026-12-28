#!/usr/bin/env python3
"""Dice en que fase de la sesion estamos y que toca. fase.py [--ahora 2026-12-28T18:31]"""
import argparse, datetime, zoneinfo
Z = zoneinfo.ZoneInfo("America/Mexico_City"); D = datetime.date(2026, 12, 28)
def fase(t):
    h = lambda a, b: datetime.datetime(D.year, D.month, D.day, a, b, tzinfo=Z)
    if t < h(13, 0): return "preparacion", 0
    if t < h(18, 30): return "investigacion", int((t - h(13, 0)).total_seconds() // 1200) + 1
    if t < h(19, 0): return "consolidacion (sin referencias nuevas)", 0
    return "cierre: entregar informe", 0
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument("--ahora"); a = ap.parse_args()
    t = datetime.datetime.fromisoformat(a.ahora).replace(tzinfo=Z) if a.ahora else datetime.datetime.now(Z); f, n = fase(t); print(t.strftime("%Y-%m-%d %H:%M CDMX"), "| fase:", f, f"| ciclo {n} de 17" if n else "")
