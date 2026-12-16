"""Restricciones presupuestarias no lineales: racionamiento, cupones y bloques"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/restricciones-no-lineales"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 3, figsize=(12.2, 4.1))
    ax = axes[0]
    ax.add_patch(Polygon([[0, 0], [6, 0], [6, 4.8], [0, 12]], closed=True, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1))
    ax.plot([0, 6], [12, 4.8], color=ROLES["c1"], lw=2.4)
    ax.plot([6, 6], [0, 4.8], color=ROLES["c2"], lw=2.4, label="Cuota $x_1 \\leq 6$")
    ax.plot([6, 10], [4.8, 0], color=t["muted"], lw=1.5, ls=":")
    ax.set_title("(a) Racionamiento", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 13.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax = axes[1]
    ax.add_patch(Polygon([[0, 0], [14, 0], [4, 12], [0, 12]], closed=True, facecolor=TINTS[theme]["save"], edgecolor="none", zorder=1))
    ax.plot([0, 4, 14], [12, 12, 0], color=accent(theme), lw=2.5, label="Con cupón ($\\bar{x}_1=4$)")
    ax.plot([0, 10], [12, 0], color=ROLES["c1"], lw=1.7, ls="--", label="Sin cupón")
    ax.scatter([4], [12], color=t["fg"], s=45, zorder=5)
    ax.set_title("(b) Subsidio en especie", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$")
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 14.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax = axes[2]
    ax.plot([0, 5], [12, 6], color=ROLES["c1"], lw=2.4, label="Tramo 1 ($p_1=1.2$)")
    ax.plot([5, 15], [6, 0], color=ROLES["c2"], lw=2.4, label="Tramo 2 ($p_1'=0.6$)")
    ax.scatter([5], [6], color=t["fg"], s=50, zorder=5)
    ax.annotate("Quiebre ($x_1=5$)", xy=(5, 6), xytext=(6.2, 8.6), fontsize=9, color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.set_title("(c) Descuento por bloques", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 13.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.suptitle("Restricciones presupuestarias quebradas y no lineales", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
