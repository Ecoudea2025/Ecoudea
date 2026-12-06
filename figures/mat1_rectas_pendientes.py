"""Pendiente constante por semejanza y rectas perpendiculares (Matematicas I, Clase 04)."""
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

    # Panel 1: triángulos semejantes en y = 0.6x + 0.8
    x = np.linspace(0.3, 5.2, 100)
    ax1.plot(x, 0.6 * x + 0.8, color=ROLES["c1"], lw=2.6, zorder=3)
    # Triangulo 1: (1, 1.4) -> (2.5, 1.4) -> (2.5, 2.3)
    ax1.plot([1.0, 2.5, 2.5], [1.4, 1.4, 2.3], color=ROLES["c2"], lw=1.8, ls="--", zorder=4)
    # Triangulo 2: (2.8, 2.48) -> (4.8, 2.48) -> (4.8, 3.68)
    ax1.plot([2.8, 4.8, 4.8], [2.48, 2.48, 3.68], color=accent(theme), lw=1.8, ls="--", zorder=4)
    for px, py in [(1.0, 1.4), (2.5, 2.3), (2.8, 2.48), (4.8, 3.68)]:
        ax1.plot(px, py, "o", ms=7, color=t["fg"], zorder=5)

    label(ax1, 1.75, 1.05, "dx", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax1, 2.75, 1.85, "dy", ROLES["c2"], theme, ha="left", fontsize=9.8)
    label(ax1, 3.8, 2.12, "dx'", accent(theme), theme, ha="center", fontsize=9.8)
    label(ax1, 5.05, 3.08, "dy'", accent(theme), theme, ha="left", fontsize=9.8)
    label(ax1, 2.2, 3.9, "m = dy/dx = dy'/dx'", ROLES["c1"], theme, ha="center", fontsize=10.2)
    ax1.set_xlim(0.0, 5.8)
    ax1.set_ylim(0.2, 4.5)
    pure_axes(ax1, [], [], [], [], xlabel="x", ylabel="y")

    # Panel 2: L1: y = (4/3)x + 2, L2: y = -(3/4)x - 3
    # Interseccion: (4/3)x + 2 = -(3/4)x - 3 => (25/12)x = -5 => x = -2.4, y = -1.2
    xr = np.linspace(-4.2, 2.2, 100)
    ax2.plot(xr, (4.0 / 3.0) * xr + 2.0, color=ROLES["c1"], lw=2.6, zorder=3)
    ax2.plot(xr, -(3.0 / 4.0) * xr - 3.0, color=ROLES["alt"], lw=2.6, zorder=3)
    ax2.plot(-2.4, -1.2, "o", ms=9, color=accent(theme), zorder=6)
    ax2.plot(0.0, -3.0, "o", ms=8, color=ROLES["alt"], zorder=5)

    label(ax2, -0.4, 3.8, "L1: y = (4/3)x + 2", ROLES["c1"], theme, ha="right", fontsize=9.6)
    label(ax2, 2.0, -2.5, "L2: y = -(3/4)x - 3", ROLES["alt"], theme, ha="center", fontsize=9.6)
    label(ax2, -3.4, 0.85, "90 deg\nm1*m2 = -1", accent(theme), theme, ha="center", fontsize=9.5)

    ax2.set_xlim(-4.5, 3.8)
    ax2.set_ylim(-5.2, 5.0)
    pure_axes(ax2, [-2.4, 0.0], ["-2.4", "0"], [-3.0, -1.2, 2.0], ["-3", "-1.2", "2"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/rectas-pendientes", theme=th, outdir="public/assets/figures")
