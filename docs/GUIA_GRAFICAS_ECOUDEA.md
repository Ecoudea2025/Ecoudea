# Guía Maestra de Creación de Gráficas para Ecoudea

Esta guía define el estándar completo, riguroso y reproducible para **analizar archivos `.md` de clases en `D:\Ecoudea-master`**, proponer gráficas de alto valor pedagógico y producirlas en **SVG dual (`light` y `dark`) con cero solapamientos**.

> **Documentos complementarios obligatorios:**
> - **Qué gráfica crear según el concepto:** [`docs/graficas/taxonomia_y_patrones.md`](graficas/taxonomia_y_patrones.md)
> - **Cómo programarla sin solapamientos (`style.py` y `overlap.py`):** [`docs/graficas/reglas_anti_solapamiento_y_estilo.md`](graficas/reglas_anti_solapamiento_y_estilo.md)

---

## 1. Filosofía: Gráficas que Revelan Mecanismos Profundos

En Ecoudea, una gráfica nunca es un adorno ni una repetición literal de una ecuación. Debe existir porque **hace visible algo que el álgebra sola esconde**:

- **Convergencia vs. divergencia:** Cuando $\rho = \frac{1+r}{1+g} < 1$ la economía crece más rápido que la deuda y la razón deuda/PIB converge a $\bar{b}$, mientras que con $\rho > 1$ explota.
- **Tangencias y óptimos:** Por qué en el equilibrio intertemporal la pendiente de la curva de indiferencia iguala exactamente a $-(1+r)$.
- **Rotaciones y choques:** Qué cambia cuando sube $r$ alrededor de la dotación pivote $W$ (efecto sustitución vs. riqueza).
- **Concavidad / convexidad:** Por qué suavizar el consumo domina a los consumos extremos (cuerda sobre $u^1$ alcanzando $u^2$) o por qué $u(E[C]) > E[u(C)]$.
- **Umbrales de régimen:** Dónde ocurre un cambio cualitativo (exclusión crediticia en $p^*$, inversión positiva en $q > 1$).

### Filtro Anti-Saturación (Cuándo NO hacer una gráfica)
- **No graficar** definiciones algebraicas elementales (ej. $\beta = \frac{1}{1+\rho}$ por sí sola), pasos intermedios de despeje de un Lagrangiano ni identidades contables obvias.
- **Sí graficar** el comportamiento dinámico, la sensibilidad paramétrica o la geometría de optimización que unifica varios párrafos de la clase.

---

## 2. Flujo de Trabajo en 6 Pasos (`.md` $\to$ Producción Web)

### Paso 1: Lectura Profunda del `.md`
Al recibir uno o varios archivos en `src/content/classes/*.md`:
1. Identificar el objetivo central de la clase y sus ecuaciones clave.
2. Detectar puntos de quiebre conceptual donde una visualización aclara:
   - un **régimen o condición de convergencia** ($\rho < 1$ vs $\rho > 1$),
   - un **óptimo o tangencia** ($RMS = 1+r$),
   - una **estática comparativa** ($\Delta r, \Delta A, \Delta \delta$),
   - o una **comparación de sensibilidad paramétrica** ($\sigma \in \{0.2, 1.0, 2.2\}$).

### Paso 2: Selección de Patrón en la Taxonomía
Consultar [`docs/graficas/taxonomia_y_patrones.md`](graficas/taxonomia_y_patrones.md) para clasificar cada figura propuesta en una de las 5 categorías (Dinámica/Convergencia, Optimización/Tangencias, Curvatura/Umbrales, Equilibrio General/Clásica, Flujos/Empíricos) y anotar sus **invariantes matemáticos**.

### Paso 3: Derivación Analítica Previa
Antes de escribir código de Matplotlib:
- Resolver en papel/Python los puntos exactos de tangencia, mínimos, raíces e intersecciones.
- Verificar dominios y evitar singularidades (ej. nunca evaluar $\ln(x)$ o $\frac{1}{1-p}$ en el polo).
- Dejar las cuentas en un comentario dentro del script.

### Paso 4: Implementación con `figures/style.py`
Crear el script en `figures/<curso>_<nombre>.py` siguiendo [`docs/graficas/reglas_anti_solapamiento_y_estilo.md`](graficas/reglas_anti_solapamiento_y_estilo.md).

#### Plantilla Canónica de Script (`figures/<curso>_<nombre>.py`)
```python
"""Descripción breve: qué mecanismo económico muestra y clase correspondiente."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, project, label, end_label, shade, span, flow
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    # 1. Cálculos analíticos exactos (sin ajustar "a ojo")
    # ...

    # 2. Áreas sombreadas con tintas sólidas (zorder=1, SIN alpha en fills)
    # shade(ax, x, y1, y2, theme, "save")

    # 3. Curvas y puntos clave
    # ax.plot(..., color=ROLES["c1"], lw=2.6)
    # ax.plot(x_star, y_star, "o", ms=10, color=accent(theme), zorder=5)

    # 4. Proyecciones y etiquetas protegidas con halo o end_label(..., ha="left")
    # project(ax, x_star, y_star, theme)
    # label(ax, x_lbl, y_lbl, "E*", accent(theme), theme)
    # end_label(ax, x_end, y_end, "etiqueta", ROLES["c1"], ha="left")

    # 5. Límites con aire y ejes puros
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 10.5)
    pure_axes(ax, [], [], [], [], xlabel="Variable X", ylabel="Variable Y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "<curso>/<slug>", theme=th, outdir=OUTDIR_MD)
```

### Paso 5: Registro, Generación y Gate Cero Solapamientos
1. Registrar la figura en [`figures/manifest.json`](file:///D:/Ecoudea-master/figures/manifest.json):
   ```json
   {
     "id": "<curso>/<slug>",
     "script": "figures/<curso>_<nombre>.py",
     "title": "Título descriptivo de la figura",
     "seed": "determinista (sin aleatoriedad)",
     "updated": "YYYY-MM-DD"
   }
   ```
2. Generar los SVGs duales desde `D:\Ecoudea-master`:
   ```powershell
   npm run figures -- <curso>/<slug>
   ```
3. Ejecutar el detector de colisiones en ambos temas:
   ```powershell
   python figures/check_figures.py <curso>/<slug>
   ```
   **Criterio de aceptación:** **`0 errores, 0 avisos`**. Si aparece cualquier `ERROR` (`texto-texto`, `texto-punto`, `recorte`) o `AVISO` (`texto-trazo`), ajustar coordenadas/halos hasta limpiar por completo la salida.

### Paso 6: Integración en el `.md` y Build de Verificación
1. Insertar el bloque HTML estándar inmediatamente después del párrafo o ecuación que explica el concepto:
   ```html
   <figure class="eco-figure">
     <img src="/assets/figures/<curso>/<slug>-light.svg" alt="Descripción clara y accesible del gráfico." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
     <img src="/assets/figures/<curso>/<slug>-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
     <figcaption>Figura: explicación concisa de lo que muestra el diagrama y su lectura económica.</figcaption>
   </figure>
   ```
   *(Regla de lint: `fig-light` debe tener `alt` no vacío; `figcaption` debe iniciar con `Figura: ` sin duplicar `Figura: Figura:`).*
2. Si el bloque incluye tabla numérica complementaria (recomendado en trayectorias temporales o convergencias), añadirla debajo del `<figure>`.
3. Verificar fórmulas y sitio completo:
   ```powershell
   npm run check:math
   npm run build
   ```

---

## 3. Prompt Maestro para Modelos de IA (Modo `.md` $\to$ Gráficas)

Copia y entrega este prompt junto con el archivo `.md` de la clase que deseas enriquecer:

```text
Lee el archivo `.md` de la clase adjunta de Ecoudea y consulta obligatoriamente:
1. `docs/GUIA_GRAFICAS_ECOUDEA.md`
2. `docs/graficas/taxonomia_y_patrones.md`
3. `docs/graficas/reglas_anti_solapamiento_y_estilo.md`
4. `figures/style.py` y `figures/overlap.py`

TU TAREA:
1. Analiza el contenido económico y matemático del `.md` e identifica únicamente las oportunidades donde una gráfica revele un mecanismo profundo (ej. condiciones de convergencia como (1+r)/(1+g) < 1 vs > 1, tangencias óptimas, estática comparativa, concavidad/riesgo o umbrales de régimen). Evita gráficas redundantes o decorativas.
2. Para cada gráfica propuesta:
   - Deriva analíticamente todas las intersecciones, tangencias, mínimos o asíntotas antes de graficar (sin ajustes "a ojo").
   - Escribe el script en `figures/<curso>_<nombre>.py` usando exclusivamente `figures/style.py` (`setup_eco`, `ROLES`, `TINTS`, `shade`/`span`, `label`/`smart_label`/`end_label`, `pure_axes`, `project`, `flow`, `save`).
   - Respeta estrictamente la regla de rellenos sólidos (`TINTS`, sin `alpha` en fills) y las reglas anti-solapamiento.
   - Registra la figura en `figures/manifest.json`, ejecuta `npm run figures -- <id>` y valida con `python figures/check_figures.py <id>` hasta obtener exactamente `0 errores, 0 avisos`.
3. Integra el bloque `<figure class="eco-figure">` en la sección exacta del `.md` (con `fig-light`, `fig-dark`, `alt` descriptivo y `figcaption` empezando por `Figura: `) y ejecuta `npm run check:math` para confirmar que no hay errores de LaTeX/KaTeX.
```
