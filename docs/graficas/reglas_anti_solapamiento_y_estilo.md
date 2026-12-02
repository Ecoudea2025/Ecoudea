# Manual Técnico de Estilo (`style.py`) y Reglas Anti-Solapamiento (`overlap.py`)

Toda figura generada en `D:\Ecoudea-master` **debe** importar sus utilidades desde [`figures/style.py`](file:///D:/Ecoudea-master/figures/style.py) y superar sin errores (y preferiblemente con **0 avisos**) el detector de colisiones [`figures/overlap.py`](file:///D:/Ecoudea-master/figures/overlap.py).

---

## 1. Tokens Semánticos de `figures/style.py`

### 1.1. Roles de Color (`ROLES`) y Acentos (`accent(theme)`)
Los colores comunican función económica, nunca decoración arbitraria:

| Token | Código Hex | Uso Económico Obligatorio |
| :--- | :--- | :--- |
| `ROLES["c1"]` | `#0284c7` | Variable principal, demanda, curva de indiferencia base, consumo presente ($C_1$), $P \cdot PMgK$ |
| `ROLES["c2"]` | `#d97706` | Segunda variable, consumo futuro ($C_2$), trayectoria alternativa |
| `ROLES["budget"]` | `#65a30d` | Restricciones presupuestarias, sendas de expansión, curvas de oferta/inversión |
| `ROLES["endow"]` | `#d97706` | Dotación inicial ($W$), puntos de umbral ($p^*$) o choques restrictivos |
| `ROLES["alt"]` | `#7c3aed` | Curva comparativa secundaria (*Second Best*, trayectoria moderada) |
| `accent(theme)` | `#3f6212` (light) / `#84cc16` (dark) | Óptimo final ($E^*$), punto clave de equilibrio o cruce destacado |
| `THEMES[theme]["muted"]` | `#5c6656` (light) / `#94a3a8` (dark) | Curvas viejas discontinuas, asíntotas, ejes y líneas de referencia |

### 1.2. Rellenos Sólidos Premezclados (`TINTS`)
> [!CAUTION]
> **Prohibido usar `alpha` en rellenos (`fill_between`, `axvspan`).** El canal alfa en áreas SVG se renderiza opaco o inconsistente en ciertos visores PDF/impresión. Usa siempre `shade()` o `span()` con los roles de `TINTS`:
> - `"save"`: ahorro, ganancias, excedente positivo (`#E2EACD` light / `#192718` dark)
> - `"debt"`: deuda, desahorro joven, déficit (`#F5E3CB` light / `#2B2017` dark)
> - `"loss"`: pérdidas, desinversión (`#F6D5D6` light / `#2C1121` dark)
> - `"excl"`: zona de exclusión o régimen bloqueado (`#DCEAEC` light / `#091D2F` dark)

---

## 2. API Oficial de `figures/style.py`

```python
import sys
sys.path.insert(0, "figures")
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, project, label, end_label,
    smart_label, fit_margins, shade, span, flow, gap_caps
)
```

### Funciones de Lienzo y Ejes
- `setup_eco(theme="light", figsize=(7.2, 4.4))`
  Configura `svg.hashsalt = "ecoudea"` (SVGs deterministas), fondo transparente (`transparent=True`), oculta espinas `top` y `right`, y reserva la banda superior (`top=0.84`).
- `pure_axes(ax, xticks, xlabels, yticks, ylabels, xlabel="", ylabel="")`
  Reemplaza ticks numéricos genéricos por símbolos del modelo (ej. `["C₁*"]`, `["K*"]`) o escalas exactas en series temporales.
- `project(ax, x, y, theme="light", color=None)`
  Traza directrices punteadas ortogonales desde `(x, y)` hacia los ejes $x=0$ e $y=0$.
- `save(fig, "<curso>/<slug>", theme=th, outdir=OUTDIR_MD)`
  Exporta `<outdir>/<curso>/<slug>-{light,dark}.svg` con `bbox_inches="tight", transparent=True`. Para clases Markdown usar siempre `outdir=OUTDIR_MD` (`"public/assets/figures"`).

### Funciones de Etiquetado Anti-Solapamiento
- `label(ax, x, y, text, color, theme, ha="left", va="center", fontsize=12, bold=True, italic=False, pad=1.6)`
  Dibuja texto **siempre protegido con `halo(theme)`** (`BG[theme]` opaco al 90%: `#faf8f1` en light, `#0a0f1a` en dark). Úsala para cualquier etiqueta dentro del área del gráfico.
- `end_label(ax, x, y, text, color, ha=None, fontsize=12)`
  Etiqueta directa al extremo de una curva. Asigna `gid='end-label'`, por lo que `overlap.py` la exime de la distancia contra trazos (pero **sí** verifica choque contra marcadores y contra otros textos).
- `smart_label(ax, x, y, text, color, theme, r=0.35, order=None, fontsize=12, bold=True, va="center", pad=1.6)`
  Prueba 8 posiciones en brújula alrededor de `(x, y)` a distancia `r` y elige la primera sin colisiones (texto-texto, texto-marcador ni texto-trazo).
- `fit_margins(ax, pad=0.06)`
  Expande `xlim`/`ylim` para que ninguna etiqueta toque el borde de la figura. **Regla estricta:** llamar `fit_margins(ax)` **antes** de `smart_label()` si se usan ambos.

### Funciones Geométricas y de Flujo
- `shade(ax, x, y1, y2, theme, role, where=None)` y `span(ax, xmin, xmax, theme, role)`
  Rellenos sólidos entre curvas o franjas verticales en `zorder=1`.
- `gap_caps(ax, x, y1, y2, color, cap=0.25, lw=2.2, zorder=5)`
  Segmento vertical con remates horizontales para medir brechas (Jensen, impuestos, primas).
- `flow(ax, xy, xytext, color, lw=2.0, dashed=False, head=True)`
  Flecha **recta** por defecto. Si un flujo dobla, el carril va sin punta (`head=False`) y la dirección la da el conector final (`head=True`). Toda flecha debe nacer y morir anclada a un elemento (punto, curva o eje).

---

## 3. Cómo Funciona el Detector de Colisiones (`figures/overlap.py`)

El comando `python figures/check_figures.py <id>` renderiza cada figura en **ambos temas (`light` y `dark`)** sobre `FigureCanvasAgg` y mide las cajas reales en píxeles:

1. **`ERROR` (bloquea el gate con exit code 1):**
   - `texto-texto`: dos cajas de texto se solapan (con margen `TEXT_PAD = 2.0 px`).
   - `texto-punto`: una etiqueta invade un marcador circular (radio $\times 0.5$).
   - `recorte`: una etiqueta se sale del `fig.bbox` (`xlim`/`ylim` sin aire suficiente).
2. **`AVISO` (`texto-trazo`, revisión obligatoria):**
   - La caja de una etiqueta (que no sea `end-label`) toca un trazo con `LINE_TOUCH = 1.0 px`.
   - **Objetivo de calidad en Ecoudea:** dejar cada nueva figura con **0 errores y 0 avisos**.

---

## 4. Solución a los 5 Errores Más Frecuentes

| Problema Detectado | Causa Técnica | Solución Exacta |
| :--- | :--- | :--- |
| **`end_label` pisa el marcador final** | Si `x` está cerca de `xlim[1]` y `ha=None`, `end_label` elige `ha="right"` y el texto crece hacia la izquierda encima del punto. | Pasar explícitamente `ha="left"` en `end_label(ax, x_end, y, ..., ha="left")` y dar suficiente aire en `ax.set_xlim(..., x_max)`. |
| **Etiqueta junto a tangencia da `aviso texto-trazo`** | En una tangencia se juntan 2 trazos; colocar texto arriba-derecha o abajo-derecha suele tocar una de las dos curvas. | Ubicar el texto en el **cono abierto** entre curvas (p. ej. arriba del óptimo o a la izquierda si ambas caen a la derecha) o aumentar `r` en `smart_label()`. |
| **Etiqueta cerca de `axhline` / `axvline` da aviso** | Colocar `r=0` o `b̄` pegado a su línea horizontal con `va="bottom"` hace que el borde inferior toque la línea. | Separar ligeramente (`y + 0.03 * y_range`), alejar en `x` de marcadores cercanos o usar `end_label(..., ha="left")` al borde derecho. |
| **Texto fuera de la figura (`recorte`)** | `end_label` muy largo sin ampliar `xlim`, o `ylabel` muy alto. | Ampliar `ax.set_xlim` / `ax.set_ylim` o llamar `fit_margins(ax, pad=0.06)`. |
| **Etiquetas de ticks chocan con ejes** | Números genéricos saturando el eje junto a símbolos del modelo. | Usar `pure_axes()` con solo los puntos teóricos clave o ticks espaciados limpiamente. |

---

## 5. Checklist Pre-Entrega de Cualquier Figura

- [ ] Importa desde `style.py` (`setup_eco`, `ROLES`, `TINTS`, `label`/`end_label`/`smart_label`, `save`).
- [ ] Sin `alpha` en rellenos (`shade`/`span` con `TINTS`).
- [ ] Sin `plt.legend()` en diagramas teóricos ($\le 4$ curvas); todas las curvas etiquetadas directamente.
- [ ] Puntos de tangencia, mínimos, raíces y asíntotas calculados analítica o numéricamente (dejando la cuenta en comentario).
- [ ] Probado en `light` y `dark` mediante `python figures/check_figures.py <id>` con resultado **`0 errores, 0 avisos`**.
