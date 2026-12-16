"""Optimización restringida con curvas de nivel y Lagrange"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/optimizacion-restriccion"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    x = np.linspace(1.2, 11, 250)
    # f(x1,x2)=x1*x2 s.a. x1 + x2 = 10 => optimo (5,5), f=25
    for k, ls, col, lbl in [(16, ":", t["muted"], "$f=16$"), (25, "-", ROLES["alt"], "$f^*=25$ (óptimo)"), (36, "--", ROLES["c2"], "$f=36$ (inalcanzable)")]:
        ax.plot(x, k / x, color=col, lw=2.2 if k==25 else 1.7, ls=ls, label=lbl)
    ax.plot([0, 10], [10, 0], color=ROLES["budget"], lw=2.5, label="Restricción $g(x_1,x_2)=10$")
    ax.scatter([5], [5], color=accent(theme), s=80, zorder=6)
    ax.annotate("Tangencia $\\nabla f = \\lambda \\nabla g$\n$(x_1^*, x_2^*) = (5, 5)$", xy=(5, 5), xytext=(6.2, 7.2),
                fontsize=9.5, fontweight="bold", color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"], lw=1.2))
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 11.5)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    fig.suptitle("Optimización con restricción: condición de tangencia de Lagrange", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
