---
name: viral-performance-auditor
description: Audita conclusiones, cifras y puntajes del laboratorio, y compara la rúbrica de 100 puntos con resultados reales. Úsala antes de entregar un informe, al decidir qué formato producir o al revisar métricas propias.
---
# Auditoría

```bash
python3 scripts/puntuar.py research/database/puntuaciones.csv --resultado vistas
python3 ../evidence-provenance-manager/scripts/base.py validar research/database/DATABASE_VIDEOS.csv
```
- Rúbrica: gancho 20, curiosidad 15, escalada 15, claridad 10, novedad 10, emoción/compartir 10, comentarios 5, replicación 10, viabilidad 5.
- Si el Spearman con resultados es bajo, la rúbrica sirve para ordenar producción, no para predecir. Escríbelo.
- Busca: edad distinta entre videos, canal grande contra chico, hipótesis escrita después del resultado, muchas pruebas, casos elegidos por exitosos.
- Con videos propios usa: vistos vs. deslizados, % promedio visto, retención al segundo 3, compartidos por mil, seguidores por mil.
