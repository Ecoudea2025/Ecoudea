# Guía de Arquitectura y Mantenimiento — Ecoudea (`AGENTS.md`)

> **Fuente única de verdad** para humanos y agentes de IA. `CLAUDE.md` enlaza a este archivo para evitar instrucciones duplicadas o contradictorias.

## 1. Estructura del repositorio

```text
/
├── src/
│   ├── content/
│   │   ├── courses/*.md           # Metadatos de cursos activos (9 cursos)
│   │   └── classes/*.md           # Clases activas en carpeta plana (194 archivos, prefijo <curso>-...)
│   ├── content.config.ts          # Esquemas Zod de Astro Content Collections (courses, classes)
│   ├── pages/                     # Rutas Astro (index, cursos/[course], cursos/[course]/[class], glosario, laboratorio, millonario, tablero-latex, descargas, acercade)
│   ├── components/                # Componentes Astro reutilizables (Navbar, Footer, CourseCard, Breadcrumbs, ...)
│   ├── layouts/                   # BaseLayout (SEO, tema claro/oscuro, KaTeX, herramientas de lectura)
│   ├── lib/                       # Utilidades (markdown-math.mjs, katex-macros.mjs, remark-blocks.mjs, url.ts, ecuaciones.json, glosario.json)
│   └── styles/                    # Estilos globales (Tailwind CSS v4)
├── figures/
│   ├── style.py                   # Sistema de diseño editorial dual-theme (setup_eco, setup_grid, ROLES, THEMES, save)
│   ├── overlap.py                 # Detector automático de solapamiento de etiquetas/elementos
│   ├── check_figures.py           # Validador CLI (npm run figures:check)
│   ├── manifest.json              # Registro canónico de las 220 figuras activas (id -> script)
│   └── <curso>/*.py               # Scripts Matplotlib organizados por curso (clasica, estadistica, juegos, macroeconomia, matematicas-i, matematicas-iii, microeconomia-i, microeconomia-ii)
├── public/
│   └── assets/
│       ├── figures/<curso>/*.svg  # SVGs generados en pares -light.svg y -dark.svg
│       ├── images/                # Portadas e imágenes estáticas
│       └── js/                    # Scripts de cliente (enhance.js, eco-plot, etc.)
├── data/
│   └── millonario-src/<curso>/    # Bancos de preguntas JSON por clase para el juego Millonario
├── scripts/
│   ├── *.cjs / *.mjs              # Scripts activos (build, prebuild, content:fix, checks, figures, millonario)
│   └── legacy/                    # Scripts históricos de migración única (no usados en CI ni package.json)
├── archive/
│   ├── classes/                   # Clases y cursos archivados (incl. economia-clasica-v1)
│   ├── courses/                   # Cursos heredados archivados
│   ├── figures/                   # Scripts y SVGs huérfanos o de versiones v1 archivadas
│   └── manifest.json              # Slugs archivados (generan páginas de aviso noindex sin 404)
├── docs/
│   ├── estructura-cursos.md       # Mapa completo de cursos, unidades, clases y rangos de order
│   ├── GUIA_GRAFICAS_ECOUDEA.md   # Guía maestra de diseño de figuras SVG
│   ├── graficas/                  # Taxonomía, patrones y reglas anti-solapamiento
│   └── ejemplos/                  # Ejemplos internos (incl. prueba-latex.md)
└── tools/                         # Utilidades locales de optimización de medios (PowerShell)
```

---

## 2. Contrato de contenido (`src/content/`)

### Regla de almacenamiento y URLs
- **Carpeta plana obligatoria en `src/content/classes/`:** cada clase es un archivo `.md` con prefijo estricto `<curso>-...` (por ejemplo, `macroeconomia-i-clase-24.md`, `microeconomia-i-practica-01.md`). Astro genera la ruta `/cursos/<course>/<id>` usando el nombre de archivo sin `.md`.
- **Nunca cambies el nombre de un archivo publicado** sin actualizar enlaces internos ("Recorderis"), `data/millonario-src/` y, si aplica, registrar el slug anterior en `src/lib/legacy-slugs.json` o `archive/manifest.json`.
- **Regla de `order`:** todos los cursos inician en `order: 1` (presentación, índice o primera clase) e incrementan de 1 en 1 (`1..N`) sin huecos ni duplicados. Consulta el mapa vigente en [`docs/estructura-cursos.md`](docs/estructura-cursos.md).

### Frontmatter YAML (`src/content.config.ts`)
```yaml
---
title: "Clase 01: Título claro de la clase"
course: "macroeconomia-i"             # ID exacto del archivo en src/content/courses/<id>.md
order: 1                              # Entero secuencial 1..N sin huecos ni duplicados
classType: "clase"                    # clase | practica | presentacion | guia
unit: "Unidad 1: Nombre de unidad"    # Opcional: agrupa el índice del curso
description: "Resumen breve para SEO y tarjetas."
math: true                            # true si contiene fórmulas LaTeX
conceptos: ["Concepto A", "Concepto B"] # Opcional: alimenta el glosario
bloom: ["entender", "aplicar"]        # Opcional: string o arreglo de niveles de Bloom
interactive: false                    # Opcional: true si usa <eco-plot>
draft: false                          # Opcional: true oculta de build, sitemap y búsqueda
---
```

---

## 3. Reglas de Markdown y KaTeX (SSR)

Las fórmulas se renderizan **en el build** con KaTeX (`astro.config.mjs`: `remark-math` + `remarkNormalizeMath` + `rehypeMathNormalize` + `rehype-katex`).

1. **Nunca envuelvas fórmulas en backticks (`` `...` ``):** escribe `$x$` directamente. Tampoco uses backticks para espacios en blanco o números sueltos en prosa (`.prose-class code` los estiliza como píldoras verdes). Para espacios en prácticas usa `**[ ___ (pista) ]**`.
2. **Delimitadores display `$$` siempre solos en su propia línea:** nunca escribas `$$\begin{align*}` ni `\end{align*}$$` en la misma línea.
3. **Indentación de `$$` dentro de listas:** mantén 3–4 espacios de indentación dentro de ítems `1.` o `-` para no romper la lista de CommonMark.
4. **Línea en blanco antes de listas numeradas tras HTML crudo o `$$`.**
5. **Símbolo `$` literal:** en prosa escribe `\$` (ej. `\$100`); dentro de `<pre>` usa `&#36;`. **Nunca pongas `\$` dentro de `$...$`** (escribe `$P_t =$ \$1` o `\$$2^k$`).
6. **Macros y ecuaciones referenciables:** usa las macros de [`src/lib/katex-macros.mjs`](src/lib/katex-macros.mjs) (`\E`, `\Var`, `\Cov`, `\Corr`, `\Prob`, `\R`, `\N`, `\Z`, `\iid`, `\dd`, `\argmax`, `\argmin`, `\given`, `\xb`). No uses `\label`, `\nonumber` ni `\notag`; usa `\tag{id}` + `$\ref{id}$`. Dentro de `\text{...}` escapa `_` y `#` (`\_`, `\#`).
7. **Bloques didácticos:** usa `:::definicion Título` … `:::` (`src/lib/remark-blocks.mjs`).
8. **Enlaces "Recorderis" entre clases:** `[concepto](/cursos/<curso>/<clase> "Recorderis breve opcional")`.
9. **Vocabulario al margen:** `<Def title="Palabra" text="Definición breve.">palabra</Def>`.
10. **En archivos `.astro`:** escapa llaves de LaTeX como `&#123;` / `&#125;`.
11. **Puntuación:** prefiere paréntesis `(...)` en lugar de rayas `—...—` en citas o aclaraciones largas.

---

## 4. Figuras SVG (`figures/` y `public/assets/figures/`)

- **Documentación obligatoria:** [`docs/GUIA_GRAFICAS_ECOUDEA.md`](docs/GUIA_GRAFICAS_ECOUDEA.md), [`docs/graficas/taxonomia_y_patrones.md`](docs/graficas/taxonomia_y_patrones.md) y [`docs/graficas/reglas_anti_solapamiento_y_estilo.md`](docs/graficas/reglas_anti_solapamiento_y_estilo.md).
- **Regla crítica de contraste `light`/`dark`:** **NUNCA** llames a `plt.subplots(...)` directamente sin pasar por `figures/style.py`. Usa siempre `setup_eco(theme)` (1 panel) o `setup_grid(theme, nrows, ncols, figsize=...)` (multi-panel).
- **Ubicación de scripts:** coloca cada script en `figures/<curso>/<nombre>.py` (en la raíz de `figures/` solo van `style.py`, `overlap.py`, `check_figures.py` y `manifest.json`). Al inicio del script incluye:
  ```python
  import os, sys
  sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
  ```
- **Incrustación en Markdown (dual-theme):**
  ```html
  <figure class="eco-fig">
    <img src="/assets/figures/<curso>/<id>-light.svg" alt="Descripción accesible" class="fig-light" loading="lazy" />
    <img src="/assets/figures/<curso>/<id>-dark.svg" alt="Descripción accesible" class="fig-dark" loading="lazy" />
    <figcaption>Pie de figura explicativo.</figcaption>
  </figure>
  ```
  (`remarkBaseImages` / `rehypeBaseImages` anteponen `BASE_PATH` automáticamente).

---

## 5. Flujos paso a paso

### Agregar una nueva clase o práctica
1. Crea `src/content/classes/<curso>-clase-NN-<slug>.md` (o usa `npm run new:lesson`).
2. Asigna el siguiente `order` consecutivo (`N+1`) y el `unit` correspondiente.
3. Si agregas preguntas de Millonario, añádelas en `data/millonario-src/<curso>/`.
4. Valida: `npm run content:fix && npm run build && npm run check:math && npm run check:links && npm run check:seo`.

### Agregar una nueva figura SVG
1. Crea el script en `figures/<curso>/<nombre>.py` usando `setup_eco`/`setup_grid` y `save(...)` de `figures/style.py`.
2. Regístrala en `figures/manifest.json` (`id`, `script`, `title`, `seed`, `updated`).
3. Genera ambos temas: `npm run figures -- <curso>/<id>`.
4. Valida 0 errores y 0 avisos: `python figures/check_figures.py <curso>/<id>`.
5. Incrusta los pares `-light.svg` y `-dark.svg` en el `.md` y ejecuta `npm run build && npm run check:links`.

---

## 6. Comandos oficiales

| Comando | Propósito |
| :--- | :--- |
| `npm install` | Instala dependencias (no usar `npm ci`, el lockfile puede variar). |
| `astro dev --background` | Inicia el servidor local en segundo plano (`astro dev stop` / `status` / `logs`). |
| `npm run content:fix` | Normaliza `$$`, indentación en listas, listas tras HTML y `$` en `<pre>`. |
| `npm run build` | `prebuild` (`gen-indices.cjs`) + `astro build` + `post-eqrefs` + `cache-bust-figures` + `pagefind` + `offline-manifest` + `gzip`. |
| `npm run check:math` | Verifica 0 errores de KaTeX y 0 bloques `$$` sin renderizar en `dist/`. |
| `npm run check:links` | Verifica 0 enlaces/imágenes rotos y 0 referencias a `localhost` en `dist/`. |
| `npm run check:seo` | Valida `sitemap` y `robots.txt`. |
| `npm run check:offline` | Verifica el manifiesto offline / PWA. |
| `npm run figures -- <id>` | Genera/regenera una figura (`light` + `dark`) desde `figures/manifest.json`. |
| `npm run figures:check` | Ejecuta `python figures/check_figures.py` sobre todas las figuras registradas. |
| `npm run new:course` / `new:lesson` | Asistentes para crear nuevos cursos o clases. |

---

## 7. Convención de commits y despliegue

- **Conventional Commits** (un cambio lógico por commit): `feat:`, `fix:`, `perf:`, `refactor:`, `style:`, `docs:`, `chore:`.
  Ejemplo: `feat(macroeconomia-i): add clase-27`, `fix(matematicas-ii): repair LaTeX in practica-01`.
- **Despliegue:** automático vía `.github/workflows/deploy.yml` en cada push a `master` (`BASE_PATH=/Ecoudea`, `SITE_URL=https://ecoudea2025.github.io`, `dist/` precomprimido con gzip).
- **Estado actual verificado:** 9 cursos activos, 194 clases activas (`order: 1..N`), 220 figuras activas registradas en `figures/manifest.json`.
