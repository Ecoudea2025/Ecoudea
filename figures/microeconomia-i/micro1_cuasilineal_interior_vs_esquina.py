"""Utilidad cuasilineal: solución interior vs esquina según ingreso"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/cuasilineal-interior-vs-esquina"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    # U = 4*sqrt(x1) + x2, p1=1, p2=1 => TMS = 2/sqrt(x1) = 1 => x1* = 4
    x = np.linspace(0.2, 10, 250)
    # W=8 => x1*=4, x2*=4, U*=12
    ax1.plot([0, 8], [8, 0], color=ROLES["c1"], lw=2.4, label="RP ($W=8$)")
    ax1.plot(x, 12 - 4*np.sqrt(x), color=ROLES["alt"], lw=2.3, label="$U^*=12$")
    ax1.scatter([4], [4], color=accent(theme), s=75, zorder=5)
    ax1.text(4.3, 4.4, "Interior $(4, 4)$", fontweight="bold", color=accent(theme), bbox=halo(theme))
    ax1.set_title("$W=8 > p_1 x_1^*$: solución interior", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$x_1$"); ax1.set_ylabel("$x_2$"); ax1.set_xlim(0, 9.5); ax1.set_ylim(0, 13.0); ax1.set_yticks([0, 2, 4, 6, 8, 12]); ax1.set_xticks([0, 2, 4, 6, 8])
    ax1.legend(loc="upper right", frameon=False, fontsize=9)

    # W=2.5 => esquina (2.5, 0), U*=4*sqrt(2.5)=6.32
    ax2.plot([0, 2.5], [2.5, 0], color=ROLES["c1"], lw=2.4, label="RP ($W=2.5$)")
    u_esq = 4*np.sqrt(2.5)
    ax2.plot(x, u_esq - 4*np.sqrt(x), color=ROLES["c2"], lw=2.3, label=f"$U^*={u_esq:.2f}$")
    ax2.scatter([2.5], [0], color=ROLES["c2"], s=75, zorder=5)
    ax2.annotate("Esquina $(2.5, 0)$\n$TMS > p_1/p_2$", xy=(2.5, 0), xytext=(3.6, 2.2),
                 fontsize=9.5, fontweight="bold", color=ROLES["c2"], bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=ROLES["c2"]))
    ax2.set_title("$W=2.5 < p_1 x_1^*$: solución de esquina", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$x_1$"); ax2.set_xlim(0, 9.5); ax2.set_ylim(0, 13.0); ax2.set_yticks([0, 2, 4, 6, 8, 12]); ax2.set_xticks([0, 2, 4, 6, 8])
    ax2.legend(loc="upper right", frameon=False, fontsize=9)
    fig.suptitle("Efecto umbral del ingreso en preferencias cuasilineales", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
