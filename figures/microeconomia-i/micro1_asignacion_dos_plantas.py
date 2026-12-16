"""Asignación óptima de producción entre dos plantas"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/asignacion-dos-plantas"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.6))
    q = np.linspace(0, 10, 200)
    # CMg1 = 2 + 2q1, CMg2 = 4 + q2 => q1+q2=9 en CMg=10 => q1=4, q2=6? CMg1(4)=10, CMg2(6)=10 => Q=10
    ax.plot(q, 2 + 2 * q, color=ROLES["c1"], lw=2.3, label="$CMg_1(q_1) = 2 + 2q_1$")
    ax.plot(q, 4 + q, color=ROLES["alt"], lw=2.3, label="$CMg_2(q_2) = 4 + q_2$")
    q_sum = np.linspace(1, 10, 200)
    # Suma horizontal para CMg>=4: Q(c) = (c-2)/2 + (c-4) = 1.5c - 5 => c = (Q+5)/1.5
    ax.plot(q_sum, (q_sum + 5) / 1.5, color=ROLES["c2"], lw=2.6, label="$CMg_{\\text{total}}(Q)$ (Suma horiz.)")
    ax.axhline(10, color=accent(theme), ls="--", lw=1.6)
    ax.scatter([4, 6, 10], [10, 10, 10], color=[ROLES["c1"], ROLES["alt"], accent(theme)], s=65, zorder=5)
    ax.text(3.2, 11.5, "$q_1^*=4$", ha="center", color=ROLES["c1"], fontweight="bold", bbox=halo(theme))
    ax.text(6.0, 11.2, "$q_2^*=6$", ha="center", color=ROLES["alt"], fontweight="bold", bbox=halo(theme))
    ax.text(9.6, 11.2, "$Q=10$", ha="center", color=accent(theme), fontweight="bold", bbox=halo(theme))
    ax.set_xlim(0, 11); ax.set_ylim(0, 18)
    ax.set_xlabel("Producción ($q_1, q_2, Q$)"); ax.set_ylabel("Costo marginal ($CMg$)")
    fig.suptitle("Regla de igualación de costos marginales entre dos plantas", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
