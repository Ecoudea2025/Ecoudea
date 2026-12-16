"""Curvas de indiferencia convexas y tasa marginal de sustitución"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/curvas-indiferencia-tms"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    x1 = np.linspace(0.7, 10, 300)
    for u, col, lbl in [(4, t["muted"], "$U_0$"), (6, ROLES["alt"], "$U_1$"), (8, ROLES["c1"], "$U_2$")]:
        ax.plot(x1, (u**2) / x1, color=col, lw=2.2, label=lbl)
    x1_fill = np.linspace(2.4, 10, 200)
    ax.fill_between(x1_fill, (6**2)/x1_fill, 15, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1)
    ax.text(7.8, 12.2, "Contorno superior\n($y \\succsim x$)", color=ROLES["c1"], fontweight="bold", ha="center", bbox=halo(theme))
    ax.scatter([4], [9], color=ROLES["c2"], s=70, zorder=5)
    xt = np.linspace(2.0, 6.2, 50)
    ax.plot(xt, 9 - 2.25 * (xt - 4), color=ROLES["c2"], lw=1.9, ls="--")
    ax.annotate("Pendiente $= -TMS = -2.25$", xy=(4, 9), xytext=(4.6, 11.2), fontsize=9.5,
                color=ROLES["c2"], fontweight="bold", bbox=halo(theme), arrowprops=dict(arrowstyle="->", color=ROLES["c2"]))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 15)
    ax.set_xlabel("Bien 1 ($x_1$)")
    ax.set_ylabel("Bien 2 ($x_2$)")
    fig.suptitle("Curvas de indiferencia convexas y TMS decreciente", fontsize=13, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="lower left", frameon=False, fontsize=9.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
