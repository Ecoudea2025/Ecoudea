# -*- coding: utf-8 -*-
"""Solow funcion produccion inada

Figura de macroeconomia (Solow-Swan). Genera light + dark.
"""
import sys

sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, setup_grid, save, ROLES, THEMES, accent,
    pure_axes, end_label, project, label, gap_caps, shade, span, flow,
)

OUTDIR = "public/assets/figures"

def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.4))
    t = THEMES[theme]
    A, alpha = 2.2, 0.38
    k = np.linspace(0.01, 10.0, 400)
    y = A * (k ** alpha)

    ax.plot(k, y, color=ROLES["c1"], lw=2.9, zorder=4)
    end_label(ax, 10.15, y[-1], "y = f(k) = Ak^α", ROLES["c1"], ha="left", fontsize=11.5)

    # Dos puntos k1 < k2 con tangentes para ilustrar PMgK decreciente
    k1, k2 = 1.2, 6.2
    y1, y2 = A * (k1 ** alpha), A * (k2 ** alpha)
    m1 = alpha * A * (k1 ** (alpha - 1))
    m2 = alpha * A * (k2 ** (alpha - 1))

    dx1 = np.linspace(0.3, 2.5, 50)
    dx2 = np.linspace(4.2, 8.5, 50)
    ax.plot(dx1, y1 + m1 * (dx1 - k1), color=ROLES["c2"], lw=1.8, linestyle="--", zorder=3)
    ax.plot(dx2, y2 + m2 * (dx2 - k2), color=ROLES["budget"], lw=1.8, linestyle="--", zorder=3)

    project(ax, k1, y1, theme)
    project(ax, k2, y2, theme)
    ax.plot(k1, y1, "o", ms=8, color=ROLES["c2"], zorder=6)
    ax.plot(k2, y2, "o", ms=8, color=ROLES["budget"], zorder=6)

    # Etiqueta de la tangente en k1 en el aire superior-izquierdo: la caja
    # (0.35..2.90, 3.65..4.36) queda por encima de la curva (max 3.30 en
    # x=2.9) y de la tangente (max 3.33 en x=2.5), sin rozar ninguna.
    label(ax, 0.35, 3.65, "f'(k₁) alta\n(k pequeño)", ROLES["c2"], theme,
          ha="left", va="bottom", fontsize=10.5)
    label(ax, k2 - 0.1, y2 + 0.55, "f'(k₂) baja\n(k grande)", ROLES["budget"], theme,
          ha="center", va="bottom", fontsize=10.5)

    # Condiciones de Inada. La de 0 va a la derecha de la guía punteada de
    # k1 (x=1.2), donde ningún trazo la cruza.
    label(ax, 1.45, 0.45, "Inada en 0:\nlim f'(k) = ∞", t["muted"], theme,
          ha="left", va="center", fontsize=10)
    label(ax, 8.4, 2.2, "Inada en ∞:\nlim f'(k) = 0", t["muted"], theme,
          ha="center", va="center", fontsize=10)

    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.2)
    pure_axes(ax, [k1, k2], ["k₁", "k₂"], [y1, y2], ["f(k₁)", "f(k₂)"],
              xlabel="k (capital por trabajador)", ylabel="y (producto por trabajador)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-funcion-produccion-inada", theme=th, outdir=OUTDIR)
