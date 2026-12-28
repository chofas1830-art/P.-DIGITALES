---
name: editing-blueprint
description: Convierte un guion con tiempos en subtítulos SRT y un plan de cortes para editar. Úsala cuando pidan guía de edición, subtítulos, lista de planos o preparar un guion para CapCut, DaVinci, Remotion o HyperFrames.
---
# Plano de edición

```bash
python3 scripts/guion_a_srt.py production/guiones.md --titulo "parte del título" --out research/production/X
```
Salen `subtitulos.srt` y `plan_de_cortes.csv`. Con la voz final grabada, vuelve a medir con `video-forensics` y ajusta.

Base observada en referencias: subtítulo de 1 a 3 palabras, blanco grueso con borde negro, hacia el 70 % de la altura; voz desde 0.0 s; sin intro ni logo. El ritmo de corte NO es regla: hay éxitos con 9 y con 50 cortes por minuto.
