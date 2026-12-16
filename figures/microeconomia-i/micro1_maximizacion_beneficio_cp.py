"""Maximización del beneficio a corto plazo con rectas isobeneficio"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/maximizacion-beneficio-cp"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    L = np.linspace(0, 10, 250)
    ax.plot(L, 4 * np.sqrt(L), color=ROLES["c1"], lw=2.6, label="$q = 4\\sqrt{L}$")
    ax.plot(L, 4 + L, color=accent(theme), lw=2.1, ls="--", label="Isobeneficio máxima ($\\Pi^*/p = 4$)")
    ax.plot(L, 6 + L, color=t["muted"], lw=1.7, ls=":", label="Isobeneficio inalcanzable")
    ax.scatter([4], [8], color=ROLES["c2"], s=75, zorder=6)
    ax.annotate("Óptimo: $PMg_L = \\frac{w}{p}$\n$(L^*=4, q^*=8)$", xy=(4, 8), xytext=(5.0, 4.8),
                fontsize=9.5, fontweight="bold", color=t["fg"], bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 14)
    ax.set_xlabel("Trabajo ($L$)"); ax.set_ylabel("Producción ($q$)")
    fig.suptitle("Maximización del beneficio de corto plazo con rectas isobeneficio", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
