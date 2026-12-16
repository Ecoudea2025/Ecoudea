"""Concavidad de la función de gasto y Lema de Shephard"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/concavidad-funcion-gasto"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    p1 = np.linspace(0.4, 8, 250)
    # U = sqrt(x1*x2), p2=1, Ubar=4 => e(p1,1,4) = 2*4*sqrt(p1) = 8*sqrt(p1)
    e = 8 * np.sqrt(p1)
    p0 = 2.0
    e0 = 8 * np.sqrt(p0)
    slope = 4 / np.sqrt(p0) # x1^h(2) = 2.828
    tang = e0 + slope * (p1 - p0)
    ax.plot(p1, e, color=ROLES["c1"], lw=2.6, label="$e(p_1, p_2, \\bar{U})$ (cóncava)")
    ax.plot(p1, tang, color=ROLES["c2"], lw=2.0, ls="--", label="Costo sin reajuste ($p_1 x_1^0 + p_2 x_2^0$)")
    ax.scatter([p0], [e0], color=accent(theme), s=75, zorder=5)
    ax.annotate("Lema de Shephard:\n$\\frac{\\partial e}{\\partial p_1} = x_1^h(p, \\bar{U})$", xy=(p0, e0), xytext=(3.5, 7.5),
                fontsize=9.5, fontweight="bold", color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"], lw=1.2))
    ax.set_xlim(0, 8.2)
    ax.set_ylim(0, 26)
    ax.set_xlabel("Precio del bien 1 ($p_1$)")
    ax.set_ylabel("Gasto mínimo ($e$)")
    fig.suptitle("Concavidad de la función de gasto respecto a los precios", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
