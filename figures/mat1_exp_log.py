"""Crecimiento vs decaimiento exponencial y simetria e^x con ln(x) (Matematicas I, Clase 06)."""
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

    # Panel 1: 2^x vs (1/2)^x pasando por (0, 1)
    x = np.linspace(-2.5, 2.5, 200)
    ax1.plot(x, 2.0 ** x, color=ROLES["c1"], lw=2.6, zorder=3)
    ax1.plot(x, 0.5 ** x, color=ROLES["c2"], lw=2.6, zorder=3)
    ax1.plot(0.0, 1.0, "o", ms=8, color=accent(theme), zorder=6)
    label(ax1, 1.05, 5.25, "b^x (b > 1)", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax1, -1.05, 5.25, "b^x (0 < b < 1)", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax1, 0.0, 0.35, "(0, 1)", accent(theme), theme, ha="center", fontsize=9.5)
    ax1.set_xlim(-2.6, 2.6)
    ax1.set_ylim(0.0, 5.8)
    pure_axes(ax1, [-2, 0, 2], ["-2", "0", "2"], [1, 2, 4], ["1", "2", "4"], xlabel="x", ylabel="y")

    # Panel 2: e^x y ln(x) simetricas respecto a y = x
    xe = np.linspace(-2.0, 1.55, 150)
    xl = np.linspace(0.08, 4.5, 150)
    ax2.plot([-2.0, 4.5], [-2.0, 4.5], color=t["muted"], lw=1.4, ls=":", zorder=1)
    ax2.plot(xe, np.exp(xe), color=ROLES["c1"], lw=2.6, zorder=3)
    ax2.plot(xl, np.log(xl), color=accent(theme), lw=2.6, zorder=3)
    ax2.plot(0.0, 1.0, "o", ms=7, color=ROLES["c1"], zorder=5)
    ax2.plot(1.0, 0.0, "o", ms=7, color=accent(theme), zorder=5)
    label(ax2, 0.5, 3.6, "y = e^x", ROLES["c1"], theme, ha="center", fontsize=10.0)
    label(ax2, 3.4, 0.7, "y = ln(x)", accent(theme), theme, ha="center", fontsize=10.0)
    ax2.set_aspect("equal")
    ax2.set_xlim(-2.2, 4.6)
    ax2.set_ylim(-2.2, 4.6)
    pure_axes(ax2, [1, 3], ["1", "3"], [1, 3], ["1", "3"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/exp-log", theme=th, outdir="public/assets/figures")
