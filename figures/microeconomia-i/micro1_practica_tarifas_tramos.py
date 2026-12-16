"""Práctica 01: restricción presupuestaria con tarifas por tramos"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/practica-tarifas-tramos"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    ax.plot([0, 30, 110], [80, 80, 0], color=ROLES["c1"], lw=2.6, label="Plan A: Cargo fijo 20 (30 min incl.)")
    ax.plot([0, 66.67], [100, 0], color=ROLES["c2"], lw=2.2, ls="--", label="Plan B: Sin cargo fijo, $p_x=1.5$")
    ax.scatter([30, 40], [80, 40], color=[t["fg"], accent(theme)], s=65, zorder=6)
    ax.annotate("Cruce $(40, 40)$", xy=(40, 40), xytext=(54, 58), fontsize=9.5, fontweight="bold",
                color=t["fg"], bbox=halo(theme), arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.set_xlim(0, 115); ax.set_ylim(0, 110)
    ax.set_xlabel("Minutos de llamada ($x$)"); ax.set_ylabel("Bien compuesto ($y$)")
    fig.suptitle("Práctica 01: comparación de planes tarifarios por tramos", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
