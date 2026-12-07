"""Desigualdad con valor absoluto y = |2x - 3| frente a y = 5 (Matematicas I, Clase 05A)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, project, label, span


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # |2x - 3| < 5 <=> -5 < 2x - 3 < 5 <=> -1 < x < 4
    x = np.linspace(-2.5, 5.5, 300)
    y = np.abs(2.0 * x - 3.0)

    span(ax, -1.0, 4.0, theme, "save")
    ax.plot(x, y, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot([-2.5, 5.5], [5.0, 5.0], color=ROLES["alt"], lw=2.0, ls="--", zorder=3)

    ax.plot(-1.0, 5.0, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot(4.0, 5.0, "o", ms=9, color=accent(theme), zorder=6)
    project(ax, -1.0, 5.0, theme)
    project(ax, 4.0, 5.0, theme)

    label(ax, 1.5, 1.8, "y = |2x - 3|", ROLES["c1"], theme, ha="center", fontsize=10.2)
    label(ax, -1.8, 5.55, "y = 5", ROLES["alt"], theme, ha="center", fontsize=10.0)
    label(ax, 1.5, 6.4, "Solucion |2x - 3| < 5: (-1, 4)", accent(theme), theme, ha="center", fontsize=10.2)

    ax.set_xlim(-2.6, 5.6)
    ax.set_ylim(0.0, 8.2)
    pure_axes(ax, [-1.0, 1.5, 4.0], ["-1", "3/2", "4"], [0.0, 5.0], ["0", "5"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/valor-absoluto-recta", theme=th, outdir="public/assets/figures")
