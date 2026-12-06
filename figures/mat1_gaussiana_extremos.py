"""Puntos con tangente horizontal de y = 3*x^2*exp(-x^2) (Matematicas I, Clase 08)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.6))

    x = np.linspace(-2.8, 2.8, 300)
    y = 3.0 * (x ** 2) * np.exp(-(x ** 2))
    ym = 3.0 * np.exp(-1.0)

    ax.plot(x, y, color=ROLES["c1"], lw=2.8, zorder=3)
    ax.plot([-1.45, -0.55], [ym, ym], color=accent(theme), lw=2.0, ls="--", zorder=4)
    ax.plot([0.55, 1.45], [ym, ym], color=accent(theme), lw=2.0, ls="--", zorder=4)

    for px, py in [(-1.0, ym), (0.0, 0.0), (1.0, ym)]:
        ax.plot(px, py, "o", ms=9, color=accent(theme), zorder=6)

    label(ax, -1.0, ym + 0.16, "Max (-1, 3/e)", accent(theme), theme, ha="center", fontsize=9.8)
    label(ax, 1.0, ym + 0.16, "Max (1, 3/e)", accent(theme), theme, ha="center", fontsize=9.8)
    label(ax, 0.0, 0.78, "Min (0, 0)", accent(theme), theme, ha="center", fontsize=9.8)

    ax.set_xlim(-2.9, 2.9)
    ax.set_ylim(-0.15, 1.45)
    pure_axes(ax, [-2, -1, 0, 1, 2], ["-2", "-1", "0", "1", "2"], [0, ym], ["0", "3/e"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/gaussiana-extremos", theme=th, outdir="public/assets/figures")
