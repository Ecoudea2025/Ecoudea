"""Familias clásicas de funciones de utilidad"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/familias-utilidad"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 2, 2, figsize=(10.0, 7.6))
    x = np.linspace(0.5, 10, 250)
    for c in [3, 5, 7]:
        axes[0, 0].plot(x, (c**2) / x, color=ROLES["c1"], lw=2.0)
    axes[0, 0].set_title("Cobb-Douglas: $U = x_1^{0.5} x_2^{0.5}$", fontsize=11, fontweight="bold", color=t["fg"])
    axes[0, 0].set_xlim(0, 10); axes[0, 0].set_ylim(0, 12); axes[0, 0].set_ylabel("$x_2$"); axes[0, 0].set_xticks([0, 2, 4, 8, 10])

    for c in [4, 7, 10]:
        axes[0, 1].plot([0, c], [c, 0], color=accent(theme), lw=2.0)
    axes[0, 1].set_title("Sustitutos perfectos: $U = x_1 + x_2$", fontsize=11, fontweight="bold", color=t["fg"])
    axes[0, 1].set_xlim(0, 11); axes[0, 1].set_ylim(0, 11); axes[0, 1].set_yticks([0, 2, 4, 8, 10])

    for k in [2, 4, 6]:
        axes[1, 0].plot([k, k, 10], [10, k, k], color=ROLES["alt"], lw=2.2)
    axes[1, 0].plot([0, 9], [0, 9], color=t["muted"], ls=":", lw=1.5, label="$x_1=x_2$")
    axes[1, 0].set_title("Leontief: $U = \\min\\{x_1, x_2\\}$", fontsize=11, fontweight="bold", color=t["fg"])
    axes[1, 0].set_xlim(0, 11.2); axes[1, 0].set_ylim(0, 11.2); axes[1, 0].set_yticks([0, 2, 4, 8, 10]); axes[1, 0].set_xticks([0, 2, 4, 8, 10]); axes[1, 0].set_xlabel("$x_1$"); axes[1, 0].set_ylabel("$x_2$")
    axes[1, 0].legend(loc="upper right", frameon=False, fontsize=9)

    xq = np.linspace(0.3, 9, 250)
    for c in [4, 6, 8]:
        axes[1, 1].plot(xq, c - 2.0 * np.sqrt(xq), color=ROLES["c2"], lw=2.0)
    axes[1, 1].axvline(2.5, color=t["muted"], ls=":", lw=1.2)
    axes[1, 1].set_title("Cuasilineal: $U = 2\\sqrt{x_1} + x_2$", fontsize=11, fontweight="bold", color=t["fg"])
    axes[1, 1].set_xlim(-0.4, 9.5); axes[1, 1].set_ylim(0, 9.5); axes[1, 1].set_yticks([0, 2, 4, 8]); axes[1, 1].set_xticks([0, 2, 4, 8]); axes[1, 1].set_xlabel("$x_1$")
    fig.suptitle("Catálogo de mapas de indiferencia por familia funcional", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
