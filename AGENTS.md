## Development

When starting the dev server, use background mode:

```
astro dev --background
```

Manage the background server with `astro dev stop`, `astro dev status`, and `astro dev logs`.

## Build & Deploy

```
npm run build    # astro build + gzip precompression (GitHub Pages)
```

- `dist/` is gzip-precompressed by `scripts/gzip.mjs` — GitHub Pages serves `.gz` automatically.
- Deploy is automatic via `.github/workflows/deploy.yml` on push to `master` (~2 min).
- `npm install` (not `npm ci`) — the lockfile can drift.
- Settings → Pages → Source must be "GitHub Actions".

## Content Structure (for efficient commits)

```
src/content/courses/*.md   # course metadata (title, description, category, order)
src/content/classes/*.md   # one file per class (frontmatter + Markdown body)
src/pages/                 # routes (index, cursos/[course], cursos/[course]/[class], acercade)
src/components/            # Astro components (Navbar, Footer, CourseCard, ...)
public/assets/             # static: images, KaTeX, fonts, JS helpers
```

Guidelines:

- **One class = one file.** Editing a class never touches other files → small, reviewable commits.
- **Never edit `public/assets/` blindly.** Images there are referenced by name from Markdown; use `tools/optimize-images.ps1` for optimization (writes to a separate folder, never overwrites).
- **Frontmatter of classes:** `title`, `course` (course id), `order` (sequential), `classType` (`clase`|`practica`|`presentacion`|`guia`), optional `description`, `tags`, `math` (`true` if LaTeX — controls KaTeX loading).
- **New course:** add `src/content/courses/<id>.md` + classes referencing `course: <id>`.

## Math (KaTeX SSR)

Las fórmulas se renderizan **en el build** con KaTeX (sin JS en el cliente, sin
recuadro gris ni parpadeo). Pipeline en `astro.config.mjs`:

- `remark-math` + `remarkNormalizeMath` (`src/lib/markdown-math.mjs`): protege
  `_`/`\\` y convierte code-spans, `$...$` y entornos display.
- `rehypeMathNormalize`: normaliza `<script type="math/tex">`, HTML crudo y
  desenvuelve `<code>` que envuelve math.
- `rehype-katex`: renderiza a HTML + MathML.
- El CSS se importa desde el paquete `katex` en las páginas con fórmulas, así
  que las fuentes se empaquetan con Vite (no hay rutas `/assets/...` rotas).

Al agregar o editar contenido con LaTeX, ejecuta `npm run content:fix`
(normaliza delimitadores `$$`, re-indenta los bloques `$$` de los ítems de lista,
arregla listas `1.` pegadas a HTML crudo y `$` dentro de `<pre>`, y limpia
referencias `\label`).

**En `.astro`:** escapa las llaves de `\begin{...}` como `&#123;` / `&#125;`
(Astro interpreta `{...}` como expresión). Ejemplo: `\begin&#123;pmatrix&#125;`.

### Notación perfecta para notas (`.md`) y errores comunes a evitar

Para evitar errores de renderizado en notas y prácticas:

1. **Nunca envuelvas en backticks (`` `...` ``) espacios para completar, números sueltos ni fórmulas nuevas:**
   - `.prose-class code` estiliza todo `<code>` como una píldora verde con borde. Escribir `` `___` `` o `` `1` `` genera recuadros verdes confusos en medio de la prosa.
   - **Fórmulas inline:** escribe `$x$` directamente (sin backticks). La sintaxis `` `$x$` `` solo existe por compatibilidad heredada de R Markdown.
   - **Espacios para completar en prácticas:** usa texto claro sin backticks y con pista semántica, p. ej. `**[ ___ (aumento / caída) ]**` o `[ ______ ]` (nunca `___` suelto al inicio de una línea porque CommonMark lo convierte en `<hr>`).
2. **Delimitadores display `$$` siempre solos en su propia línea:**
   - Correcto: `$$` en una línea, el contenido LaTeX en las siguientes, y `$$` en su propia línea. Nunca `$$\begin{align*}` ni `\end{align*}$$` pegados en la misma línea (`remark-math` los parsea como inline y rompe el bloque).
3. **Indentación de `$$` dentro de listas:**
   - Si un bloque `$$...$$` pertenece a un ítem (`1.` o `-`), debe mantener la indentación del ítem (3–4 espacios); si queda en columna 0, CommonMark cierra la lista y rompe el formato siguiente.
4. **Línea en blanco antes de listas numeradas tras HTML crudo o `$$`:**
   - Deja una línea vacía después de `</ol>`, `</div>` o `$$` antes de continuar con `2.` para que CommonMark no absorba el número del ítem.
5. **Símbolo `$` literal:**
   - En prosa usa `\$` (dos `$` sin escapar en el mismo párrafo abren modo matemático); dentro de `<pre>...</pre>` usa `&#36;` (p. ej. `datos&#36;col`).
6. **KaTeX y `\text{...}`:**
   - Usa las macros globales de `src/lib/katex-macros.mjs` (`\E`, `\Var`, `\Cov`, `\Corr`, `\Prob`, `\R`, `\N`, `\Z`, `\iid`, `\dd`, `\argmax`, `\argmin`, `\given`, `\xb`).
   - No uses `\label`, `\nonumber` ni `\notag`; para ecuaciones referenciables usa `\tag{id}` + `$\ref{id}$`. Dentro de `\text{...}` escapa `_` y `#` (`\_`, `\#`).
7. **Bloques didácticos:**
   - Usa `:::definicion Título` … `:::` (soportados por `src/lib/remark-blocks.mjs`), no etiquetas JSX/HTML inventadas.
8. **Links entre clases ("Recorderis"):**
   - Usa `[concepto](/cursos/<curso>/<clase> "Recorderis breve opcional")` en cualquier `.md`. `astro.config.mjs` añade el `base` automáticamente y `enhance.js` muestra el enlace en azul (`.class-ref`) con ventana emergente de recordatorio (o el resumen de `public/assets/data/class-links.json` si se omite el título).
9. **Vocabulario / notas desplegables al margen (`<Def>`):**
   - Usa `<Def title="Palabra" text="Definición breve.">palabra</Def>` para palabras poco comunes o conceptos auxiliares. En escritorio (`xl`) aparece un rectángulo compacto plegado en el margen izquierdo; en móvil abre un popover discreto.
10. **Validación obligatoria antes de commit:**
    - `npm run content:fix && npm run build && npm run check:math` (exige 0 errores de KaTeX y 0 bloques `$$` sin convertir).
11. **Evitar rayas (`—...—`) en citas, subtítulos o enumeraciones largas:**
    - Para referencias bibliográficas, ejercicios o aclaraciones largas, usa **paréntesis `(...)`** en lugar de rayas (`—Zill & Wright, Ej. 8—` → `(Zill & Wright, Ej. 8)`; `**ILATE** (Inversas, Logarítmicas, ...)`). Las rayas pegadas sin espacio a palabras largas o fórmulas inline crean bloques indivisibles y saltos/espacios irregulares en el texto.

## Commit Convention

Conventional Commits, one logical change per commit:

```
feat:       new feature / new course / new class
fix:        bug fix (e.g. LaTeX, links, layout)
perf:       performance (gzip, prefetch, images)
refactor:   code changes without behavior change
style:      typography, colors, spacing
docs:       AGENTS.md, README, comments
chore:      tooling, config, deps
```

Examples: `feat: add estadistica-iii course`, `fix: repair LaTeX in clase-04`, `perf: gzip assets`.

Commit scoped to content: `git add src/content/classes/estadistica-i-clase-05.md` + `feat(estadistica-i): add clase-05`.

## Image Optimization

`tools/optimize-images.ps1` — safe ffmpeg-based optimizer (WebP/AVIF, resizes, never touches originals):

```
.\tools\optimize-images.ps1 -Source "D:\Ecoudea-master\public\assets\images" -Out "D:\imgs-web" -MaxWidth 1200
```

## Figures (Ecoudea)

Al crear o mejorar figuras SVG para clases `.md`:

- **Guía maestra obligatoria:** [`docs/GUIA_GRAFICAS_ECOUDEA.md`](docs/GUIA_GRAFICAS_ECOUDEA.md) (flujo de 6 pasos y Prompt Maestro).
- **Taxonomía de patrones y propiedades matemáticas:** [`docs/graficas/taxonomia_y_patrones.md`](docs/graficas/taxonomia_y_patrones.md).
- **API de `figures/style.py` y reglas anti-solapamiento (`figures/overlap.py`):** [`docs/graficas/reglas_anti_solapamiento_y_estilo.md`](docs/graficas/reglas_anti_solapamiento_y_estilo.md).
- **Regla crítica multi-panel (contraste `light`/`dark`):** **NUNCA** llamar a `plt.subplots(...)` directamente sin pasar por `figures/style.py`. En figuras de 2 o más paneles usar siempre `setup_grid(theme, nrows, ncols, figsize=...)` (o `setup_eco(theme)` para 1 panel); de lo contrario `plt.rcParams` conserva colores negros por defecto en ejes, ticks y espinas cerradas en modo oscuro.
- **Comandos:** registrar en `figures/manifest.json`, generar con `npm run figures -- <id>` y validar con `python figures/check_figures.py <id>` (**0 errores y 0 avisos** en `light` y `dark`).

## Ground truth (verificado 2026-10-23)

- Raíz canónica: `D:\Ecoudea-master` (rama `master` → `origin/master`, tag `v1-legacy` = estado original).
- Contenido: 147 clases en 11 ids de curso, 10 archivos de curso. `estadistica-y-probabilidades` (20 clases) no tiene archivo de curso → huérfanas (ver `docs/ESTADO.md`).
- Metadatos muertos: `bibliography` apunta a `referencias.bib` inexistente (147 clases); `tags` 0 usos; `video*` 0 usos; `unlockMode: sequential` 0 cursos.
- Base path: `BASE_PATH` / `SITE_URL` por entorno (default `/Ecoudea`); helper `src/lib/url.ts`. 52 usos literales de `${base}` pendientes de migrar (grep de cierre en Fase 8).
- Componentes sin importar: `Accordion.astro`, `BackToTop.astro`. Deps sin usar: `pagefind`, `@fontsource-variable/space-grotesk`.

## Code Intelligence (MCP)

This project is indexed with **codebase-memory-mcp** (DeusData). The knowledge graph is served via MCP and available as the `codebase-memory` server in OpenCode.

**Before reading many files, use MCP tools to answer structural questions in far fewer tokens:**

- `search_graph` — find functions/classes/routes by name or semantic meaning
- `get_architecture` — overall structure of components, modules, dependencies
- `trace_path` — call chains (who calls what, depth up to 5)
- `get_code_snippet` — fetch exact code by node ID
- `query_graph` — Cypher-style multi-hop queries

The indexed project name is `D-Ecoudea-master` (root: `D:/Ecoudea-master`). The index is stored locally and auto-syncs on file changes.

To re-index after major changes (or on a new machine), run:

```
codebase-memory-mcp cli index_repository --repo-path "D:\Ecoudea-master" --mode deep
```

(Binary is the npm global install; UI option `--ui=true` serves a 3D graph at `http://localhost:9749`.)

## Documentation

Full documentation: https://docs.astro.build

Consult these guides before working on related tasks:

- [Adding pages, dynamic routes, or middleware](https://docs.astro.build/en/guides/routing/)
- [Working with Astro components](https://docs.astro.build/en/basics/astro-components/)
- [Using React, Vue, Svelte, or other framework components](https://docs.astro.build/en/guides/framework-components/)
- [Adding or managing content](https://docs.astro.build/en/guides/content-collections/)
- [Adding styles or using Tailwind](https://docs.astro.build/en/guides/styling/)
- [Supporting multiple languages](https://docs.astro.build/en/guides/internationalization/)
