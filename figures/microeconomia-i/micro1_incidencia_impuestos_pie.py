"""Incidencia fiscal y triángulo de Harberger (PIE)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/incidencia-impuestos-pie"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.7))
    Q = np.linspace(0, 10, 200)
    ax.add_patch(Polygon([[0, 4.5], [3, 4.5], [3, 7.5], [0, 7.5]], closed=True, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1, label="Carga consumidor ($9$)"))
    ax.add_patch(Polygon([[0, 3.5], [3, 3.5], [3, 4.5], [0, 4.5]], closed=True, facecolor=TINTS[theme]["save"], edgecolor="none", zorder=1, label="Carga productor ($3$)"))
    ax.add_patch(Polygon([[3, 3.5], [3, 7.5], [5, 4.5]], closed=True, facecolor=TINTS[theme]["loss"], edgecolor="none", zorder=1, label="$PIE = 4$"))
    ax.plot(Q, 12 - 1.5*Q, color=ROLES["c1"], lw=2.5, label="Demanda (inelástica)")
    ax.plot(Q, 2 + 0.5*Q, color=ROLES["c2"], lw=2.5, label="Oferta (elástica)")
    ax.plot(Q, 6 + 0.5*Q, color=ROLES["c2"], lw=1.8, ls="--", label="$S + t$ ($t=4$)")
    ax.scatter([5, 3, 3], [4.5, 7.5, 3.5], color=t["fg"], s=60, zorder=6)
    ax.annotate("$E^*$", xy=(5, 4.5), xytext=(6.6, 5.8), arrowprops=dict(arrowstyle="->", color=t["fg"]), fontweight="bold", bbox=halo(theme))
    ax.annotate("$P_D=7.5$", xy=(3, 7.5), xytext=(4.8, 9.2), arrowprops=dict(arrowstyle="->", color=ROLES["c1"]), fontweight="bold", color=ROLES["c1"], bbox=halo(theme))
    ax.text(3.2, 2.8, "$P_O=3.5$", fontweight="bold", color=accent(theme), bbox=halo(theme))
    ax.set_xlim(0, 9); ax.set_ylim(0, 12.5)
    ax.set_xlabel("Cantidad ($Q$)"); ax.set_ylabel("Precio ($P$)")
    fig.suptitle("Incidencia económica del impuesto y pérdida de eficiencia", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
