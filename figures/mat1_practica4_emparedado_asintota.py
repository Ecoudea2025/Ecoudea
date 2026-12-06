"""Teorema del emparedado y asintotas horizontales +-5 (Matematicas I, Clase 07 y Practica 04)."""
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

    # Panel 1: y = x^2 * sen(1/x) acotada por +-x^2
    x1 = np.linspace(-1.1, -0.015, 300)
    x2 = np.linspace(0.015, 1.1, 300)
    xc = np.linspace(-1.1, 1.1, 200)
    ax1.plot(xc, xc ** 2, color=ROLES["c2"], lw=1.8, ls="--", zorder=2)
    ax1.plot(xc, -(xc ** 2), color=ROLES["c2"], lw=1.8, ls="--", zorder=2)
    ax1.plot(x1, (x1 ** 2) * np.sin(1.0 / x1), color=ROLES["c1"], lw=2.0, zorder=3)
    ax1.plot(x2, (x2 ** 2) * np.sin(1.0 / x2), color=ROLES["c1"], lw=2.0, zorder=3)
    ax1.plot(0.0, 0.0, "o", ms=8, color=accent(theme), zorder=6)
    label(ax1, 0.65, 1.05, "+x^2", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax1, 0.65, -1.05, "-x^2", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax1, -0.62, 1.12, "x^2*sen(1/x)", ROLES["c1"], theme, ha="center", fontsize=9.6)
    ax1.set_xlim(-1.15, 1.15)
    ax1.set_ylim(-1.35, 1.35)
    pure_axes(ax1, [-1, 0, 1], ["-1", "0", "1"], [-1, 0, 1], ["-1", "0", "1"], xlabel="x", ylabel="y")

    # Panel 2: y = 5x / sqrt(x^2 + 4) con asintotas y = +-5
    xr = np.linspace(-12, 12, 300)
    yr = 5.0 * xr / np.sqrt(xr ** 2 + 4.0)
    ax2.plot(xr, yr, color=ROLES["c1"], lw=2.6, zorder=3)
    ax2.plot([-12.5, 12.5], [5.0, 5.0], color=ROLES["alt"], lw=1.8, ls="--", zorder=2)
    ax2.plot([-12.5, 12.5], [-5.0, -5.0], color=ROLES["alt"], lw=1.8, ls="--", zorder=2)
    label(ax2, -6.5, 5.55, "y = 5 (x -> +inf)", ROLES["alt"], theme, ha="center", fontsize=9.5)
    label(ax2, 6.5, -5.65, "y = -5 (x -> -inf)", ROLES["alt"], theme, ha="center", fontsize=9.5)
    ax2.set_xlim(-12.5, 12.5)
    ax2.set_ylim(-6.5, 6.5)
    pure_axes(ax2, [-10, 0, 10], ["-10", "0", "10"], [-5, 0, 5], ["-5", "0", "5"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/emparedado-asintotas", theme=th, outdir="public/assets/figures")
