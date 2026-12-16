"""Mapa de isocuantas, TMST y elasticidad de sustitución"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/isocuantas-y-elasticidad-sustitucion"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    L = np.linspace(0.6, 10, 250)
    for q, col in [(3, t["muted"]), (5, ROLES["alt"]), (7, ROLES["c1"])]:
        ax1.plot(L, (q**2) / L, color=col, lw=2.2, label=f"$q = {q}$")
    ax1.scatter([5], [5], color=ROLES["c2"], s=65, zorder=5)
    Lt = np.linspace(2.8, 7.2, 50)
    ax1.plot(Lt, 5 - 1.0 * (Lt - 5), color=ROLES["c2"], ls="--", lw=1.8)
    ax1.annotate("$TMST = \\frac{PMg_L}{PMg_K}$", xy=(5, 5), xytext=(5.8, 7.2), fontsize=9.5, color=ROLES["c2"],
                 fontweight="bold", bbox=halo(theme), arrowprops=dict(arrowstyle="->", color=ROLES["c2"]))
    ax1.set_title("Mapa de isocuantas", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$L$"); ax1.set_ylabel("$K$"); ax1.set_xlim(0, 10.5); ax1.set_ylim(0, 11.5)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.8)

    ax2.plot([0, 8], [8, 0], color=accent(theme), lw=2.2, label="Lineal ($\\sigma = \\infty$)")
    L2 = np.linspace(1.3, 9, 200)
    ax2.plot(L2, 16 / L2, color=ROLES["c1"], lw=2.4, label="Cobb-Douglas ($\\sigma = 1$)")
    ax2.plot([4, 4, 9.5], [9.5, 4, 4], color=ROLES["alt"], lw=2.2, label="Leontief ($\\sigma = 0$)")
    ax2.scatter([4], [4], color=t["fg"], s=65, zorder=6)
    ax2.set_title("Curvatura según $\\sigma$", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$L$"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.8)
    fig.suptitle("Tecnología de largo plazo: isocuantas y elasticidad de sustitución", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
