"""Problema del polizón (free-rider): equilibrio de Nash vs. óptimo de Samuelson"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from matplotlib.patches import Polygon
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/bienes-publicos-freerider"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    g1 = np.linspace(0, 10, 200)
    # Funciones de mejor respuesta para contribucion voluntaria: g1(g2) = max(0, 6 - 0.5*g2)
    br1 = np.maximum(0, 6.0 - 0.5 * g1) # g2 en eje y -> g1 = 6 - 0.5*g2 => g2 = 12 - 2*g1
    g2_of_g1 = np.maximum(0, 6.0 - 0.5 * g1)
    g1_br_y = np.maximum(0, 12.0 - 2.0 * g1)

    ax.plot(g1, g1_br_y, color=ROLES["c1"], lw=2.4, label="Mejor respuesta Agente 1 ($g_1^*(g_2)$)")
    ax.plot(g1, g2_of_g1, color=ROLES["c2"], lw=2.4, label="Mejor respuesta Agente 2 ($g_2^*(g_1)$)")
    # Recta de optimo social G* = g1 + g2 = 11
    ax.plot([0, 10], [11, 1], color=accent(theme), lw=2.3, ls="--", label="Óptimo de Samuelson ($g_1 + g_2 = G^*$)")

    ax.scatter([4.0], [4.0], color="#e11d48", s=80, zorder=7)
    ax.scatter([5.5], [5.5], color=accent(theme), s=80, zorder=7)
    ax.annotate(r"Equilibrio de Nash $(4, 4)$" + "\n" + r"Subprovisión ($G^{Nash}=8 < G^*$)", xy=(4, 4), xytext=(0.7, 2.0),
                fontsize=9, fontweight="bold", color="#e11d48",
                arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.annotate("Óptimo cooperativo ($G^*=11$)", xy=(5.5, 5.5), xytext=(5.8, 7.8),
                fontsize=9, fontweight="bold", color=accent(theme),
                arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 11.5); ax.set_ylim(0, 12.5)
    ax.set_xlabel("Aporte del Agente 1 ($g_1$)"); ax.set_ylabel("Aporte del Agente 2 ($g_2$)")
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)
    fig.suptitle("Subprovisión privada de bienes públicos por conducta free-rider", fontsize=12, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
