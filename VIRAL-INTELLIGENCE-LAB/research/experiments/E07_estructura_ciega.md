# E07. ¿Qué separa éxitos y fracasos del mismo creador? (escrito antes de codificar, 28-dic-2026)
**Muestra:** historias completas de TikTok de @larpniverse, @simpyvhs y @darkxhalls, elegidas por vistas altas y bajas (no al azar), más las de otros creadores como referencia y nuestra "La cubeta". Todas las comparadas tienen 3 días o más.
**Codificación:** un agente que no conoce vistas, creador ni cuál es la nuestra lee las transcripciones con tiempos, en orden barajado.
**Variables:** (a) segundo en que empieza el problema propio del protagonista, dividido entre la duración; (b) cadena causal: cuántas escenas ocurren por culpa de la anterior, 0 a 10; (c) la regla causa el problema, 0/1; (d) el final usa algo sembrado antes, 0/1; (e) hay una razón para mandárselo a alguien, 0 a 10; (f) nota global 0 a 100 de compartir.
**H20:** dentro del creador, problema más temprano → más vistas. **H21:** más cadena causal → más vistas. **H22:** más razón para mandarlo → más vistas.
**Lectura:** permutación por creador. Con esta muestra tan chica solo un efecto grande se vería; nada de esto prueba causa.
**Regla fijada antes de codificar:** 7714357865871379726 (anuncio pagado a mitad de la historia) se codifica pero se excluye de la prueba.

## Confirmación H23 (escrita antes de medir)
En la muestra de 19, los cortes por minuto fueron lo único de 13 variables que se asomó (rho +0.53, p=0.039 sin corregir). Prueba única con videos NUEVOS de los mismos tres creadores, de 3 días o más, que no estaban en la muestra: **más cortes por minuto → más vistas dentro del creador**, una sola variable, permutación de dos colas. Si p≥0.05, se descarta como regla.

**Resultado H23:** descartada. 38 videos nuevos: rho -0.08, p=0.63. Con todos (56): rho +0.07, p=0.62.

## H24 (escrita antes de codificar)
Idea nacida al mirar a @darkxhalls (sus 6 más vistos de 18 hablan de un tipo de persona reconocible). Prueba con títulos de YouTube del formato "pueblo", **sin @darkxhalls**: un agente que no ve vistas ni canal marca 1 si la premisa habla de una conducta o tipo de persona que conoces en la vida real, 0 si es fantasía o suceso suelto. Predicción: los 1 tienen más vistas (media logarítmica, permutación de dos colas). Secundaria: "regla que se puede dibujar".

**Resultado H24:** sin apoyo. 216 títulos: con persona reconocible, factor 1.47, p=0.35. "Dibujable", 0.87, p=0.70. El "menos yo" en el título salía 3.6 veces mejor (p=0.001), pero comparando dentro de cada búsqueda baja a 1.22 (p=0.76, n=92): era efecto de cómo se buscó.
Límite: al quitar a @darkxhalls por su etiqueta #robloxstory salieron 18 títulos, algunos de otros canales.

## Resultado de la codificación ciega (19 historias; La cubeta y el anuncio, fuera)
| Variable | rho dentro del creador | p sin corregir |
|---|---|---|
| Problema temprano (H20) | +0.02 (corregido en la auditoría final; antes decía +0.13, p=0.62) | 0.95 |
| Cadena causal (H21) | -0.03 | 0.89 |
| Razón para mandarlo, juzgada en texto (H22) | +0.31 | 0.22 |
| La regla causa el problema | -0.28 | 0.27 |
| Final con pista sembrada (H18) | -0.14 | 0.53 |
| Reconocible · absurdo · nota global | +0.22 · -0.01 · +0.07 | 0.39 · 0.96 · 0.77 |
| Duración (57 videos) | -0.09 | 0.54 |

**Ninguna separa.** El juez puso 79 de 100 a una historia con 700 vistas y 19 a una con 925,600. Ni un lector duro lo adivina leyendo.
**Lo que sí acompaña a las vistas (57 videos):** compartidos por mil +0.72, me gusta por mil +0.70 y guardados por mil +0.61 (p<0.001 los tres); comentarios por mil -0.18 (p=0.19). Es señal de que gustó, no una pieza que se pueda poner, y no dice qué causa qué.
**Tasa base:** de los 70 videos más recientes de tres creadores que ya dominan el formato, 4 pasan de un millón (5.7 %); entre los 57 con 3 días o más, 7.0 %. Los 4 son de @larpniverse y @simpyvhs; @darkxhalls, 0 de 25. No incluye a @geloshorts, con 8 de 40.
**Tamaños:** 57 videos de 3 días o más; cortes y estímulo usan 56 porque se quitó el del anuncio. De las 19 historias, 18 se pueden comparar: la de @chillibloxii es la única de su creador.

## La cubeta v1 contra ellos
18.5 cortes por minuto; los 57 videos de esos creadores van de 19.5 a 71.5. Fuera de lo normal, aunque los cortes no separen. El problema empieza en el segundo 30 (46 %). Nota ciega 63, lugar 9 de 21, que por lo de arriba no predice nada. Peor tramo según el juez: 17 a 30 s, "búsqueda sin urgencia".
Límites: muestra chica y elegida por extremos, un solo juez, solo texto, tres creadores.
