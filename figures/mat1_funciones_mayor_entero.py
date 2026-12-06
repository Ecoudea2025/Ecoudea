"""Prueba de la recta vertical y funcion mayor entero y = floor(x) (Matematicas I, Clase 05)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, accent, pure_axes, label, save


def draw(theme):
    t = THEMES[theme]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.4), facecolor="none")
    fig.subplots_adjust(wspace=0.28)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")

    # Panel 1: curva que falla la recta vertical (x = y^2 - 1)
    y = np.linspace(-2.1, 2.1, 200)
    x = y ** 2 - 1.0
    ax1.plot(x, y, color=ROLES["c1"], lw=2.6, zorder=3)
    ax1.plot([1.25, 1.25], [-2.2, 2.2], color=ROLES["alt"], lw=2.0, ls="--", zorder=4)
    ax1.plot(1.25, 1.5, "o", ms=8, color=ROLES["alt"], zorder=6)
    ax1.plot(1.25, -1.5, "o", ms=8, color=ROLES["alt"], zorder=6)
    label(ax1, 1.55, 2.48, "Dos cortes: no es funcion", ROLES["alt"], theme, ha="left", fontsize=9.5)
    label(ax1, 0.2, -1.9, "x = y^2 - 1", ROLES["c1"], theme, ha="center", fontsize=10.0)
    ax1.set_xlim(-1.4, 5.2)
    ax1.set_ylim(-2.4, 2.85)
    pure_axes(ax1, [-1, 1.25], ["-1", "x0"], [-1.5, 1.5], ["-y0", "y0"], xlabel="x", ylabel="y")

    # Panel 2: funcion mayor entero floor(x) en [-2, 4]
    for k in range(-2, 4):
        ax2.plot([k, k + 1], [k, k], color=ROLES["c2"], lw=2.6, zorder=3)
        ax2.plot(k, k, "o", ms=7, color=ROLES["c2"], zorder=5)
        ax2.plot(k + 1, k, "o", ms=7, mfc=("#f9f7f0" if theme == "light" else "#0b1218"), mec=ROLES["c2"], mew=2.0, zorder=5)

    label(ax2, -0.2, 3.48, "y = floor(x) (mayor entero)", ROLES["c2"], theme, ha="center", fontsize=10.2)
    ax2.set_xlim(-2.4, 4.4)
    ax2.set_ylim(-2.6, 3.8)
    pure_axes(ax2, [-2, -1, 0, 1, 2, 3, 4], ["-2", "-1", "0", "1", "2", "3", "4"],
              [-2, -1, 0, 1, 2, 3], ["-2", "-1", "0", "1", "2", "3"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/funciones-mayor-entero", theme=th, outdir="public/assets/figures")
