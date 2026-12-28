---
name: viral-hook-engine
description: Escribe y revisa hooks originales en español para videos cortos. Úsala cuando pidan ganchos, primeras líneas, aperturas o variantes A/B de los primeros segundos.
---
# Hooks

Patrones observados en referencias (ver `ADN_DE_FORMATOS.md`):
- **Regla imposible**: "En [lugar], si [acción normal], [consecuencia absurda]".
- **Acción inexplicable**: "[Persona] [hizo algo raro] y [apuesta o advertencia]".
- **Excepción**: "Aquí todos [X]… menos yo".
- **Medidor**: prueba simple con marcador visible.

1. La primera palabra cae en el segundo 0 y la imagen ya muestra la situación.
2. Una sola idea. Que alguien pueda contarla en una frase.
3. Escribe 5 y revísalos: `python3 scripts/revisar_hooks.py hooks.txt --contra research/database/DATABASE_VIDEOS.csv`
4. Elige dos que difieran en una sola variable para el A/B.

No prometas algo que el video no cumple.
