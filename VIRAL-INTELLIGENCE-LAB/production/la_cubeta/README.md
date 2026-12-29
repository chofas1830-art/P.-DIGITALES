# La cubeta: muestra animada (65 s)
Borrador para evaluar la idea. Todo por código y gratis: 3D en Three.js, voz de Piper (español de México), música y efectos sintetizados.

1. Carpeta de trabajo con `npm i three@0.169`, y un venv con `piper-tts numpy scipy`.
2. En `voz/`: `es_MX-claude-high` y `es_MX-ald-medium` (`.onnx` y `.onnx.json`) de huggingface.co/rhasspy/piper-voices.
3. `python tts.py` (voces) → `python tiempo.py` (tiempos de tomas y subtítulos) → `python audio.py` (mezcla).
4. `mkdir cuadros`, y `node pinta.js video 0 4` … `3 4` en paralelo (cuadros a 24 fps).
5. `ffmpeg -framerate 24 -i cuadros/%05d.jpg -i audio.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest cubeta.mp4`

**Vigente: versión 1**, las fuentes de esta carpeta. Es la que eligió el usuario.

**Versión 3, descartada** (`v3/`): más pausas y segundas cámaras (`SEG`).

**Versión 2, descartada:** fuentes en `v2/`. Mismos pasos; `tiempo.py` reparte los cortes (`cor`) y los golpes con sacudida y explosión (`hit`), y `escena.html` tiene varios ángulos por toma (`ang`).

Otro episodio: cambia `lineas.json`, la lista `S` de `tiempo.py` y las tomas `TO` de `escena.html`. Pueblo, cuarto, personajes, caras y cubetas se reutilizan.
Antes de publicar con esta voz, revisar la licencia de cada modelo en su ficha.
