"""Transformacion paso a paso de sqrt(x) a y = 2 - 2*sqrt(x - 3) (Matematicas I, Clase 05)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))
    t = THEMES[theme]

    x0 = np.linspace(0, 8.5, 200)
    y_base = np.sqrt(x0)
    y_refl = -2.0 * np.sqrt(x0)

    x1 = np.linspace(3.0, 9.0, 200)
    y_final = 2.0 - 2.0 * np.sqrt(x1 - 3.0)

    ax.plot(x0, y_base, color=t["muted"], lw=1.8, ls=":", zorder=2)
    ax.plot(x0, y_refl, color=ROLES["c2"], lw=2.0, ls="--", zorder=2)
    ax.plot(x1, y_final, color=ROLES["c1"], lw=2.8, zorder=4)

    ax.plot(3.0, 2.0, "o", ms=10, color=accent(theme), zorder=6)
    ax.plot(4.0, 0.0, "o", ms=8, color=ROLES["c1"], zorder=6)

    label(ax, 5.5, 2.85, "1. Base: sqrt(x)", t["muted"], theme, ha="center", fontsize=9.8)
    label(ax, 2.0, -4.4, "2. -2*sqrt(x)", ROLES["c2"], theme, ha="left", fontsize=9.8)
    label(ax, 5.8, -0.35, "3. Final: 2 - 2*sqrt(x-3)", ROLES["c1"], theme, ha="left", fontsize=10.2)
    label(ax, 3.0, 2.65, "Vertice (3, 2)", accent(theme), theme, ha="center", fontsize=10.0)
    label(ax, 4.15, 0.55, "(4, 0)", ROLES["c1"], theme, ha="left", fontsize=9.8)

    ax.set_xlim(-0.4, 9.2)
    ax.set_ylim(-5.2, 3.6)
    pure_axes(ax, [0, 3, 4, 7], ["0", "3", "4", "7"], [-4, -2, 0, 2], ["-4", "-2", "0", "2"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/transformaciones-raiz", theme=th, outdir="public/assets/figures")
