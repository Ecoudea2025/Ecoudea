"""Limites laterales con salto frente a discontinuidad removible (Matematicas I, Clase 07)."""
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

    # Panel 1: Salto en a = 2 (L- = 1.5, L+ = 3.2)
    xl = np.linspace(0.3, 2.0, 80)
    xr = np.linspace(2.0, 3.8, 80)
    ax1.plot(xl, 0.5 + 0.5 * xl, color=ROLES["c1"], lw=2.6, zorder=3)
    ax1.plot(xr, 2.2 + 0.5 * xr, color=ROLES["c2"], lw=2.6, zorder=3)
    ax1.plot([2.0, 2.0], [0.0, 3.2], color=t["muted"], lw=1.3, ls=":", zorder=2)
    ax1.plot(2.0, 1.5, "o", ms=8, mfc=("#f9f7f0" if theme == "light" else "#0b1218"), mec=ROLES["c1"], mew=2.2, zorder=5)
    ax1.plot(2.0, 3.2, "o", ms=8, color=ROLES["c2"], zorder=5)
    label(ax1, 1.4, 2.15, "L- = 1.5", ROLES["c1"], theme, ha="right", fontsize=9.8)
    label(ax1, 3.1, 4.15, "L+ = 3.2", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax1, 1.05, 0.45, "No existe lim", ROLES["alt"], theme, ha="center", fontsize=9.8)
    ax1.set_xlim(0.2, 4.0)
    ax1.set_ylim(0.0, 4.4)
    pure_axes(ax1, [2.0], ["a"], [1.5, 3.2], ["L-", "L+"], xlabel="x", ylabel="f(x)")

    # Panel 2: Hueco removible en a = 2 (L- = L+ = 2.2, f(2) = 3.5)
    x = np.linspace(0.3, 3.8, 120)
    ax2.plot(x, 1.2 + 0.5 * x, color=ROLES["c1"], lw=2.6, zorder=3)
    ax2.plot([2.0, 2.0], [0.0, 3.5], color=t["muted"], lw=1.3, ls=":", zorder=2)
    ax2.plot(2.0, 2.2, "o", ms=9, mfc=("#f9f7f0" if theme == "light" else "#0b1218"), mec=accent(theme), mew=2.4, zorder=6)
    ax2.plot(2.0, 3.5, "o", ms=8, color=ROLES["alt"], zorder=6)
    label(ax2, 2.25, 1.85, "lim f(x) = L", accent(theme), theme, ha="left", fontsize=9.8)
    label(ax2, 2.25, 3.55, "f(a) != L", ROLES["alt"], theme, ha="left", fontsize=9.8)
    ax2.set_xlim(0.2, 4.0)
    ax2.set_ylim(0.0, 4.4)
    pure_axes(ax2, [2.0], ["a"], [2.2, 3.5], ["L", "f(a)"], xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/limites-laterales", theme=th, outdir="public/assets/figures")
