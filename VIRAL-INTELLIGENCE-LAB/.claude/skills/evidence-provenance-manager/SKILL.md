---
name: evidence-provenance-manager
description: Registra videos con fuente y hora de captura, construye DATABASE_VIDEOS.csv y valida que ninguna cifra carezca de origen. Úsala al agregar referencias, corregir la base o comprobar un número citado.
---
# Evidencia y procedencia

```bash
python3 scripts/ficha_publica.py --out research/database/raw/fichas_X.jsonl ID1 ID2
printf 'ID\tTERRITORIO\n' >> research/database/muestra.tsv      # A pueblo, B extraordinarias, C Ricks, D retos, E libre
python3 scripts/base.py construir --raw research/database/raw --muestra research/database/muestra.tsv --notas research/database/notas.tsv --out research/database/DATABASE_VIDEOS.csv
python3 scripts/base.py validar research/database/DATABASE_VIDEOS.csv
```

- `raw/` no se edita a mano: es la prueba. Corrige volviendo a capturar.
- Vacío significa "no se pudo ver", nunca cero.
- `compartidos` y retención no son públicos en YouTube: quedan vacíos.
- Lo interpretado (formato, veracidad, notas) va en `notas.tsv`, separado de lo medido.
