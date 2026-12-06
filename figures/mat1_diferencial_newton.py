"""Aproximacion diferencial (Delta y vs dy) y metodo de Newton (Matematicas I, Clase 09)."""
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

    # Panel 1: Zoom diferencial en f(x) = 0.35*x^2 + 0.5, a = 1.2, dx = 1.2
    x1 = np.linspace(0.4, 3.0, 120)
    f1 = lambda u: 0.35 * u ** 2 + 0.5
    a, dx = 1.2, 1.2
    fa = f1(a)
    dy = 0.7 * a * dx
    f_end = f1(a + dx)

    ax1.plot(x1, f1(x1), color=ROLES["c1"], lw=2.6, zorder=3)
    xt = np.linspace(0.6, 2.7, 60)
    ax1.plot(xt, fa + 0.7 * a * (xt - a), color=accent(theme), lw=2.2, zorder=4)
    ax1.plot([a, a + dx, a + dx], [fa, fa, f_end], color=t["muted"], lw=1.4, ls="--", zorder=2)
    ax1.plot(a, fa, "o", ms=8, color=accent(theme), zorder=6)
    ax1.plot(a + dx, fa + dy, "o", ms=7, color=accent(theme), zorder=6)
    ax1.plot(a + dx, f_end, "o", ms=7, color=ROLES["c1"], zorder=6)

    label(ax1, 1.8, 0.72, "dx = Delta x", t["muted"], theme, ha="center", fontsize=9.2)
    label(ax1, 2.52, fa + 0.5 * dy, "dy", accent(theme), theme, ha="left", fontsize=9.8)
    label(ax1, 2.4, f_end + 0.85, "Delta y - dy", ROLES["alt"], theme, ha="center", fontsize=9.0)
    ax1.set_xlim(0.3, 3.2)
    ax1.set_ylim(0.3, 3.6)
    pure_axes(ax1, [a, a + dx], ["a", "a+dx"], [], [], xlabel="x", ylabel="y")

    # Panel 2: Metodo de Newton en f(x) = x^2 - 2 desde x0 = 2.6 -> x1 -> x2 -> sqrt(2)
    f2 = lambda u: u ** 2 - 2.0
    fp2 = lambda u: 2.0 * u
    x2 = np.linspace(0.8, 2.8, 120)
    ax2.plot(x2, f2(x2), color=ROLES["c1"], lw=2.6, zorder=3)
    ax2.plot([0.8, 2.8], [0.0, 0.0], color=t["muted"], lw=1.4, ls=":", zorder=1)

    xk = 2.6
    for idx in range(2):
        yk = f2(xk)
        xnext = xk - yk / fp2(xk)
        ax2.plot([xk, xk], [0.0, yk], color=t["muted"], lw=1.2, ls=":", zorder=2)
        ax2.plot([xk, xnext], [yk, 0.0], color=ROLES["alt"], lw=1.9, ls="--", zorder=4)
        ax2.plot(xk, yk, "o", ms=7, color=ROLES["alt"], zorder=6)
        xk = xnext
    ax2.plot(np.sqrt(2.0), 0.0, "o", ms=9, color=accent(theme), zorder=6)
    label(ax2, np.sqrt(2.0), -0.85, "Raiz c", accent(theme), theme, ha="center", fontsize=9.6)
    label(ax2, 2.55, -0.65, "x0", ROLES["alt"], theme, ha="center", fontsize=9.4)
    ax2.set_xlim(0.8, 2.85)
    ax2.set_ylim(-1.6, 5.5)
    pure_axes(ax2, [np.sqrt(2.0), 2.6], ["c", "x0"], [0.0], ["0"], xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/diferencial-newton", theme=th, outdir="public/assets/figures")
