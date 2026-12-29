# INFORME FINAL · Viral Intelligence Lab
28 de diciembre de 2026. Trabajo de 12:50 a 14:42 y cierre de 18:32 a 18:37 CDMX. Para ponerse al día en un minuto: `HANDOFF.md`.

## 1. Lo que hay que saber
1. **No apareció una estructura que haga viral cualquier historia.** En tres creadores que dominan "En mi pueblo…" nada separó sus éxitos de sus fracasos: ni duración (57 videos), ni cortes (56), ni problema temprano o pista sembrada (18 historias, a ciegas). Con 18 solo se vería un efecto grande.
2. **El mismo video pega parecido en dos redes.** Ocho de un solo creador quedaron casi en el mismo orden en TikTok y en YouTube (rho 0.83, p = 0.008, una cola). Nuestra apuesta es que manda la historia, pero título, fecha y edición también eran iguales.
3. **Pegarle es raro.** 8.9 % de 1,349 videos llega a 10 veces la mediana de su canal. De los 70 más recientes de esos tres creadores, 4 pasan de un millón, todos de dos de ellos. Otro creador del formato, @geloshorts, lleva 8 de 40.
4. **Los éxitos suelen venir en racha:** en 16 de 32 canales (corte del ciclo 2). De ahí la idea, sin probar, de sacar pronto otra parecida cuando una pegue.
5. **Estrategia:** esqueleto fijo, muchas historias distintas y seguir la que más se comparta. Es una apuesta: los compartidos se midieron junto con las vistas, no antes.

Todo lo anterior son relaciones medidas, **no causas**. La retención no es pública: solo se verá al publicar.

## 2. Investigación
**Base:** 125 videos sin duplicados, todos con URL y hora de captura: 88 de YouTube Shorts y 37 de TikTok, de 71 creadores. Por vistas: 53 altos (1 M o más), 34 medios (50 mil a 1 M) y 38 bajos. Por territorio: 55 de pueblo, 17 de historias extraordinarias, 15 estilo Ricks Clips, 17 de retos y 21 de descubrimiento libre. Faltan duración y compartidos en los 88 de YouTube. Incluye formatos grabados, de antes de limitar el alcance a IA.

**Análisis con el video completo:** 36 videos ajenos (el mínimo era 12), con cortes, voz y audio en `research/references/forense/`. Lectura detallada en `production/EN_MI_PUEBLO.md` (10 historias), `research/references/c2_forense.md` (13) y `c3_forense.md` (2).

### Éxitos contra fracasos
| Comparación | Los que pegaron | Los que no | Qué enseña |
|---|---|---|---|
| @soylube1, mismo esqueleto, voz y duración | 674, 253 y 213 mil vistas | De 164 a 14,700 vistas | La edición no lo explica (n = 9) |
| Tres creadores de "En mi pueblo", a ciegas | Hasta 2.4 M | Desde 700 | El juez puso 79 de 100 al de 700 vistas y 19 a uno de 925,600 |
| Cortes por minuto, mismo creador | 32 a 61 en los 6 más vistos | 19.5 a 71.5 en el total | Sin relación (56 videos, rho +0.07, p = 0.62) |
| Coro "huss" en el título | Mediana de 14 mil con coro | 10 mil sin coro | Sin diferencia (p = 0.99) |
| Mismo título, "The Job Nobody Wants in Japan" | 20.0 M el original | De 2.6 a 26 mil las copias halladas | Copiar no transfiere vistas |

### Diez formatos más prometedores
Puntuación heurística sobre 100. Sirve para comparar y **no predice vistas**; el detalle está en `production/puntuaciones.csv` y `production/FORMATOS_COMPLETOS.md`.

| Formato | Puntos | Evidencia |
|---|---|---|
| Pueblo con regla absurda (**foco**) | 85 | 6.8 y 7.5 M en un canal de 34.6 mil suscriptores |
| Cien mil contra uno | 85 | 3.2 M en 2 días; un solo canal |
| Tramposo y prueba callada | 84 | 674 mil; un caso |
| Terco que tenía razón | 82 | Un canal de 9.7 mil suscriptores llegó a 4.8 M |
| Frase mexicana al extremo | 81 | 33 mil vistas con 17 suscriptores |
| Qué pasaría si… y niveles | 79 | Ver ficha |
| Señora que no se inmuta | 78 | 14.7 M; la mediana de ese canal es 9,100 |
| Mundo local con intruso imposible | 75 | 6,190 compartidos con 94 mil vistas |
| Ranking con lugar vacío | 75 | Ver ficha |
| Física imposible en casa | 70 | 9.6 y 10 M en un canal |

## 3. Descubrimientos
### Cómo se cuenta "En mi pueblo todos… menos yo"
Regla dicha y vista en 3 segundos → tres o cuatro vecinos, cada uno peor → "menos yo" → lo intenta y le sale mal → la regla se voltea → remate de una línea, sin explicarlo. En las 10 historias completas la voz empieza en el segundo 0.
**En pantalla:** protagonista de un solo color, el mismo pueblo siempre, tomas típicas de 0.7 a 2 s, caras que cambian de golpe, muchas copias de lo mismo y subtítulos de 1 a 3 palabras.

### Lo que sí acompaña a las vistas
Dentro de cada creador (57 videos): compartidos por mil (+0.72), me gusta por mil (+0.70) y guardados por mil (+0.61). Es señal de que gustó, no una pieza que se pueda "poner".

### Ideas que se cayeron al probarlas
Arrancar con acción rara · decisión que parece estúpida en el título · más cortes, más vistas · el coro "huss" · problema temprano · cadena causal · pista sembrada · premisa sobre un tipo de persona. Todas están en `research/HIPOTESIS_Y_APRENDIZAJES.md`.

### Ritmo: lo que dijo el dato y lo que dijo el ojo
Los 6 videos más vistos dan de 65 a 111 golpes visuales por minuto, pero 28 de los otros 50 también llegan a 65, y hay videos de 640 a 660 mil vistas con 46. No es requisito ni ventaja demostrada. "La cubeta" v2 cumplía la cifra (84) y al usuario le pareció apresurada. La v1 da 35 y la v3 da 40. El usuario comparó las tres y prefirió la v1: ni más velocidad (v2) ni más pausas, cámaras y explosión (v3) la mejoraron. **Regla del laboratorio: primero que se entienda y se sienta; la velocidad va después.**

### Entregables creativos
| Pedido | Dónde |
|---|---|
| 5 estructuras, y una extra | `production/FORMULAS_NARRATIVAS.md` |
| Estructura general con plantilla para llenar | `production/ESTRUCTURA_MADRE.md` |
| 30 hooks | `production/BANCO_DE_HOOKS.md` |
| 15 ideas | `production/IDEAS_ORIGINALES.md` |
| 6 guiones completos | `production/GUIONES_EXPERIMENTALES.md` |
| Edición, voz, música y versión con IA por formato | `production/FORMATOS_COMPLETOS.md` |
| **Video de muestra: "La cubeta" v1, 65 s** | `production/la_cubeta/la_cubeta_v1.mp4` |

**Edición recomendada:** voz e imagen desde el segundo 0 · cambiar el tamaño de toma en cada corte · golpe solo en la palabra o el objeto clave · un respiro antes del remate · la última imagen regresa a la primera.

## 4. Arquitectura
- **Skills propias:** 10, todas con sus pruebas pasando al cierre. Se corren con `.claude/skills/pruebas.sh`.
- **Skills externas:** se verificó que existieran, pero no se instaló ninguna. Detalle en `research/SKILL_INVENTORY.md`.
- **Subagentes:** 6 definidos. Trabajaron con su función el buscador de tendencias, el forense y el auditor. **Psicología, edición y estrategia creativa no se lanzaron por separado:** ese trabajo lo hizo el coordinador.
- **MCP:** 7 revisados en `research/MCP_INVENTORY.md`. Solo se usó Higgsfield, para consultar el saldo.
- **Instalado y probado, en entorno aislado:** yt-dlp, OpenCV, faster-whisper, Three.js y Piper (voz gratuita). FFmpeg y Playwright ya venían.

### Limitaciones
- **Instagram y Facebook:** sin datos, piden iniciar sesión. Social Blade bloquea; ViewStats y Playboard abren sin cifras.
- **YouTube:** entrega el video completo a ratos; casi todo el análisis profundo viene de TikTok.
- **Muestra:** cargada hacia lo viral y elegida a mano, no al azar. Muchas fechas y vistas cambian por hora.
- **Horario:** los ciclos no corrieron cada 20 minutos toda la tarde. Hubo trabajo de 12:50 a 14:42, aproximadamente, y cierre desde las 18:32. Entre medio no se investigó.
- **Sonido:** el de "La cubeta" se midió por programa; nadie del laboratorio lo ha escuchado.
- **Historial de git:** quedaron subidas transcripciones completas de 10 videos ajenos y frases sueltas de otros. Se quitaron en este cierre, pero siguen en commits anteriores.

## 5. Estrategia
### Cómo producir
1. Escribir la frase de prueba: "En mi pueblo, si [algo diario], [consecuencia que se ve]".
2. Buscar que no exista ya (`originalidad.py` y una búsqueda a mano).
3. Llenar la plantilla de `ESTRUCTURA_MADRE.md` y pasar el examen.
4. Animar con el pueblo ya construido; pasos en `production/la_cubeta/README.md`.
5. Enseñarlo a alguien sin explicarle y preguntarle qué entendió.
6. Publicar, anotar y decidir con números.

### Siete días
El calendario completo está en `production/PLAN_7_DIAS.md`. Si se aprueba, **"La cubeta" v1 entra el día 1**. Días 1 a 4: historias distintas. Día 5: seguir la que gane. Día 6: mismo guion con otro inicio. Día 7: lectura final. Con 12 historias distintas hay cerca de 67 % de ver un éxito, **si** se comportan como la muestra. "Éxito" es 10 veces la mediana del canal: en uno nuevo pueden ser unos pocos miles de vistas.

### Qué medir (a 1 h, 24 h, 48 h y 7 días)
Retención a 3 s · porcentaje visto · vistos contra deslizados · compartidos, guardados y comentarios por mil · seguidores ganados · minutos de producción.

### Hipótesis por validar
| Hipótesis | Cómo se prueba |
|---|---|
| La historia pesa más que la red | Publicar lo mismo en tres redes y comparar el orden |
| Lo local se comparte más | Misma historia con y sin lugar reconocible |
| Dejar elegir al siguiente rival sube comentarios | Dos duelos, uno con pregunta y otro sin ella |
| La pista sembrada hace que lo vuelvan a ver | Dos finales de "La cubeta" y su retención |

### Próximos pasos
1. Partir de "La cubeta" v1, la que eligió el usuario, y cambiar solo lo que pida.
2. Cambiar la voz, que es lo más débil. Las opciones de pago requieren permiso.
3. Escribir otras dos reglas para el mismo pueblo. Candidata: "si dices 'ya voy en camino', apareces donde de verdad estás". Falta buscar si ya existe.
4. Publicar varias historias. **No seguir buscando la pieza mágica en videos ajenos:** lo que falta solo sale con retención propia.

## 6. Auditoría
Un agente aparte recalculó las cifras contra los datos crudos. La conclusión central se sostuvo. Lo que se corrigió:
- **Problema temprano:** se publicó rho +0.13 y p = 0.62; lo correcto es +0.02 y p = 0.95. La conclusión no cambia.
- **"El ritmo es requisito del formato"** era falso y se retiró.
- **`ESTRUCTURA_MADRE.md`** pasó de "retrato de los éxitos" a "criterio de oficio": solo 2 de los 6 más vistos tienen el problema antes del segundo 14.
- **Transcripciones ajenas** quitadas de las fichas, y los videos v1 y v3 de "La cubeta" agregados al repositorio, donde faltaban.

**Sin recalcular:** el conteo de títulos con "huss" y el factor 1.22 de "menos yo" dentro de cada búsqueda.
