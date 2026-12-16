"""Descomposición de demanda de factores ante caída del salario"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/descomposicion-demanda-factor"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    L = np.linspace(1.3, 12, 250)
    ax.plot(L, 16 / L, color=ROLES["alt"], lw=2.3, label="Isocuanta $q_0$")
    ax.plot(L, 36 / L, color=accent(theme), lw=2.3, label="Isocuanta $q_1 > q_0$")
    ax.plot([0, 8], [8, 0], color=ROLES["c1"], lw=2.0, label="Isocosto inicial ($w_0$)")
    ax.plot([0, 11.31], [5.66, 0], color=ROLES["endow"], lw=1.8, ls="--", label="Efecto sustitución ($q_0$)")
    ax.plot([0, 16.97], [8.49, 0], color=ROLES["c2"], lw=2.0, label="Óptimo final ($w_1 < w_0$)")
    ax.scatter([4, 5.66, 8.49], [4, 2.83, 4.24], color=[t["fg"], ROLES["endow"], ROLES["c2"]], s=65, zorder=6)
    ax.annotate("$A$", xy=(4, 4), xytext=(1.4, 2.0), arrowprops=dict(arrowstyle="->", color=t["fg"]), fontweight="bold", bbox=halo(theme))
    ax.text(6.0, 0.9, "$B$", fontweight="bold", color=ROLES["endow"], bbox=halo(theme))
    ax.text(8.7, 4.6, "$C$", fontweight="bold", color=ROLES["c2"], bbox=halo(theme))
    ax.set_xlim(0, 13); ax.set_ylim(0, 11)
    ax.set_xlabel("Trabajo ($L$)"); ax.set_ylabel("Capital ($K$)")
    fig.suptitle("Efecto sustitución y efecto producción en la demanda de factores", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
