"""Invariancia ordinal ante transformaciones monótonas crecientes"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/transformacion-monotona-invariancia"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    x = np.linspace(0.8, 10, 250)
    for c, col in [(4, ROLES["c1"]), (6, ROLES["alt"]), (8, accent(theme))]:
        ax1.plot(x, (c**2)/x, color=col, lw=2.2, label=f"$U = {c**2}$")
    ax1.scatter([4], [9], color=ROLES["c2"], s=65, zorder=5)
    ax1.annotate("$TMS = 2.25$", xy=(4, 9), xytext=(5.5, 11.2), arrowprops=dict(arrowstyle="->", color=ROLES["c2"]), fontsize=9, color=ROLES["c2"], fontweight="bold", bbox=halo(theme))
    ax1.set_title("Representación $U(x_1, x_2) = x_1 x_2$", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$x_1$"); ax1.set_ylabel("$x_2$")
    ax1.set_xlim(0, 10.5); ax1.set_ylim(0, 14)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.5)

    for c, col in [(4, ROLES["c1"]), (6, ROLES["alt"]), (8, accent(theme))]:
        ax2.plot(x, (c**2)/x, color=col, lw=2.2, label=f"$V = \\ln({c**2}) = {np.log(c**2):.2f}$")
    ax2.scatter([4], [9], color=ROLES["c2"], s=65, zorder=5)
    ax2.annotate("$TMS = 2.25$", xy=(4, 9), xytext=(5.5, 11.2), arrowprops=dict(arrowstyle="->", color=ROLES["c2"]), fontsize=9, color=ROLES["c2"], fontweight="bold", bbox=halo(theme))
    ax2.set_title("Transformación $V = \\ln U = \\ln x_1 + \\ln x_2$", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$x_1$"); ax2.set_ylabel("$x_2$")
    ax2.set_xlim(0, 10.5); ax2.set_ylim(0, 14)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.suptitle("Invariancia geométrica del mapa de indiferencia ante transformación monótona", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
