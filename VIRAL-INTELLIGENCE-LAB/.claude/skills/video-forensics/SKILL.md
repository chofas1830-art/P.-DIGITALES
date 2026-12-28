---
name: video-forensics
description: Mide un video corto (cortes, duración de plano, movimiento, silencios, transcripción, palabras por minuto) y arma láminas de fotogramas. Úsala para ingeniería inversa de un video o para revisar uno propio antes de publicarlo.
---
# Forense de video

```bash
.venv/bin/python -I scripts/forense.py video.mp4 --id ID --out research/tmp/forense --laminas research/tmp/laminas
.venv/bin/python scripts/laminas.py --fotos carpeta --out lamina.jpg ID1 ID2
python3 scripts/publicar_metricas.py research/tmp/forense research/references/forense   # quita transcripción ajena
```

Requiere `.venv` (ver README) y ffmpeg. El video debe venir de quien tenga derecho a usarlo o de un acceso normal permitido.

- Sin video completo solo hay fotogramas: di "observación" y no opines de ritmo ni música.
- "Cortes" son cambios bruscos de imagen; una cámara que viaja no cuenta. Reporta también movimiento.
- Las transcripciones ajenas se quedan en `research/tmp/` (fuera de git). Whisper se equivoca: revisa los nombres.
- Para probar una hipótesis, codifica a ciegas: claves en vez de títulos y sin vistas.
