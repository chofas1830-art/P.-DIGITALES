---
name: retention-pattern-analyzer
description: Pone a prueba si un rasgo (tipo de título, primer fotograma, ritmo, tema) se asocia con más vistas, controlando por canal. Úsala antes de afirmar que algo "funciona" o cuando pidan comparar éxitos contra fracasos.
---
# Contraste de patrones

```bash
python3 scripts/patrones.py datos.csv --si "titulo~^why" --grupo creador
python3 scripts/patrones.py datos.csv --x comentarios_por_1000
python3 scripts/dentro_creador.py tiktok.jsonl --creadores @a,@b --min-dias 3   # duración y compartidos dentro de cada creador
python3 scripts/estimulo.py video.mp4 --out x.json   # golpes visuales y de sonido por minuto (necesita numpy)
python3 scripts/ciego.py --ids a,b --forense carpeta --salida ciego.txt --clave clave.json   # historias barajadas para calificar sin ver cifras
```

1. Escribe la hipótesis antes de mirar el resultado.
2. Compara dentro del mismo canal; si mezclas canales, usa `--grupo creador`.
3. Lee `p_permutacion` junto al número de pruebas hechas: con 20 pruebas, una "significativa" sale por azar.
4. Clasifica: sin evidencia / indicio / asociación. "Causa" solo tras un experimento propio.

La retención real solo la ve el dueño del canal en YouTube Studio. Aquí se usan vistas como resultado indirecto.
