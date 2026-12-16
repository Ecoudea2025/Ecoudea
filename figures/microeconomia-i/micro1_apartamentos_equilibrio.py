"""Modelo del mercado de apartamentos y control de alquileres"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/apartamentos-equilibrio"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    q = np.linspace(0, 100, 300)
    ax.plot(q, 1000 - 8 * q, color=ROLES["c1"], lw=2.5, label="Demanda $D(p) = 1000 - 8Q$")
    ax.axvline(50, color=ROLES["c2"], lw=2.5, label="Oferta fija $S = 50$")
    ax.plot([0, 50], [600, 600], ls=":", color=t["muted"], lw=1.3)
    ax.scatter([50], [600], color=accent(theme), s=75, zorder=5)
    ax.annotate("Equilibrio $(Q^*=50, p^*=600)$", xy=(50, 600), xytext=(56, 690),
                fontsize=10, color=t["fg"], fontweight="bold", bbox=halo(theme),
                arrowprops=dict(arrowstyle="->", color=t["fg"], lw=1.2))
    ax.axhline(400, color=ROLES["alt"], lw=1.9, ls="--", label="Techo $p_{\\max} = 400$")
    ax.scatter([75], [400], color=ROLES["alt"], s=60, zorder=5)
    ax.annotate("", xy=(75, 340), xytext=(50, 340),
                arrowprops=dict(arrowstyle="<->", color=ROLES["alt"], lw=1.8))
    ax.text(62.5, 275, "Escasez = 25", ha="center", color=ROLES["alt"], fontweight="bold", fontsize=10, bbox=halo(theme))
    ax.set_xlim(0, 108)
    ax.set_ylim(0, 1080)
    ax.set_xlabel("Cantidad de apartamentos ($Q$)")
    ax.set_ylabel("Alquiler mensual ($p$)")
    fig.suptitle("Mercado de apartamentos y control de alquileres", fontsize=13, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
