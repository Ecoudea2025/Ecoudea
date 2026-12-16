"""Curva de oferta a corto plazo y punto de cierre"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/oferta-empresa-cierre"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    q = np.linspace(1.2, 11.5, 300)
    CMe = 30/q + 12 - 2*q + 0.2*q**2
    CVMe = 12 - 2*q + 0.2*q**2
    CMg = 12 - 4*q + 0.6*q**2
    ax.plot(q, CMe, color=ROLES["c1"], lw=2.1, label="$CMe$")
    ax.plot(q, CVMe, color=accent(theme), lw=2.1, ls="--", label="$CVMe$")
    ax.plot(q[q < 5], CMg[q < 5], color=t["muted"], lw=1.7, ls=":")
    ax.plot(q[q >= 5], CMg[q >= 5], color=ROLES["c2"], lw=3.0, label="Oferta $S(p)$ ($CMg \\geq \\min CVMe$)")
    ax.scatter([5, 6.72], [7, 12.02], color=[accent(theme), ROLES["c1"]], s=70, zorder=6)
    ax.annotate("Punto de cierre\n($P = \\min CVMe = 7$)", xy=(5, 7), xytext=(1.2, 3.2), fontsize=9,
                fontweight="bold", color=accent(theme), bbox=halo(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)))
    ax.annotate("Beneficio nulo\n($P = \\min CMe$)", xy=(6.72, 12.02), xytext=(1.8, 16.0), fontsize=9,
                fontweight="bold", color=ROLES["c1"], bbox=halo(theme), arrowprops=dict(arrowstyle="->", color=ROLES["c1"]))
    ax.set_xlim(0, 11.5); ax.set_ylim(0, 28)
    ax.set_xlabel("Cantidad ($q$)"); ax.set_ylabel("Precio / Costo")
    fig.suptitle("Curva de oferta de corto plazo de la empresa competitiva", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper left", frameon=False, fontsize=8.8)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
