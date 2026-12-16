# -*- coding: utf-8 -*-
"""Solow diagrama fundamental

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
    fig, ax = setup_eco(theme, figsize=(7.4, 4.6))
    t = THEMES[theme]
    s, A, alpha, nd = 0.32, 2.3, 0.40, 0.16
    k_star = (s * A / nd) ** (1.0 / (1.0 - alpha))  # (4.6)^(5/3) = 12.72
    y_star = A * (k_star ** alpha)                  # = 6.36
    sy_star = s * y_star                            # = nd*k_star = 2.04

    # Las curvas terminan un poco más allá de k*: el cruce (y su marcador)
    # debe caer DENTRO de los trazos, no flotando a la derecha de su final.
    k = np.linspace(0.0, 13.4, 400)
    y = A * (k ** alpha)
    sy = s * y
    dep = nd * k

    # Sombreado suave entre sy y dep en [0, k_star]
    shade(ax, k, sy, dep, theme, "save", where=(k <= k_star))

    ax.plot(k, y, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot(k, sy, color=ROLES["c2"], lw=2.8, zorder=4)
    ax.plot(k, dep, color=t["muted"], lw=2.3, zorder=3)

    # Etiquetas al borde derecho, fuera de los trazos (regla 7): y en su
    # extremo; sy y (n+δ)k se abren arriba/abajo porque en ese tramo casi
    # coinciden y compartir altura las pisaría.
    end_label(ax, 13.7, y[-1] + 0.20, "y = Ak^α", ROLES["c1"], ha="left",
              fontsize=11.5).set_zorder(6)
    end_label(ax, 13.7, dep[-1] + 0.30, "(n + δ)k", t["muted"], ha="left",
              fontsize=11.5).set_zorder(6)
    end_label(ax, 13.7, sy[-1] - 0.28, "sy = sAk^α", ROLES["c2"], ha="left",
              fontsize=11.5).set_zorder(6)

    project(ax, k_star, y_star, theme)
    ax.plot([0, k_star], [sy_star, sy_star], linestyle=":", lw=1.2, color=t["muted"], alpha=0.8)

    # Consumo c* como brecha vertical en k*
    gap_caps(ax, k_star, sy_star, y_star, accent(theme), theme, cap=0.28, lw=2.3)
    label(ax, k_star - 0.35, 0.5 * (y_star + sy_star), "c* = y* − sy*",
          accent(theme), theme, ha="right", va="center", fontsize=11)
    ax.texts[-1].set_zorder(6)

    ax.plot(k_star, sy_star, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot(k_star, y_star, "o", ms=7.5, color=ROLES["c1"], zorder=6)

    # Flechas de convergencia sobre el eje horizontal: ambas apuntan a k*
    # (k̇ > 0 por la izquierda, k̇ < 0 por la derecha). La etiqueta va por
    # encima del carril y donde (n+δ)k ya no la cruza.
    flow(ax, (k_star - 1.2, 0.18), (2.2, 0.18), ROLES["budget"], lw=2.1)
    label(ax, 7.6, 0.55, "k̇ > 0", ROLES["budget"], theme, ha="center", va="bottom", fontsize=10.5)
    ax.texts[-1].set_zorder(6)

    flow(ax, (k_star + 1.0, 0.18), (k_star + 3.6, 0.18), ROLES["c2"], lw=2.1)
    label(ax, k_star + 2.3, 0.55, "k̇ < 0", ROLES["c2"], theme, ha="center", va="bottom", fontsize=10.5)
    ax.texts[-1].set_zorder(6)

    ax.set_xlim(0, 17.6)
    ax.set_ylim(0, 7.3)
    pure_axes(ax, [k_star], ["k*"], [sy_star, y_star], ["sy*", "y*"],
              xlabel="k (capital por trabajador)", ylabel="")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-diagrama-fundamental", theme=th, outdir=OUTDIR)
