# Scripts históricos (migración única)

Estos scripts fueron utilizados durante la migración inicial de R Markdown / HTML heredado a Astro y en ajustes puntuales de reordenamiento o archivado. **No forman parte del pipeline activo de `package.json` ni de CI.**

Se conservan únicamente como referencia histórica:

- `migrate.cjs`: migración inicial del sitio heredado hacia `src/content/`.
- `knit-to-astro.R`: utilitario de exportación desde R Markdown a Markdown de Astro.
- `archive-courses.cjs`: archivado masivo de cursos heredados hacia `archive/`.
- `fix-order.cjs`, `fix-order-v2.cjs`, `fix-original-order.cjs`: ajustes puntuales del campo `order` tras la migración.
- `fix-image-paths.cjs`, `fix-latex-code.cjs`, `fix-markdown.cjs`: normalizadores de una sola ejecución sobre contenido migrado.
- `_check-svg.cjs`: script exploratorio puntual para inspección de SVGs (reemplazado por `figures/check_figures.py`).
