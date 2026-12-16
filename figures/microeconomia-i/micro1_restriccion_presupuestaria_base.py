"""Geometría de la recta y conjunto presupuestario"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/restriccion-presupuestaria-base"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    poly = Polygon([[0, 0], [10, 0], [0, 12]], closed=True, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1)
    ax.add_patch(poly)
    ax.plot([0, 10], [12, 0], color=ROLES["c1"], lw=2.6, label="Recta $12x_1 + 10x_2 = 120$")
    ax.scatter([0, 10], [12, 0], color=accent(theme), s=60, zorder=5)
    ax.text(2.8, 2.5, "Conjunto\npresupuestario\n$p_1 x_1 + p_2 x_2 \\leq W$", color=ROLES["c1"], fontweight="bold", ha="center", bbox=halo(theme))
    ax.annotate("Pendiente $= -\\frac{p_1}{p_2} = -1.2$", xy=(5, 6), xytext=(5.6, 8.6),
                fontsize=9.5, color=t["fg"], fontweight="bold", bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.text(0.4, 12.6, "$(0, W/p_2) = (0, 12)$", fontsize=9, color=t["fg"], bbox=halo(theme))
    ax.text(10.0, 1.3, "$(10, 0)$", fontsize=9, color=t["fg"], ha="center", bbox=halo(theme))
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 14.5)
    ax.set_xlabel("Bien 1 ($x_1$)")
    ax.set_ylabel("Bien 2 ($x_2$)")
    fig.suptitle("Recta y conjunto presupuestario del consumidor", fontsize=13, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
