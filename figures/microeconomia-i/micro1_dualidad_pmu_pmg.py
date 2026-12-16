"""Dualidad del consumidor: PMU y PMG en el óptimo"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/dualidad-pmu-pmg"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    x = np.linspace(2.2, 11, 250)
    ax.plot(x, 36 / x, color=ROLES["alt"], lw=2.6, label="Curva objetivo $\\bar{U} = 36$")
    ax.plot([0, 12], [12, 0], color=ROLES["c1"], lw=2.4, label="Isogasto mínima ($E^* = W = 12$)")
    ax.plot([0, 15], [15, 0], color=t["muted"], lw=1.5, ls="--", label="Isogasto mayor ($E > E^*$)")
    ax.plot([0, 9], [9, 0], color=ROLES["c2"], lw=1.5, ls=":", label="Isogasto insuficiente ($E < E^*$)")
    ax.scatter([6], [6], color=accent(theme), s=80, zorder=5)
    ax.annotate("$x^*(p,W) = x^h(p,\\bar{U}) = (6,6)$", xy=(6, 6), xytext=(6.8, 9.0),
                fontsize=9.5, fontweight="bold", color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"], lw=1.2))
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 15.5)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    fig.suptitle("Dualidad entre maximización de utilidad y minimización del gasto", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
