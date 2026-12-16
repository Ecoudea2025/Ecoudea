"""Violación del Axioma Débil de Preferencias Reveladas (WARP)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/preferencia-revelada-warp"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.0, 4.5))
    ax.plot([0, 10], [8, 0], color=ROLES["c1"], lw=2.3, label="Presupuesto $p^A$")
    ax.plot([0, 8], [10, 0], color=ROLES["c2"], lw=2.3, label="Presupuesto $p^B$")
    ax.scatter([3.5, 5.5], [5.2, 3.6], color=[ROLES["c1"], ROLES["c2"]], s=75, zorder=6)
    ax.text(0.5, 3.2, "$A$ (en $p^A$)", color=ROLES["c1"], fontweight="bold", fontsize=9.5, bbox=halo(theme))
    ax.text(5.7, 3.7, "$B$ (elegida en $p^B$)", color=ROLES["c2"], fontweight="bold", fontsize=9.5, bbox=halo(theme))
    ax.text(3.2, 1.4, "Violación de WARP:\n$B$ asequible en $p^A$\n$A$ asequible en $p^B$",
            ha="center", bbox=dict(boxstyle="round,pad=0.35", facecolor=TINTS[theme]["loss"], edgecolor=ROLES["c2"]),
            fontsize=9, color=t["fg"])
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 11)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    fig.suptitle("Violación del Axioma Débil de Preferencias Reveladas (WARP)", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
