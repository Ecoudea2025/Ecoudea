"""Impuesto específico vs ad valorem vs suma fija"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/impuestos-especifico-advalorem-sumafija"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.7))
    # W=12, p1=1, p2=1. Inicial (6,6). Impuesto t=1 sobre x1 (p1'=2) => x1=3, x2=6, U=18, R=3.
    # Suma fija R=3 => W'=9 => x1+x2=9 => (4.5, 4.5), U=20.25 > 18!
    x = np.linspace(1.6, 11.5, 250)
    ax.plot(x, 18 / x, color=ROLES["c2"], lw=2.1, ls="--", label="$U_t = 18$ (con impuesto $t$ o $\\tau$)")
    ax.plot(x, 20.25 / x, color=accent(theme), lw=2.3, label="$U_{SF} = 20.25$ (suma fija)")
    ax.plot([0, 12], [12, 0], color=ROLES["c1"], lw=2.2, label="RP inicial ($W=12$)")
    ax.plot([0, 6], [12, 0], color=ROLES["c2"], lw=2.2, label="RP con $t=1$ o $\\tau=100\\%$")
    ax.plot([0, 9], [9, 0], color=accent(theme), lw=2.2, ls="-.", label="RP suma fija ($R=3$)")
    ax.scatter([3, 4.5], [6, 4.5], color=[ROLES["c2"], accent(theme)], s=70, zorder=6)
    ax.text(1.0, 5.6, "$E_t(3,6)$", color=ROLES["c2"], fontweight="bold", bbox=halo(theme))
    ax.annotate("$E_{SF}(4.5,4.5)$", xy=(4.5, 4.5), xytext=(6.2, 6.2), fontweight="bold", color=accent(theme), bbox=halo(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)))
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 12.5)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    fig.suptitle("Superioridad en bienestar del impuesto de suma fija a igual recaudación", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
