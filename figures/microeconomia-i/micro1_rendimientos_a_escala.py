"""Rendimientos crecientes, constantes y decrecientes a escala"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/rendimientos-a-escala"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 3, figsize=(12.2, 4.1))
    L = np.linspace(0.5, 9, 200)
    # RCE: q=1,2,3 en (1,1),(2,2),(3,3) => L*K=q^2
    for q, col in [(2, ROLES["c1"]), (4, ROLES["alt"]), (6, accent(theme))]:
        axes[0].plot(L, (q**2)/L, color=col, lw=2.0)
    axes[0].plot([0, 7], [0, 7], color=t["muted"], ls=":", lw=1.4)
    axes[0].scatter([2, 4, 6], [2, 4, 6], color=t["fg"], s=50, zorder=5)
    axes[0].set_title("Constantes (distancia igual)", fontsize=10.5, fontweight="bold", color=t["fg"])
    axes[0].set_xlabel("$L$"); axes[0].set_ylabel("$K$"); axes[0].set_xlim(0, 9); axes[0].set_ylim(0, 9)

    # RCrE: q=2,4,6 con separacion decreciente (2,2), (3.1,3.1), (4.0,4.0)
    for r, col in [(2.0, ROLES["c1"]), (3.1, ROLES["alt"]), (4.0, accent(theme))]:
        axes[1].plot(L, (r**2)/L, color=col, lw=2.0)
    axes[1].plot([0, 7], [0, 7], color=t["muted"], ls=":", lw=1.4)
    axes[1].scatter([2, 3.1, 4.0], [2, 3.1, 4.0], color=t["fg"], s=50, zorder=5)
    axes[1].set_title("Crecientes (isocuantas más juntas)", fontsize=10.5, fontweight="bold", color=t["fg"])
    axes[1].set_xlabel("$L$"); axes[1].set_xlim(0, 9); axes[1].set_ylim(0, 9)

    # RDE: q=2,4,6 con separacion creciente (1.5,1.5), (3.5,3.5), (6.5,6.5)
    for r, col in [(1.5, ROLES["c1"]), (3.5, ROLES["alt"]), (6.5, accent(theme))]:
        axes[2].plot(L, (r**2)/L, color=col, lw=2.0)
    axes[2].plot([0, 7.5], [0, 7.5], color=t["muted"], ls=":", lw=1.4)
    axes[2].scatter([1.5, 3.5, 6.5], [1.5, 3.5, 6.5], color=t["fg"], s=50, zorder=5)
    axes[2].set_title("Decrecientes (isocuantas más separadas)", fontsize=10.5, fontweight="bold", color=t["fg"])
    axes[2].set_xlabel("$L$"); axes[2].set_xlim(0, 9); axes[2].set_ylim(0, 9)
    fig.suptitle("Lectura radial de los rendimientos a escala ($q = 2, 4, 6$)", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
