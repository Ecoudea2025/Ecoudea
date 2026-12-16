"""Descomposición de Slutsky: bien normal vs bien Giffen"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/slutsky-normal-y-giffen"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.4, 4.4))
    ax = ax1
    ax.plot([0, 10], [10, 0], color=ROLES["c1"], lw=2.0, label="$RP_0$")
    ax.plot([0, 16], [10, 0], color=ROLES["c2"], lw=2.2, label="$RP_1$ ($p_1' < p_1$)")
    ax.plot([0, 12], [7.5, 0], color=ROLES["endow"], lw=1.9, ls="--", label="$RP_S$")
    ax.scatter([4, 6, 7.5], [6, 4.5, 5.3], color=[t["fg"], ROLES["endow"], accent(theme)], s=60, zorder=6)
    ax.annotate("$A$", xy=(4, 6), xytext=(1.2, 4.0), arrowprops=dict(arrowstyle="->", color=t["fg"]), fontweight="bold", bbox=halo(theme))
    ax.text(5.3, 2.7, "$B_S$", fontweight="bold", color=ROLES["endow"], bbox=halo(theme))
    ax.text(7.8, 5.8, "$C$", fontweight="bold", color=accent(theme), bbox=halo(theme))
    ax.annotate("", xy=(6, 0.9), xytext=(4, 0.9), arrowprops=dict(arrowstyle="->", color=ROLES["endow"], lw=1.8))
    ax.text(5, 1.5, "$ES$", ha="center", color=ROLES["endow"], fontweight="bold", fontsize=9)
    ax.annotate("", xy=(7.5, 0.9), xytext=(6, 0.9), arrowprops=dict(arrowstyle="->", color=accent(theme), lw=1.8))
    ax.text(6.75, 1.5, "$EI$", ha="center", color=accent(theme), fontweight="bold", fontsize=9)
    ax.set_title("(a) Bien normal ($ES > 0, EI > 0$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); ax.set_xlim(0, 16.5); ax.set_ylim(0, 11)
    ax.legend(loc="upper right", frameon=False, fontsize=8.8)

    ax = ax2
    ax.plot([0, 10], [10, 0], color=ROLES["c1"], lw=2.0, label="$RP_0$")
    ax.plot([0, 16], [10, 0], color=ROLES["c2"], lw=2.2, label="$RP_1$")
    ax.plot([0, 12.8], [8, 0], color=ROLES["endow"], lw=1.9, ls="--", label="$RP_S$")
    ax.scatter([5, 7, 3.2], [5, 3.6, 8.0], color=[t["fg"], ROLES["endow"], ROLES["c2"]], s=60, zorder=6)
    ax.text(5.2, 5.5, "$A$", fontweight="bold", bbox=halo(theme))
    ax.text(7.2, 3.9, "$B_S$", fontweight="bold", color=ROLES["endow"], bbox=halo(theme))
    ax.text(3.3, 8.4, "$C$", fontweight="bold", color=ROLES["c2"], bbox=halo(theme))
    ax.annotate("", xy=(7, 0.9), xytext=(5, 0.9), arrowprops=dict(arrowstyle="->", color=ROLES["endow"], lw=1.8))
    ax.text(6, 1.45, "$ES>0$", ha="center", color=ROLES["endow"], fontweight="bold", fontsize=8.5)
    ax.annotate("", xy=(3.2, 2.2), xytext=(7, 2.2), arrowprops=dict(arrowstyle="->", color=ROLES["c2"], lw=1.8))
    ax.text(5.1, 3.1, "$EI < 0$", ha="center", color=ROLES["c2"], fontweight="bold", fontsize=8.5)
    ax.set_title("(b) Bien Giffen ($|EI| > |ES|$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$"); ax.set_xlim(0, 16.5); ax.set_ylim(0, 11)
    ax.legend(loc="upper right", frameon=False, fontsize=8.8)
    fig.suptitle("Ecuación de Slutsky: descomposición en efecto sustitución y efecto ingreso", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
