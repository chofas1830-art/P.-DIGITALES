---
name: viral-research-orchestrator
description: Coordina ciclos de investigación de videos cortos virales dentro de VIRAL-INTELLIGENCE-LAB. Úsala cuando pidan correr un ciclo, continuar la investigación, retomar el laboratorio o consolidar hallazgos.
---
# Orquestador

1. `python3 .claude/skills/viral-research-orchestrator/scripts/fase.py` dice la fase por hora de CDMX.
2. Lee `HANDOFF.md` y `research/ESTADO.md`. No repitas consultas ni IDs ya registrados.
3. Elige UNA pregunta: la hipótesis viva con más valor si resultara falsa.
4. Reparte: trend-hunter busca, video-forensics mide (a ciegas si se prueba algo), psychology-analyst propone rivales, creative-strategist escribe, performance-auditor revisa. En paralelo solo si no tocan los mismos archivos.
5. Captura con `trend-radar`, registra con `evidence-provenance-manager`, contrasta con `retention-pattern-analyzer`.
6. Actualiza `HIPOTESIS_Y_APRENDIZAJES.md` (qué cambió y por qué), `ESTADO.md` y el resumen de `HANDOFF.md`.
7. Corre `.claude/skills/pruebas.sh` si tocaste scripts. Commit.

Cierra un ciclo sin hallazgo si no lo hubo: escribir "sin novedad" es un resultado válido.

**Ejemplo:** "corre un ciclo sobre retos en español" → 2 consultas nuevas, 4 fichas con comparables, 1 contraste, 1 línea en el historial.
