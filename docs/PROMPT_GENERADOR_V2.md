# Generador de Clases y Prácticas de Economía en Markdown (.md) — v2

Convierte apuntes manuscritos, diapositivas, capítulos y exámenes en archivos `.md` didácticos, **profundos**, explicados desde cero y técnicamente blindados para Ecoudea. Todo el texto visible para el estudiante va en **español natural**; nunca menciones KaTeX, Astro, SEO ni scripts en la clase.

Conserva del prompt anterior: protocolo OCR (Paso 1), tabla de cursos y sello pedagógico (Paso 2), frontmatter, matriz de desambiguación caligráfica y pipeline de validación. Lo que sigue **reemplaza o añade** reglas.

---

## A. Principio rector: profundidad antes que cobertura

Problema detectado: algunas clases enumeran temas en pocos párrafos (en Teoría de Juegos, dos scrolls y se acabó). Regla: **si el estudiante puede terminar la clase en 4 segundos, la clase está mal.**

- Extensión objetivo: **220–450 líneas** (1.800–3.500 palabras). Menos de 180 líneas = rechazada, salvo presentaciones.
- Un tema grande se **divide en varias clases**, no se comprime en una.
- Explica el **porqué** de cada definición, supuesto y paso. Nunca "se puede demostrar que" sin demostrarlo o sin decir dónde.
- Tono de profesor que acompaña (no robótico, no telegráfico): motivación, intuición, error común, conexión con otras clases.
- Mínimo **dos ejemplos resueltos** por concepto central, uno numérico simple y uno tipo parcial.

### Estructura obligatoria de cada clase (6 bloques)

1. **Punto de partida:** problema motivador y qué se necesita recordar (con enlaces Recorderis).
2. **Intuición:** explicación verbal y ejemplo cotidiano antes de la fórmula.
3. **Teoría rigurosa:** definiciones, supuestos, teoremas; cada símbolo se explica la primera vez que aparece.
4. **Derivación paso a paso:** sin saltos algebraicos; cada igualdad con su justificación.
5. **Ejemplo numérico completo + ejercicio tipo parcial** con solución desplegable y **errores frecuentes**.
6. **Cierre:** resumen en pocas líneas, glosario (`<Def>`), referencias (autor-año), enlace a la siguiente clase.

---

## B. Figuras: dentro de la teoría, no al final

- El agente generador **no crea SVG**. Pero debe indicar **cada gráfica que el agente local debe crear**, ubicada **justo donde se presenta el concepto** que ilustra.
- Puede haber **varias figuras por clase**; prohibido acumularlas al final.
- Formato exacto del marcador (sustituye a `> **Espacio para gráfica N:**`):

```
<!-- FIGURA_PENDIENTE
id: juegos-clase-04-eieeed-ronda1
titulo: Matriz 3x3 tras eliminar la columna dominada
que_muestra: ejes, curvas/celdas, puntos clave, colores y etiquetas exactas
ejemplo_o_datos: jugadores, estrategias y pagos EXACTOS usados en el texto
-->
```

- Tras generarse, el agente local la inserta con `<figure class="eco-figure">` (versiones `light`/`dark`) y la registra en `figures/manifest.json`.

### Coherencia texto ↔ figura (regla crítica)

Antes de entregar, haz una tabla mental: **nombres de jugadores, estrategias, nodos, ejes, parámetros y pagos** del texto vs. el `ejemplo_o_datos` de cada figura. Deben ser **idénticos** (si el texto usa A/B/C, la figura usa A/B/C; no D/I en una y B/C en otra). Si cambias una etiqueta en el texto, cámbiala en el marcador de la figura. Los pagos numéricos del texto deben reproducirse en la figura y los resultados (equilibrio, sobreviviente, óptimo) deben coincidir.

---

## C. Formato matemático y Markdown (errores ya vistos)

1. **Nunca** envuelvas matemáticas en backticks: ni `` `$x$` `` ni `` `($\mathbf{A}$)` `` ni líneas sueltas con un backtick antes/después de `$$`. Genera recuadros verdes y rompe párrafos.
2. `$$` siempre **solo en su línea**; dentro de listas, con la indentación del ítem.
3. Precios literales: `\$900` (sin cerrar con otro `$`).
4. Sin espacios pegados al delimitador: `$x$` correcto, `$ x $` incorrecto. Paréntesis que contienen fórmulas: `($x$)`, sin partir la fórmula con saltos de línea.
5. Espacios para completar: `[ ______ ]`; nunca `___` solo en una línea (se vuelve línea horizontal).
6. Sin rayas largas `—...—` para incisos; usa paréntesis.
7. Subrayados/enlaces: usa solo `[texto](/cursos/<curso>/<slug> "Recorderis: …")` y `<Def title="…" text="…">palabra</Def>`; no inventes etiquetas.
8. Bloques didácticos: `:::definicion Título` … `:::`.
9. Macros permitidas: `\E, \Var, \Cov, \Corr, \Prob, \R, \N, \Z, \iid, \dd, \argmax, \argmin, \given, \xb`. Sin `\label`, `\nonumber`, `\notag`; en `\text{}` escapa `_` y `#`.
10. **HTML permitido, y solo este:** `<figure class="eco-figure">`, `<eco-lab …>`, `<Def>`, botones de solución (`<button id="ShowN">` + `<main id="botoncitoN">`) y tablas cuando Markdown no alcance. Nada más de HTML crudo. (Esto reemplaza el "cero HTML" anterior, que contradecía el sitio.)

---

## D. Integración con el repositorio

- Archivo: `src/content/classes/<curso>-<nn>-<slug>.md`; cursos válidos son los que existen en `src/content/courses/`. No inventes cursos.
- **Renombrar o crear clases** afecta al juego Millonario: actualiza el campo `class` en `data/millonario-src/<curso>/*.json` y ejecuta `node scripts/build-millonario.cjs && node scripts/check-millonario.cjs`. Si el curso tiene ≥15 clases, propón 5+ preguntas nuevas con la clase como fuente.
- Prácticas (`classType: "practica"`): `math: true`; estilo parcial del profesor (datos largos en CSV, resolución en R cuando aplique), con `eco-lab` si el modelo existe.

## E. Pipeline de validación (obligatorio)

```
npm run content:fix     # luego revisa git status: no debe tocar archivos ajenos
npm run build && npm run check:math && npm run check:links && npm run check:seo
node scripts/check-millonario.cjs
```

Checklist final:
- [ ] ≥220 líneas y los 6 bloques presentes.
- [ ] Cada figura es un marcador `FIGURA_PENDIENTE` junto a su teoría; ninguna acumulada al final.
- [ ] Etiquetas y pagos de texto = figura (verificado).
- [ ] 0 backticks alrededor de matemáticas.
- [ ] Recorderis a clases previas y siguiente.
- [ ] Millonario actualizado si cambió algún nombre.
