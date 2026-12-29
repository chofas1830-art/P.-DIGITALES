# HANDOFF: léeme primero

> Todo el laboratorio en una página, para otro Claude o para ti. Cierre: 28-dic-2026, 18:37 CDMX. Informe completo: `INFORME_FINAL.md`.

## En 60 segundos
**Meta:** videos cortos propios **hechos con IA o animación**, estilo "En mi pueblo todos… menos yo". Baratos, repetibles, en español de México.

**La conclusión de hoy:** ninguna pieza de la receta separó éxitos de fracasos. **La apuesta es que decide qué historia cuentas** (no está demostrado). Como nadie la adivina leyendo, se prueban muchas historias distintas con un esqueleto fijo y se sigue rápido la que pegue.

| Qué sabemos | Dato | Solidez |
|---|---|---|
| El mismo video pega parecido en dos redes | Los mismos 8 videos de @soylube1 quedan casi en el mismo orden en TikTok y YouTube (rho 0.83, p=0.008) | Media: un creador |
| Los éxitos son pocos | 8.9 % de 1,349 videos llega a 10× la mediana de su canal | Media: muestra sesgada a virales |
| Los éxitos vienen en racha | 16 de 32 canales con p<0.05; por azar serían 1 o 2 | Media: exploratoria |
| La edición no los separa | Mismo creador y esqueleto: de 164 vistas a 674,400; cortes, ritmo de voz y pausas no lo explican (n=9) | Media |
| Lo local se comparte más | 6 de 6 cuentas locales nuevas (mediana 4.46 por mil vistas) arriba de la de personajes famosos (1.21); prueba escrita antes | Baja: solo una cuenta de comparación |
| Multitud contra uno está subiendo | @eldato_of: 3.18 M en 2 días; parte 2 con 18,304 comentarios en 1.05 M de vistas | Dato, un canal |
| Comedia mexicana con IA realista | @Irvinggg_IA: 14.7 M (señora en el huracán), 9.98 M y 9.57 M; su mediana es 9,100 | Dato, un canal |
| Copiar no sirve | Mismo título: 20 M en el original, de 2.6 a 26 mil en copias | Baja: pocos casos |
| Canales chicos sí explotan | @Rollocriollo-m4f (34.6 mil subs) 7.5 M; @soylube1 (9.7 mil) 4.8 M | Dato |

**Lo que sonaba bien y se cayó a ciegas:** arrancar con acción rara · arrancar con anomalía · "decisión que parece estúpida" en el título · tema cotidiano · injusticia. No las revivas sin prueba nueva.

**Riesgo:** desde el 1-oct-2026 YouTube baja el alcance de Shorts resubidos o agregados (leído en buscador). Material propio y historias distintas, no plantilla con otro objeto.

## Foco: "En mi pueblo todos… menos yo" (lo pidió el usuario)
Receta: regla que se ve en 3 s → 3 o 4 vecinos cada vez peor → "menos yo" → le sale mal → la regla se voltea → remate con algo sembrado, sin explicarlo. Medido en 10 historias completas. El coro "huss" no separa éxitos (33 contra 64 títulos, p = 0.99). **La cubeta ya está animada en 3D por código, sin costo; cómo repetirla, en `production/la_cubeta/README.md`.**

**Comparación sin piedad (E07):** se midieron 57 videos de tres creadores del formato, 19 historias a ciegas y 216 títulos. **Ninguna pieza de estructura separa éxitos de fracasos** (cortes, duración, problema temprano, cadena causal, pista sembrada, "menos yo", tipo de premisa). Sí acompañan a las vistas los compartidos y los me gusta por mil. De 70 videos recientes, 4 pasan de un millón, de dos de los tres creadores.
**Ritmo (E08):** los 6 más vistos dan 65 a 111 golpes visuales por minuto; no es requisito ni ventaja demostrada. La cubeta v2 daba 84 y al usuario le pareció apresurada. **Vigente: `production/la_cubeta/la_cubeta_v1.mp4`** (65 s, da 35). El usuario comparó las tres y prefirió la v1: ni más velocidad (v2) ni más pausas, cámaras y explosión (v3) la mejoraron. No rehacer historia, ritmo ni cámaras sin que lo pida. Lo más débil es la voz gratuita.
**Usar siempre:** `production/ESTRUCTURA_MADRE.md` (frase de prueba, 7 golpes, 4 leyes, examen y plantilla; es criterio de oficio. La cubeta v2 está ahí solo como ejemplo descartado).

## Después de ese foco
**Alcance: solo videos hechos con IA o animación.** Orden: G6 ovnis (2 tomas) → G5 bache → G4 cobijas → G2 boda → G3 kilo → G1 vaca. Luego `production/PLAN_7_DIAS.md`.

| Quiero… | Archivo |
|---|---|
| **Formato "En mi pueblo… menos yo": análisis y guion La cubeta** | `production/EN_MI_PUEBLO.md` |
| Guiones con tiempos | `production/GUIONES_EXPERIMENTALES.md` |
| 10 formatos completos para IA | `production/FORMATOS_COMPLETOS.md` |
| 5 estructuras | `production/FORMULAS_NARRATIVAS.md` |
| 30 hooks · 15 ideas | `production/BANCO_DE_HOOKS.md` · `production/IDEAS_ORIGINALES.md` |
| 36 videos ajenos medidos completos (25 con lectura escrita) | `research/references/forense/` · `c2_forense.md` · `c3_forense.md` · `production/EN_MI_PUEBLO.md` |
| Hipótesis, a favor y en contra | `research/HIPOTESIS_Y_APRENDIZAJES.md` |
| Experimentos E01 a E08 | `research/experiments/` |
| 125 videos con fuente y hora | `research/database/DATABASE_VIDEOS.csv` |
| Qué ya se buscó y qué sigue | `research/ESTADO.md` |

## Herramientas que funcionan (pruebas de las 10 skills: `.claude/skills/pruebas.sh <python del venv>`)
`shorts_publicos.py` listados de YouTube · `tiktok_publico.py` perfiles de TikTok con compartidos y guardados · `ficha_publica.py` cifras exactas · `velocidad.py` vistas por hora · `rachas.py` tasa de éxito · `compartidos.py` compartidos por cuenta · `forense.py` cortes, voz y audio · `patrones.py` contraste con p · `revisar_guion.py`, `revisar_hooks.py`, `originalidad.py`.

## Trampas
- YouTube pide verificación por volumen: pocas peticiones; si aparece, parar. No esquivar. TikTok sí entregó 13 de 15 videos completos.
- Instagram y Facebook piden iniciar sesión: **sin datos de esas dos redes**. Social Blade bloquea.
- Retención no es pública: solo se sabrá publicando.
- Fotos, videos y transcripciones ajenas no van a git.
- Higgsfield: 0 créditos. No generar sin saldo; avisar cuánto falta y esperar.
- Regla vista después de mirar los datos = hipótesis, no hallazgo. Pre-registrar y codificar a ciegas.
