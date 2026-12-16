# Ecoudea — Instrucciones para Claude / Agentes de IA

Todas las reglas de arquitectura, estructura de carpetas, contrato de frontmatter YAML, notación Markdown/KaTeX, sistema de figuras Matplotlib (`figures/style.py`) y comandos oficiales están unificadas en **[`AGENTS.md`](AGENTS.md)**.

Lee [`AGENTS.md`](AGENTS.md) antes de modificar cualquier archivo del repositorio.

## Referencia rápida de validación obligatoria

```bash
npm run content:fix
npm run build
npm run check:math && npm run check:links && npm run check:seo
npm run figures:check
```
