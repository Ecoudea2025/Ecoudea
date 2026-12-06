"""Hoja de Descartes x^3 + y^3 = 3xy y cubica f(x) = x^3 - 3x^2 - 9x + 2 (Matematicas I, Practica 05)."""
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

    # Panel 1: Hoja de Descartes parametrizada: x = 3t/(1+t^3), y = 3t^2/(1+t^3)
    t1 = np.linspace(-0.75, 4.5, 400)
    t2 = np.linspace(-4.5, -1.25, 400)
    for tp in (t1, t2):
        denom = 1.0 + tp ** 3
        ax1.plot(3.0 * tp / denom, 3.0 * (tp ** 2) / denom, color=ROLES["c1"], lw=2.4, zorder=3)
    # Tangente en (1.5, 1.5) con m = -1
    xt = np.linspace(0.4, 2.6, 50)
    ax1.plot(xt, 3.0 - xt, color=accent(theme), lw=2.0, ls="--", zorder=4)
    ax1.plot(1.5, 1.5, "o", ms=9, color=accent(theme), zorder=6)
    label(ax1, 1.75, 1.85, "(3/2, 3/2), m = -1", accent(theme), theme, ha="left", fontsize=9.5)
    ax1.set_aspect("equal")
    ax1.set_xlim(-2.2, 2.8)
    ax1.set_ylim(-2.2, 2.8)
    pure_axes(ax1, [0], ["0"], [0], ["0"], xlabel="x", ylabel="y")

    # Panel 2: f(x) = x^3 - 3x^2 - 9x + 2 con (-1, 7), (1, -9), (3, -25)
    xc = np.linspace(-2.5, 4.5, 250)
    yc = xc ** 3 - 3.0 * xc ** 2 - 9.0 * xc + 2.0
    ax2.plot(xc, yc, color=ROLES["c2"], lw=2.6, zorder=3)
    for px, py, txt in [(-1.0, 7.0, "Max (-1, 7)"), (1.0, -9.0, "Inf (1, -9)"), (3.0, -25.0, "Min (3, -25)")]:
        ax2.plot(px, py, "o", ms=8, color=accent(theme), zorder=6)
    label(ax2, -1.0, 11.2, "Max (-1, 7)", accent(theme), theme, ha="center", fontsize=9.4)
    label(ax2, 1.35, -7.5, "Inf (1, -9)", accent(theme), theme, ha="left", fontsize=9.4)
    label(ax2, 3.0, -29.5, "Min (3, -25)", accent(theme), theme, ha="center", fontsize=9.4)
    ax2.set_xlim(-2.6, 4.6)
    ax2.set_ylim(-33.0, 16.0)
    pure_axes(ax2, [-1, 1, 3], ["-1", "1", "3"], [-25, -9, 7], ["-25", "-9", "7"], xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/descartes-cubica", theme=th, outdir="public/assets/figures")
