# Estructura madre para cualquier historia
**Léelo así:** es criterio de oficio, no un retrato de los éxitos: solo 2 de los 6 más vistos tienen el problema antes del segundo 14 y solo 2 duran de 55 a 65 s. En la prueba E07 ninguna pieza de la estructura separó éxitos de fracasos del mismo creador. Sirve para no perder por mal contada; nuestra apuesta es que decide la historia, y se averigua publicando varias.

## La frase de prueba (antes de escribir nada)
> En mi pueblo, si **[algo que la gente hace diario]**, **[consecuencia que se ve]**.

Pasa solo si cumple las tres:
1. Se entiende sin contexto y se puede dibujar en una imagen.
2. Conoces a alguien que hace eso. Puedes decir su nombre.
3. La misma regla puede ayudar y puede arruinarte. Si solo hace una cosa, no hay historia.

## Los 7 golpes (55 a 65 s)
| Segundo | Golpe | Qué debe pasar | Se corta si… |
|---|---|---|---|
| 0-3 | **Regla** | Se dice y se ve al mismo tiempo | hay saludo, contexto o nombre |
| 3-9 | **Abusos** | Dos vecinos la usan de forma ridícula. Uno deja plantada la pista del final | hay un tercero que no hace falta |
| 9-14 | **Me toca** | La regla le quita algo al protagonista, con hora límite | el problema llega por otra cosa |
| 14-30 | **Trampa** | Usa la regla para salvarse y le responden peor. Sube tres veces | un intento repite el chiste anterior |
| 30-42 | **Desastre** | Todo el pueblo metido. La imagen más loca del video | se puede imaginar algo más grande |
| 42-54 | **Vuelta** | La pista del principio lo resuelve. No es suerte ni ayuda nueva | hay que explicarlo |
| 54-60 | **Remate** | Una línea o una imagen que regresa al principio. Se acaba ahí | hay moraleja, "sígueme" o despedida |

## Las 4 leyes
1. **"Por eso" o "pero", nunca "y luego".** Si cambias dos escenas de orden y no pasa nada, sobra una.
2. **La regla causa el problema y la regla lo arregla.**
3. **Cada escena cambia algo:** quién va ganando, qué tan grande es o qué sabemos.
4. **Una frase para mandar.** Escríbela primero. Debe servir fuera del video: "yo ya aparté".

## Ritmo: referencia, no obligación
**Decisión del usuario (28-dic):** la v2 de La cubeta, con 84 golpes visuales por minuto, se sintió apresurada y su historia no gustó. La v3, historia original con más pausas y cámaras, tampoco le ganó a la v1, que es la vigente. Primero que se entienda y se sienta; la velocidad va después. Los números de abajo describen a los más vistos, no son meta.

- **65 golpes visuales por minuto o más**: corte, acercamiento de golpe, sacudida, explosión o algo que cae. Uno cada 0.9 s.
- Cada corte cambia de tamaño: general → cara → objeto muy de cerca. Nunca dos tomas iguales seguidas.
- Explosión solo en los golpes de la historia, cada una más grande que la anterior.
- Sonido en cada golpe, y música que se acelera con la pelea.
- **Un respiro antes del remate:** casi sin música y tomas de 1.5 s. Se siente porque lo demás no para.
- Destellos: menos de tres por segundo, por la gente sensible a la luz.
- Se mide con `retention-pattern-analyzer/scripts/estimulo.py video.mp4 --out x.json`.

## Examen de claridad (un "no" es aviso, no rechazo)
- [ ] El problema propio empieza antes del segundo 14.
- [ ] Ninguna escena se puede quitar sin que se rompa la siguiente.
- [ ] La pista del final se vio antes del segundo 10.
- [ ] Contada en 15 segundos a un amigo, sin el video, da risa o ganas de saber qué pasó.
- [ ] Sé a quién se lo mandaría la gente y con qué mensaje.

## Plantilla para llenar
En mi pueblo, si ___, ___. [Vecino 1] ___. [Vecino 2] ___. Pero hoy ___ me quitó ___, y tengo hasta ___. Por eso yo ___. Pero ___ respondió con ___. Por eso ___, y todo el pueblo ___. Hasta que ___ [la pista]. "___" [frase para mandar]. [Imagen que regresa al inicio].

**Otra regla que pasa la frase de prueba (falta buscar si ya existe):** *En mi pueblo, si dices "ya voy en camino", apareces donde de verdad estás.* La novia aparece con el novio en la regadera; el plomero aparece en su cama. A Toño lo manda su mamá por las tortillas…

# La cubeta, versión 2 (descartada por el usuario; queda como ejemplo de la estructura)
**Frase para mandar:** "Yo no me puedo ir. Yo ya aparté."

| Seg | Voz | Imagen |
|---|---|---|
| 0-3 | En mi pueblo, si le pones una cubeta, es tuyo. | Cubeta cae. "Toc" |
| 3-6 | Don Beto apartó la calle. Ni coche tiene. | En su silla, manejando aire |
| 6-9 | Mi abuela apartó algo hace años. Nunca dice qué. | Ella teje; una cubeta oxidada bajo la cama de Toño |
| 9-14 | Y hoy, mi tío la apartó a ella. Se la lleva a la ciudad a las seis. | El tío le pone una cubeta en la cabeza. Reloj: 5:00 |
| 14-18 | Pero aquí gana la cubeta más grande. Así que le puse la mía. | Toño encima con una mayor. "¡Apartada!" |
| 18-22 | Él le puso un tinaco. | "¡APARTADA!" Tiembla la cámara |
| 22-27 | Yo, la alberca de mi primo. Con mi primo. | El primo sigue flotando |
| 27-32 | Él fue por una grúa. | Sombra enorme sobre todo el pueblo |
| 32-38 | A las cinco cincuenta, mi abuela tenía catorce cubetas encima. Preguntó si ya podía salir. | Torre hasta las nubes; una manita saluda abajo |
| 38-42 | Mi tío tenía la más grande. Había ganado. | Silencio. La llave gira |
| 42-47 | Entonces ella salió. Fue a mi cuarto. Y volvió con una chiquita, toda oxidada. | La cubeta del segundo 7 |
| 47-52 | "Yo no me puedo ir", dijo. "Yo ya aparté." | Voltea la cubeta: **TOÑO** |
| 52-55 | Mi tío apagó el motor. | Primer plano de la llave |
| 55-60 | (sin voz) | Don Beto llega por fin con coche nuevo. En su lugar hay una cubeta. Sale el perro |

**Animada y descartada** (55 s, 84 golpes visuales por minuto). El video no está en git; se regenera con `la_cubeta/v2/`.

**Qué cambió:** el problema pasa del segundo 31 al 9 · lo causa la regla, no una visita · se va la búsqueda de banca, sombra y tamal, que era el mismo chiste tres veces · la pelea crece hasta una imagen imposible · la abuela decide, ya no la rescatan · hay una frase para mandar · termina en risa.
