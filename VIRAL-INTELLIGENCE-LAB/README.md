# VIRAL-INTELLIGENCE-LAB

Sistema para investigar videos cortos, poner a prueba hipótesis y producir formatos originales.

| Quiero… | Abre |
|---|---|
| Entender todo en un minuto | `HANDOFF.md` |
| Ver las referencias | `research/database/DATABASE_VIDEOS.csv` |
| Saber qué funciona y qué se cayó | `research/HIPOTESIS_Y_APRENDIZAJES.md` |
| Leer el informe completo | `INFORME_FINAL.md` |
| Producir con IA | `production/GUIONES_EXPERIMENTALES.md` |

```bash
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt   # aislado, no toca el sistema
.claude/skills/pruebas.sh "$PWD/.venv/bin/python"
```
Requiere Python 3.12+ y ffmpeg. Abre Claude Code **dentro de esta carpeta** y pide, por ejemplo: "corre un ciclo sobre retos en español" o "analiza mi video antes de publicarlo".
