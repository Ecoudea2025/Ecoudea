"""Oferta de la industria a largo plazo según estructura de costos"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/industria-lp-costos"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    q = np.linspace(1, 10, 200)
    ax1.plot(q, 10 - 0.8*q, color=ROLES["c1"], lw=2.2, label="$D_0$")
    ax1.plot(q, 13 - 0.8*q, color=ROLES["alt"], lw=2.2, ls="--", label="$D_1$ (expansión)")
    ax1.plot(q, 2 + 0.8*q, color=ROLES["c2"], lw=2.0, label="$S_{CP}^0$")
    ax1.plot(q, -0.5 + 0.8*q, color=accent(theme), lw=2.0, ls=":", label="$S_{CP}^1$ (entrada)")
    ax1.axhline(6, color=t["fg"], lw=2.5, label="$S_{LP}$ (constantes)")
    ax1.set_title("Industria de costos constantes", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$Q$"); ax1.set_ylabel("$P$"); ax1.set_xlim(0, 11); ax1.set_ylim(0, 13)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.3)

    ax2.plot(q, 3 + 0.5*q, color=ROLES["c2"], lw=2.5, label="$S_{LP}$ crecientes")
    ax2.axhline(6, color=t["fg"], lw=2.2, ls="--", label="$S_{LP}$ constantes")
    ax2.plot(q, 9 - 0.45*q, color=accent(theme), lw=2.5, label="$S_{LP}$ decrecientes")
    ax2.set_title("Pendiente de $S_{LP}$ según costos", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$Q$"); ax2.set_xlim(0, 11); ax2.set_ylim(0, 11)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.8)
    fig.suptitle("Equilibrio competitivo de largo plazo y libre entrada", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
