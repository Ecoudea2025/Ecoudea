"""Elección óptima: interior, esquina y vértice Leontief"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/eleccion-optima-casos"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 3, figsize=(12.2, 4.1))
    ax = axes[0]
    ax.plot([0, 12], [12, 0], color=ROLES["c1"], lw=2.2, label="RP")
    x = np.linspace(2.6, 11, 200)
    ax.plot(x, 36 / x, color=ROLES["alt"], lw=2.2, label="$U^*=36$")
    ax.scatter([6], [6], color=accent(theme), s=70, zorder=5)
    ax.annotate("Tangencia\n$TMS = p_1/p_2$", xy=(6, 6), xytext=(6.6, 8.6), fontsize=9, color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.set_title("(a) Solución interior", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); ax.set_xlim(0, 13); ax.set_ylim(0, 13)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax = axes[1]
    ax.plot([0, 10], [10, 0], color=ROLES["c1"], lw=2.2, label="RP ($p_1/p_2=1$)")
    for u in [10, 16, 20]:
        ax.plot([0, u/2], [u, 0], color=ROLES["alt"], lw=1.7, ls="--")
    ax.scatter([10], [0], color=accent(theme), s=75, zorder=5)
    ax.annotate("Esquina $(10, 0)$\n$TMS=2 > p_1/p_2$", xy=(10, 0), xytext=(4.0, 2.8), fontsize=9, color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.set_title("(b) Solución de esquina", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$"); ax.set_xlim(0, 12); ax.set_ylim(0, 13)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax = axes[2]
    ax.plot([0, 12], [12, 0], color=ROLES["c1"], lw=2.2, label="RP")
    ax.plot([6, 6, 12], [12, 6, 6], color=ROLES["alt"], lw=2.2, label="$U^*=6$")
    ax.plot([0, 10], [0, 10], color=t["muted"], ls=":", lw=1.4)
    ax.scatter([6], [6], color=accent(theme), s=70, zorder=5)
    ax.set_title("(c) Vértice Leontief", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$"); ax.set_xlim(0, 13); ax.set_ylim(0, 13)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.suptitle("Regímenes de elección óptima del consumidor", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
