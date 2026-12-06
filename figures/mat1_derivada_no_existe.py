"""Puntos donde no existe la derivada: esquina |x| y tangente vertical x^(1/3) (Matematicas I, Clase 08)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, accent, pure_axes, label, save


def draw(theme):
    t = THEMES[theme]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.3), facecolor="none")
    fig.subplots_adjust(wspace=0.28)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")

    # Panel 1: f(x) = |x| (esquina en x=0)
    x1 = np.linspace(-2.5, 2.5, 200)
    ax1.plot(x1, np.abs(x1), color=ROLES["c1"], lw=2.6, zorder=3)
    ax1.plot(0.0, 0.0, "o", ms=9, color=accent(theme), zorder=6)
    label(ax1, -1.55, 2.15, "m = -1", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax1, 1.55, 2.15, "m = +1", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax1, 0.0, 1.35, "Esquina (0, 0)", accent(theme), theme, ha="center", fontsize=9.8)
    ax1.set_xlim(-2.6, 2.6)
    ax1.set_ylim(-0.3, 2.8)
    pure_axes(ax1, [-2, 0, 2], ["-2", "0", "2"], [0, 1, 2], ["0", "1", "2"], xlabel="x", ylabel="|x|")

    # Panel 2: f(x) = x^(1/3) (tangente vertical en x=0)
    x2 = np.linspace(-2.5, 2.5, 300)
    y2 = np.sign(x2) * (np.abs(x2) ** (1.0 / 3.0))
    ax2.plot(x2, y2, color=ROLES["c2"], lw=2.6, zorder=3)
    ax2.plot([0.0, 0.0], [-1.5, 1.5], color=ROLES["alt"], lw=2.0, ls="--", zorder=4)
    ax2.plot(0.0, 0.0, "o", ms=9, color=accent(theme), zorder=6)
    label(ax2, 0.45, -1.15, "Tangente vertical x = 0", ROLES["alt"], theme, ha="left", fontsize=9.6)
    ax2.set_xlim(-2.6, 2.6)
    ax2.set_ylim(-1.6, 1.6)
    pure_axes(ax2, [-2, 0, 2], ["-2", "0", "2"], [-1, 0, 1], ["-1", "0", "1"], xlabel="x", ylabel="x^(1/3)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/derivada-no-existe", theme=th, outdir="public/assets/figures")
