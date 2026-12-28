---
name: trend-radar
description: Busca Shorts y canales de YouTube con datos públicos y detecta videos atípicos frente a la mediana de su canal. Úsala para encontrar tendencias, formatos emergentes o canales chicos que crecen rápido.
---
# Radar

```bash
python3 scripts/shorts_publicos.py --out research/database/raw/X.jsonl "buscar:frase" "canal:@handle" "hashtag:palabra"
python3 scripts/radar.py ficha ID --out X.jsonl     # requiere yt-dlp; puede toparse con verificación
```

- Lee **múltiplo** (vistas / mediana del listado) antes que vistas. En un canal es comparable; en una búsqueda solo ordena.
- Máximo 6 objetivos por llamada y sin paralelizar: YouTube limita por volumen. Si aparece CAPTCHA o "not a bot", detente y sigue en otro ciclo. No uses cookies, proxies ni otros clientes para evitarlo.
- Las vistas de listado vienen redondeadas. Para cifras exactas usa `ficha_publica.py`.
- Los títulos pueden salir traducidos al inglés: confirma el idioma con el subtítulo del fotograma.
