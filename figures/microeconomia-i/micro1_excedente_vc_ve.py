"""Medidas de bienestar: VC, ΔEC y VE ante caída de precio"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/excedente-vc-ve"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.7))
    p = np.linspace(1.5, 9, 200)
    x_m = 10 - p
    x_h0 = 8.5 - 0.7 * p
    x_h1 = 9.4 - 0.7 * p
    p_band = np.linspace(2, 5, 100)
    ax.fill_betweenx(p_band, 0, 10 - p_band, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1, label="Área $\\Delta EC$")
    ax.plot(x_m, p, color=ROLES["c1"], lw=2.5, label="Marshalliana $x_1(p_1, W)$")
    ax.plot(x_h0, p, color=ROLES["alt"], lw=2.1, ls="--", label="Hicksiana $x_1^h(p_1, U_0)$")
    ax.plot(x_h1, p, color=accent(theme), lw=2.1, ls="-.", label="Hicksiana $x_1^h(p_1, U_1)$")
    ax.axhline(5, color=t["muted"], ls=":", lw=1.2)
    ax.axhline(2, color=t["muted"], ls=":", lw=1.2)
    ax.text(0.5, 5.25, "$p_0=5$", fontweight="bold", bbox=halo(theme))
    ax.text(0.5, 2.25, "$p_1=2$", fontweight="bold", bbox=halo(theme))
    ax.text(3.3, 3.4, "$|VC| < |\\Delta EC| < |VE|$\n(bien normal)", ha="center", fontsize=9,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=TINTS[theme]["save"], edgecolor=accent(theme)), color=t["fg"])
    ax.set_xlim(0, 10); ax.set_ylim(1, 9.5)
    ax.set_xlabel("Cantidad ($x_1$)"); ax.set_ylabel("Precio ($p_1$)")
    fig.suptitle("Medidas de bienestar: variación compensatoria y equivalente", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
