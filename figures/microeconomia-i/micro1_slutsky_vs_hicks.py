"""Descomposición comparada: Slutsky vs Hicks"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/slutsky-vs-hicks"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.7))
    x = np.linspace(1.7, 11, 250)
    ax.plot(x, 18 / x, color=ROLES["alt"], lw=2.3, label="$U_0 = 18$")
    ax.plot(x, 36 / x, color=accent(theme), lw=2.0, ls=":", label="$U_1 = 36$")
    ax.plot([0, 6], [12, 0], color=ROLES["c1"], lw=2.2, label="$RP_0$ ($p_1=2$)")
    ax.plot([0, 12], [12, 0], color=ROLES["c2"], lw=2.2, label="$RP_1$ ($p_1'=1$)")
    ax.plot([0, 9], [9, 0], color=ROLES["endow"], lw=1.9, ls="--", label="$RP_{Slutsky}$ ($m'=9$)")
    bh = np.sqrt(18)
    ax.plot([0, 2 * bh], [2 * bh, 0], color="#0891b2", lw=1.9, ls="-.", label="$RP_{Hicks}$ ($e=8.49$)")
    ax.scatter([3, 4.5, bh, 6], [6, 4.5, bh, 6], color=[t["fg"], ROLES["endow"], "#0891b2", accent(theme)], s=65, zorder=6)
    ax.annotate("$A(3,6)$", xy=(3, 6), xytext=(0.4, 3.2), arrowprops=dict(arrowstyle="->", color=t["fg"]), fontweight="bold", bbox=halo(theme))
    ax.text(4.8, 4.8, "$B_S$", fontweight="bold", color=ROLES["endow"], bbox=halo(theme))
    ax.text(3.5, 3.4, "$B_H$", fontweight="bold", color="#0891b2", bbox=halo(theme))
    ax.text(6.3, 6.3, "$C(6,6)$", fontweight="bold", color=accent(theme), bbox=halo(theme))
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 12.5)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    fig.suptitle("Descomposición comparada: Slutsky (poder adquisitivo) vs. Hicks (utilidad)", fontsize=12, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
