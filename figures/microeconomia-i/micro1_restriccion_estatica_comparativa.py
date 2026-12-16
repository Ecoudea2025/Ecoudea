"""Estática comparativa de la restricción presupuestaria"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/restriccion-estatica-comparativa"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.6))
    ax.plot([0, 10], [12, 0], color=ROLES["c1"], lw=2.4, label="Inicial ($W=120, p_1=12$)")
    ax.plot([0, 12.5], [15, 0], color=accent(theme), lw=2.3, ls="--", label="Mayor ingreso ($W'=150$)")
    ax.plot([0, 15], [12, 0], color=ROLES["c2"], lw=2.3, ls="-.", label="Menor precio ($p_1'=8$)")
    ax.plot([0, 6], [12, 0], color=ROLES["alt"], lw=2.0, ls=":", label="Mayor precio ($p_1''=20$)")
    ax.set_xlim(0, 16.5)
    ax.set_ylim(0, 16.5)
    ax.set_xlabel("Bien 1 ($x_1$)")
    ax.set_ylabel("Bien 2 ($x_2$)")
    fig.suptitle("Desplazamientos paralelos y rotaciones presupuestarias", fontsize=13, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
