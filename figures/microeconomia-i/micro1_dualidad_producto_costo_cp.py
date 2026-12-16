"""Dualidad inversa entre productividad y costos de corto plazo"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/dualidad-producto-costo-cp"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 2, 1, figsize=(8.0, 6.6), sharex=True)
    L = np.linspace(0.6, 8, 250)
    PMe = 6 * L - 0.5 * L**2
    PMg = 12 * L - 1.5 * L**2
    ax1.plot(L, PMg, color=ROLES["c2"], lw=2.4, label="$PMg_L$")
    ax1.plot(L, PMe, color=ROLES["c1"], lw=2.4, label="$PMe_L$")
    ax1.axvline(4, color=ROLES["c2"], ls=":", lw=1.2)
    ax1.axvline(6, color=ROLES["c1"], ls=":", lw=1.2)
    ax1.scatter([4, 6], [24, 18], color=[ROLES["c2"], ROLES["c1"]], s=60, zorder=5)
    ax1.set_title("Productividades marginal y media", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_ylabel("Producto por trabajador")
    ax1.set_ylim(0, 28)
    ax1.legend(loc="upper right", frameon=False, fontsize=9)

    w = 24.0
    CMg = w / np.maximum(PMg, 0.8)
    CVMe = w / PMe
    ax2.plot(L, CMg, color=ROLES["c2"], lw=2.4, label="$CMg = w / PMg_L$")
    ax2.plot(L, CVMe, color=ROLES["c1"], lw=2.4, label="$CVMe = w / PMe_L$")
    ax2.axvline(4, color=ROLES["c2"], ls=":", lw=1.2)
    ax2.axvline(6, color=ROLES["c1"], ls=":", lw=1.2)
    ax2.scatter([4, 6], [1.0, 24/18], color=[ROLES["c2"], ROLES["c1"]], s=60, zorder=5)
    ax2.set_title("Costos marginal y variable medio reflejados", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("Nivel de trabajo ($L$)"); ax2.set_ylabel("Costo unitario")
    ax2.set_xlim(0.6, 7.6); ax2.set_ylim(0, 8)
    ax2.legend(loc="upper right", frameon=False, fontsize=9)
    fig.suptitle("Dualidad inversa entre productividad del factor y costos unitarios", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
