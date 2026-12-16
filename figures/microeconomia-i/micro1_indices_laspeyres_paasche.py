"""Índices de precios y cantidades de Laspeyres y Paasche"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/indices-laspeyres-paasche"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    x = np.linspace(1.5, 11, 250)
    # Periodo 0: p0=(2,1), x0=(3,6) => g0=12. Periodo t: pt=(1,1), xt=(6,6) => gt=12.
    ax.plot(x, 18 / x, color=ROLES["c1"], lw=2.2, label="$U_0$")
    ax.plot(x, 36 / x, color=accent(theme), lw=2.2, label="$U_t$")
    ax.plot([0, 6], [12, 0], color=ROLES["c1"], lw=2.2, label="RP periodo base ($p^0$)")
    ax.plot([0, 12], [12, 0], color=ROLES["c2"], lw=2.2, label="RP periodo $t$ ($p^t$)")
    ax.plot([0, 9], [9, 0], color=ROLES["endow"], lw=1.9, ls="--", label="Costo de $x^0$ a precios $p^t$")
    ax.scatter([3, 6], [6, 6], color=[ROLES["c1"], accent(theme)], s=70, zorder=6)
    ax.text(1.4, 6.4, "$x^0$", fontweight="bold", color=ROLES["c1"], bbox=halo(theme))
    ax.text(6.3, 6.2, "$x^t$", fontweight="bold", color=accent(theme), bbox=halo(theme))
    ax.text(8.8, 7.0, "$LQ > 1 \\Rightarrow x^t \\succ x^0$", color=accent(theme), fontweight="bold", bbox=halo(theme))
    ax.set_xlim(0, 12.5); ax.set_ylim(0, 12.5)
    ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$")
    fig.suptitle("Evaluación de bienestar con índices de Laspeyres y Paasche", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
