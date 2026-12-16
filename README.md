# Ecoudea

Plataforma educativa abierta de **Economía, Estadística y Matemáticas** construida con **Astro 7 + Tailwind CSS v4 + KaTeX SSR + Matplotlib (SVG dual-theme)**.

> **Aviso de atribución:** Parte del material base de Estadística II se inspira en la página académica del profesor **Jorge Iván Pérez** (Estadístico y Economista, Universidad de Antioquia). El resto de cursos, notas matriciales, prácticas resueltas, gráficas vectoriales y herramientas interactivas han sido desarrollados y curados para la comunidad estudiantil de Economía.

## ✨ Características principales

- **9 cursos activos y 194 clases/prácticas** ordenadas secuencialmente (`order: 1..N`) con unidades temáticas, prerrequisitos y taxonomía de Bloom.
- **Matemáticas en build (KaTeX SSR):** cero parpadeo en cliente, ecuaciones numeradas con referencias cruzadas (`\tag{}` / `\ref{}`), bloques didácticos (`:::definicion`) y glosario automático.
- **220 figuras vectoriales dual-theme (`-light.svg` / `-dark.svg`):** generadas con Matplotlib y `figures/style.py`, con validación automática anti-solapamiento (`figures/overlap.py`).
- **Herramientas interactivas:** simuladores `<eco-plot>`, **Laboratorio** (`/laboratorio`), **¿Quién quiere ser economista? — Millonario** (`/millonario`), **Tablero LaTeX** (`/tablero-latex`) y **Glosario** (`/glosario`).
- **Rendimiento y búsqueda:** búsqueda instantánea offline con **Pagefind**, soporte PWA/offline, precompresión Gzip y despliegue automático en GitHub Pages.

## 📚 Catálogo de cursos activos

| Curso | ID | Clases / Prácticas | Rango `order` |
| :--- | :--- | :---: | :---: |
| Estadística II (UdeA) | `estadistica-ii` | 20 clases, 4 prácticas, 1 presentación | `1..25` |
| Macroeconomía I | `macroeconomia-i` | 26 clases, 6 prácticas | `1..32` |
| Economía Clásica | `economia-clasica` | 8 clases, 2 prácticas | `1..10` |
| Principios de Microeconomía | `microeconomia-i` | 20 clases, 3 prácticas, 1 presentación | `1..24` |
| Microeconomía II | `microeconomia-ii` | 21 clases, 5 prácticas, 1 presentación | `1..27` |
| Teoría de Juegos | `teoria-de-juegos` | 14 clases, 4 prácticas, 1 presentación | `1..19` |
| Matemáticas I | `matematicas-i` | 14 clases, 5 prácticas | `1..19` |
| Matemáticas II | `matematicas-ii` | 13 clases, 4 prácticas, 1 guía | `1..18` |
| Matemáticas III | `matematicas-iii` | 15 clases, 4 prácticas, 1 guía | `1..20` |

Consulta el mapa detallado de unidades, clases y slugs en [`docs/estructura-cursos.md`](docs/estructura-cursos.md).

## 🚀 Instalación local

Requisitos: **Node.js >= 22.12** y **Python 3.10+** (con `matplotlib`, `numpy` y `scipy` si vas a regenerar o validar figuras).

```bash
# 1. Instalar dependencias de Node
npm install

# 2. (Opcional) Dependencias de Python para figuras SVG
pip install matplotlib numpy scipy

# 3. Levantar el servidor de desarrollo
npm run dev
```

## 🛠️ Comandos principales

| Comando | Acción |
| :--- | :--- |
| `npm run dev` | Servidor local de desarrollo en `localhost:4321` |
| `npm run content:fix` | Normaliza delimitadores `$$`, listas y caracteres en `.md` |
| `npm run build` | Genera índices + build de Astro + Pagefind + offline + gzip en `dist/` |
| `npm run preview` | Previsualiza el build de producción localmente |
| `npm run check:math` | Verifica 0 errores de KaTeX y 0 `$$` sin renderizar |
| `npm run check:links` | Verifica 0 enlaces o imágenes rotas |
| `npm run check:seo` | Valida `sitemap` y `robots.txt` |
| `npm run figures -- <id>` | Genera los SVGs `-light` y `-dark` de una figura |
| `npm run figures:check` | Valida las 220 figuras en temas claro y oscuro |

## 📁 Estructura general

```text
src/content/courses/     # Metadatos de cursos activos
src/content/classes/     # Clases y prácticas en Markdown (carpeta plana con prefijo <curso>-)
src/pages/               # Rutas del sitio Astro
figures/                 # style.py, overlap.py, check_figures.py, manifest.json y scripts por curso
public/assets/figures/   # SVGs compilados (-light.svg / -dark.svg)
data/millonario-src/     # Bancos de preguntas JSON para Millonario
scripts/                 # Pipeline de build, checks y generadores (legacy/ guarda migraciones antiguas)
archive/                 # Contenido y figuras archivadas (con stubs noindex en archive/manifest.json)
docs/                    # Guías de autoría, gráficas y mapa de cursos
```

## 🤝 Contribución

1. Revisa [`AGENTS.md`](AGENTS.md) para las reglas de frontmatter, KaTeX y gráficas SVG.
2. Usa Conventional Commits (`feat:`, `fix:`, `docs:`, `refactor:`, `style:`, `chore:`).
3. Antes de abrir un PR o hacer push a `master`, verifica que toda la suite pase sin errores:
   ```bash
   npm run content:fix && npm run build && npm run check:math && npm run check:links && npm run check:seo && npm run figures:check
   ```

## 📄 Licencia

El código de este proyecto es de uso libre para fines educativos. El material académico heredado conserva la atribución a sus autores originales.
