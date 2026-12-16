"""Paradoja del agua y el diamante: utilidad total vs marginal"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/paradoja-agua-diamante"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    q = np.linspace(0.5, 10, 250)
    ut_agua = 12 * np.log(1 + q)
    ut_diam = 4.5 * np.log(1 + 2.2 * q)
    ax1.plot(q, ut_agua, color=ROLES["c1"], lw=2.5, label="Agua ($UT$ alta)")
    ax1.plot(q, ut_diam, color=ROLES["alt"], lw=2.5, label="Diamantes ($UT$ menor)")
    ax1.scatter([8.5, 1.2], [12*np.log(9.5), 4.5*np.log(1+2.64)], color=[ROLES["c1"], ROLES["alt"]], s=65, zorder=5)
    ax1.text(5.8, 17.5, "Consumo abundante", color=ROLES["c1"], fontsize=9.5, fontweight="bold", bbox=halo(theme))
    ax1.text(1.5, 4.2, "Consumo escaso", color=ROLES["alt"], fontsize=9.5, fontweight="bold", bbox=halo(theme))
    ax1.set_title("Utilidad Total ($UT$)", fontsize=11.5, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("Cantidad ($q$)")
    ax1.set_ylabel("Utilidad total")
    ax1.set_xlim(0, 10.5)
    ax1.set_ylim(0, 31)
    ax1.legend(loc="lower right", frameon=False, fontsize=9)

    umg_agua = 12 / (1 + q)
    umg_diam = 9.9 / (1 + 2.2 * q)
    ax2.plot(q, umg_agua, color=ROLES["c1"], lw=2.5, label="$UMg$ agua")
    ax2.plot(q, umg_diam, color=ROLES["alt"], lw=2.5, label="$UMg$ diamante")
    ax2.scatter([8.5], [12/9.5], color=ROLES["c1"], s=70, zorder=5)
    ax2.scatter([1.2], [9.9/3.64], color=ROLES["alt"], s=70, zorder=5)
    ax2.annotate("$p_{\\text{agua}}$ bajo", xy=(8.5, 1.26), xytext=(6.2, 2.8),
                 fontsize=9.5, fontweight="bold", color=ROLES["c1"], bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=ROLES["c1"]))
    ax2.annotate("$p_{\\text{diam}}$ alto", xy=(1.2, 2.72), xytext=(2.8, 4.5),
                 fontsize=9.5, fontweight="bold", color=ROLES["alt"], bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=ROLES["alt"]))
    ax2.set_title("Utilidad Marginal ($UMg$)", fontsize=11.5, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("Cantidad ($q$)")
    ax2.set_ylabel("Precio / Utilidad marginal")
    ax2.set_xlim(0, 10.5)
    ax2.set_ylim(0, 7.5)
    ax2.legend(loc="upper right", frameon=False, fontsize=9)
    fig.suptitle("Resolución marginalista de la paradoja agua-diamante", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
