#!/usr/bin/env python3
"""Analisis forense de un video corto local.

  forense.py video.mp4 --id ID --out carpeta [--modelo small] [--sin-voz]

Mide: cortes, duracion de plano, movimiento por segundo, sonoridad, silencios, transcripcion con
tiempos, palabras por minuto y laminas de fotogramas. Todo es medicion sobre el archivo; la
interpretacion se escribe aparte. Limite: 'cortes' detecta cambios bruscos de imagen; las camaras
en movimiento continuo pueden dar pocos cortes aunque el video se sienta rapido.
"""
import argparse, json, os, pathlib, subprocess, sys, tempfile
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")  # descarga estandar: el host xet suele estar bloqueado
import cv2, numpy as np

def video(ruta, umbral=0.45, min_plano=0.25):
    cap = cv2.VideoCapture(str(ruta)); fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    paso = max(1, round(fps / 12)); prev_h = prev_g = None; i = 0; cortes, mov = [], []
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % paso == 0:
            t = i / fps; p = cv2.resize(f, (90, 160)); hsv = cv2.cvtColor(p, cv2.COLOR_BGR2HSV)
            h = cv2.calcHist([hsv], [0, 1, 2], None, [8, 8, 8], [0, 180, 0, 256, 0, 256]); cv2.normalize(h, h, 1, 0, cv2.NORM_L1)
            g = cv2.cvtColor(p, cv2.COLOR_BGR2GRAY).astype(np.float32)
            if prev_h is not None:
                dh = cv2.compareHist(prev_h, h, cv2.HISTCMP_BHATTACHARYYA); dg = float(np.abs(g - prev_g).mean())
                mov.append((t, dg))
                if (dh > umbral or dg > 45) and (not cortes or t - cortes[-1] >= min_plano): cortes.append(round(t, 2))
            prev_h, prev_g = h, g
        i += 1
    cap.release(); dur = i / fps
    pts = [0.0] + cortes + [dur]; planos = np.diff(pts)
    seg = [round(float(np.mean([m for t, m in mov if s <= t < s + 1] or [0])), 1) for s in range(int(np.ceil(dur)))]
    return {"duracion_s": round(dur, 2), "fps": round(fps, 2), "cortes_s": cortes, "n_cortes": len(cortes),
            "cortes_por_min": round(len(cortes) / dur * 60, 1) if dur else None,
            "plano_mediano_s": round(float(np.median(planos)), 2), "plano_max_s": round(float(planos.max()), 2),
            "cortes_primeros_3s": sum(c <= 3 for c in cortes), "movimiento_por_segundo": seg}

def muestras(wav):
    """PCM mono 16 kHz -> float32. Se pasa asi a Whisper para no depender de la version de PyAV."""
    return np.frombuffer(pathlib.Path(wav).read_bytes()[44:], np.int16).astype(np.float32) / 32768

def audio(ruta, wav):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ruta), "-vn", "-ac", "1", "-ar", "16000", "-fflags", "+bitexact", "-map_metadata", "-1", str(wav)], capture_output=True)
    if r.returncode or not pathlib.Path(wav).exists(): return None
    x = muestras(wav)
    if not len(x): return None
    n = 1600; m = len(x) // n; rms = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12); db = 20 * np.log10(rms)
    sil, ini = [], None
    for k, d in enumerate(list(db) + [0]):
        if d < -40 and ini is None: ini = k
        elif d >= -40 and ini is not None:
            if k - ini >= 3: sil.append([round(ini / 10, 1), round(k / 10, 1)])
            ini = None
    return {"db_por_segundo": [round(float(db[s:s + 10].mean()), 1) for s in range(0, m, 10)],
            "db_medio": round(float(db.mean()), 1), "rango_db_p10_p90": round(float(np.percentile(db, 90) - np.percentile(db, 10)), 1),
            "silencios_s": sil}

def voz(wav, modelo):
    from faster_whisper import WhisperModel
    segs, info = WhisperModel(modelo, device="cpu", compute_type="int8", cpu_threads=2).transcribe(muestras(wav), word_timestamps=True, vad_filter=True)
    ps = [(w.start, w.end, w.word.strip()) for s in segs for w in (s.words or [])]
    if not ps: return {"idioma": info.language, "n_palabras": 0, "texto": ""}
    hab = ps[-1][1] - ps[0][0]; pausas = [round(b[0] - a[1], 2) for a, b in zip(ps, ps[1:])]
    hasta = lambda t: " ".join(w for a, _, w in ps if a < t)
    return {"idioma": info.language, "prob_idioma": round(info.language_probability, 2), "n_palabras": len(ps),
            "ppm": round(len(ps) / hab * 60) if hab > 0 else None, "inicio_voz_s": round(ps[0][0], 2), "fin_voz_s": round(ps[-1][1], 2),
            "pausas_mayores_0_4s": sum(p > .4 for p in pausas), "texto_0_3s": hasta(3), "texto_0_5s": hasta(5),
            "texto": " ".join(w for *_, w in ps), "palabras": [[round(a, 2), w] for a, _, w in ps]}

def lamina(ruta, tiempos, salida, cols):
    cap = cv2.VideoCapture(str(ruta)); fr = []
    for t in tiempos:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
        if not ok: continue
        f = cv2.resize(f, (int(320 * f.shape[1] / f.shape[0]), 320)); cv2.rectangle(f, (0, 0), (62, 20), (0, 0, 0), -1)
        cv2.putText(f, f"{t:.1f}s", (3, 15), cv2.FONT_HERSHEY_SIMPLEX, .5, (255, 255, 255), 1); fr.append(f)
    cap.release()
    if not fr: return
    while len(fr) % cols: fr.append(np.zeros_like(fr[0]))
    cv2.imwrite(str(salida), np.vstack([np.hstack(fr[i:i + cols]) for i in range(0, len(fr), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 80])

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("--id", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--modelo", default="small"); ap.add_argument("--sin-voz", action="store_true"); ap.add_argument("--laminas", help="carpeta para laminas (temporal)")
    a = ap.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    r = {"id": a.id, "video": video(a.video)}
    if not r["video"]["duracion_s"]: sys.exit("No se pudo leer ningun fotograma")
    with tempfile.TemporaryDirectory() as td:
        w = pathlib.Path(td) / "a.wav"; r["audio"] = audio(a.video, w)
        r["voz"] = None if a.sin_voz or r["audio"] is None else voz(w, a.modelo)
    (out / f"{a.id}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=lambda o: o.item()), encoding="utf-8")
    if a.laminas:
        L = pathlib.Path(a.laminas); L.mkdir(parents=True, exist_ok=True); d = r["video"]["duracion_s"]
        lamina(a.video, [0, .5, 1, 1.5, 2, 2.5, 3, 4, 5, 6] + list(np.linspace(7, max(7.1, d - .3), 14)), L / f"{a.id}.jpg", 8)
    v, z = r["video"], r["voz"] or {}
    print(f"{a.id} {v['duracion_s']}s cortes/min={v['cortes_por_min']} c3s={v['cortes_primeros_3s']} ppm={z.get('ppm')} | {z.get('texto_0_5s', '')}")

if __name__ == "__main__":
    main()
