# Arquitectura de agentes

El coordinador (sesión principal) reparte, integra y cuestiona. Los seis viven en `.claude/agents/`.

| Agente | Entrega | Uso real en la sesión |
|---|---|---|
| trend-hunter | Referencias con comparable | Lanzado en ciclo 1 |
| video-forensics | Codificación y medidas | Ejecutado: prueba ciega E01, 34 videos |
| psychology-analyst | Mecanismo, rival y prueba | Definido |
| editing-engineer | Plano de edición | Definido |
| creative-strategist | Hooks, premisas, guiones | Definido |
| performance-auditor | Errores por gravedad | Ejecutado al cierre: recalculó cifras y corrigió seis puntos graves |

**Por qué separados:** quien prueba una hipótesis no debe saber qué resultado conviene. En E01 el codificador no vio títulos ni vistas, y tumbó una idea que al coordinador le parecía evidente.

**Evitar choques:** los agentes no editan documentos centrales; escriben en `research/references/` y el coordinador integra.
