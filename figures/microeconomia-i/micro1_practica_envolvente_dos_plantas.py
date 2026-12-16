"""Práctica 02: minimización multi-planta y envolvente de costos"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/practica-envolvente-dos-plantas"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    q = np.linspace(1, 11, 250)
    ax.plot(q, 2*q**2, color=ROLES["c1"], lw=2.2, label="$CT_1 = 2q_1^2$")
    ax.plot(q, 3*q**2, color=ROLES["alt"], lw=2.2, label="$CT_2 = 3q_2^2$")
    ax.plot(q, 1.2*q**2, color=accent(theme), lw=2.6, label="$CT^*(Q) = 1.2 Q^2$ (óptimo)")
    ax.scatter([5], [30], color=accent(theme), s=70, zorder=5)
    ax.annotate("En $Q=5$: $q_1^*=3, q_2^*=2$", xy=(5, 30), xytext=(5.5, 18), fontsize=9.5,
                fontweight="bold", color=t["fg"], bbox=halo(theme), arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.set_xlim(0, 11); ax.set_ylim(0, 120)
    ax.set_xlabel("Producción ($Q$)"); ax.set_ylabel("Costo total ($CT$)")
    fig.suptitle("Práctica 02: asignación óptima de costos entre dos plantas", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
