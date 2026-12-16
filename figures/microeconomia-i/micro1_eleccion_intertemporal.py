"""Elección intertemporal: prestamista vs prestatario"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/eleccion-intertemporal"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    ax.plot([0, 100], [110, 0], color=ROLES["c1"], lw=2.4, label="RP intertemporal ($r = 10\\%$)")
    ax.plot([0, 90], [135, 0], color=ROLES["c2"], lw=2.0, ls="--", label="Sube tasa a $r' = 50\\%$")
    ax.scatter([50], [55], color=t["fg"], s=75, zorder=6)
    ax.text(56, 62, "Dotación $(m_1, m_2)$", fontweight="bold", bbox=halo(theme))
    ax.scatter([35], [71.5], color=accent(theme), s=65, zorder=6)
    ax.text(6, 62, "Prestamista\n($c_1 < m_1$)", color=accent(theme), fontweight="bold", fontsize=9.5, bbox=halo(theme))
    ax.scatter([70], [33], color=ROLES["endow"], s=65, zorder=6)
    ax.text(72, 34, "Prestatario\n($c_1 > m_1$)", color=ROLES["endow"], fontweight="bold", fontsize=9.5, bbox=halo(theme))
    ax.set_xlim(0, 110); ax.set_ylim(0, 145)
    ax.set_xlabel("Consumo presente ($c_1$)")
    ax.set_ylabel("Consumo futuro ($c_2$)")
    fig.suptitle("Elección intertemporal bajo tasa de interés real", fontsize=13, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
