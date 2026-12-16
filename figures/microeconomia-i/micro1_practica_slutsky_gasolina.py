"""Práctica 01: subsidio a la gasolina vs transferencia equivalente"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/practica-slutsky-gasolina"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    # W=12, p1=2, p2=1 => (3,6). Subsidio s=1 => p1'=1 => (6,6), costo=6.
    # Transferencia equivalente: p1=2, W'=12+6=18 => x1=4.5, x2=9, U=40.5 > 36!
    x = np.linspace(2.2, 12, 250)
    ax.plot(x, 36 / x, color=ROLES["c2"], lw=2.2, label="$U_{\\text{sub}} = 36$")
    ax.plot(x, 40.5 / x, color=accent(theme), lw=2.4, label="$U_{\\text{transf}} = 40.5$")
    ax.plot([0, 12], [12, 0], color=ROLES["c2"], lw=2.1, ls="--", label="RP con subsidio ($p_1'=1$)")
    ax.plot([0, 9], [18, 0], color=accent(theme), lw=2.1, label="RP con transferencia ($W'=18$)")
    ax.scatter([6, 4.5], [6, 9], color=[ROLES["c2"], accent(theme)], s=70, zorder=6)
    ax.text(6.8, 6.5, "$E_{\\text{sub}}(6,6)$", color=ROLES["c2"], fontweight="bold", bbox=halo(theme))
    ax.text(4.8, 9.4, "$E_{\\text{transf}}(4.5,9)$", color=accent(theme), fontweight="bold", bbox=halo(theme))
    ax.set_xlim(0, 13); ax.set_ylim(0, 19)
    ax.set_xlabel("Gasolina ($x_1$)"); ax.set_ylabel("Otros bienes ($x_2$)")
    fig.suptitle("Práctica 01: subsidio específico vs. transferencia directa", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.8)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
