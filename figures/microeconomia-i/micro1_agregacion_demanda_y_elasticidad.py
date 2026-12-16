"""Agregación de demanda e ingreso total vs elasticidad"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/agregacion-demanda-y-elasticidad"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    p1 = np.linspace(0, 10, 100)
    ax1.plot(10 - p1, p1, color=ROLES["c1"], lw=2.0, ls="--", label="$D_1 = 10 - p$")
    p2 = np.linspace(0, 6, 100)
    ax1.plot(6 - p2, p2, color=accent(theme), lw=2.0, ls=":", label="$D_2 = 6 - p$")
    ax1.plot([0, 4, 16], [10, 6, 0], color=ROLES["c2"], lw=2.6, label="$D_M(p)$ (Suma)")
    ax1.scatter([4], [6], color=t["fg"], s=55, zorder=5)
    ax1.annotate("Vértice $p=6$", xy=(4, 6), xytext=(6.2, 7.6), fontsize=9, color=t["fg"], bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax1.set_title("Agregación horizontal", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$Q$"); ax1.set_ylabel("$p$"); ax1.set_xlim(0, 17); ax1.set_ylim(0, 11.5)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.8)

    q = np.linspace(0, 10, 200)
    ax2.plot(q, (10 - q) * q, color=ROLES["alt"], lw=2.6, label="$IT(Q) = p(Q)\\cdot Q$")
    ax2.axvline(5, color=t["muted"], ls="--", lw=1.3)
    ax2.scatter([5], [25], color=accent(theme), s=65, zorder=5)
    ax2.text(2.5, 5.0, "Elástico\n$|\\epsilon| > 1$", ha="center", color=ROLES["c1"], fontweight="bold", bbox=halo(theme))
    ax2.text(7.5, 5.0, "Inelástico\n$|\\epsilon| < 1$", ha="center", color=ROLES["c2"], fontweight="bold", bbox=halo(theme))
    ax2.annotate("Máximo $IT$ ($|\\epsilon|=1$)", xy=(5, 25), xytext=(5.5, 27.5), fontsize=9, color=t["fg"], bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax2.set_title("Elasticidad e ingreso total", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$Q$"); ax2.set_ylabel("$IT$"); ax2.set_xlim(0, 10.5); ax2.set_ylim(0, 31)
    ax2.legend(loc="lower center", frameon=False, fontsize=9)
    fig.suptitle("Demanda de mercado y relación entre elasticidad e ingreso", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
