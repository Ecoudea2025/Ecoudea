"""Minimización de costos y senda de expansión de largo plazo"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/minimizacion-costos-senda"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    L = np.linspace(0.8, 12, 250)
    for q, c_opt in [(3, 6), (5, 10), (7, 14)]:
        ax.plot(L, (q**2) / L, color=ROLES["alt"], lw=2.1)
        ax.plot([0, c_opt], [c_opt, 0], color=ROLES["c1"], lw=1.7, ls="--")
        ax.scatter([q], [q], color=accent(theme), s=65, zorder=5)
    ax.plot([0, 9.2], [0, 9.2], color=ROLES["c2"], lw=2.4, label="Senda de expansión LP")
    ax.annotate("Óptimo: $TMST = \\frac{w}{r}$", xy=(5, 5), xytext=(6.4, 2.8),
                fontsize=9.5, fontweight="bold", color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.set_xlim(0, 12.5); ax.set_ylim(0, 12.5)
    ax.set_xlabel("Trabajo ($L$)"); ax.set_ylabel("Capital ($K$)")
    fig.suptitle("Minimización de costos e isocostos tangentes", fontsize=13, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper left", frameon=False, fontsize=9.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
