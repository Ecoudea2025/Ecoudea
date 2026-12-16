"""Controles de precios máximos, mínimos y pérdida de eficiencia"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/controles-precios-y-cuotas"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    Q = np.linspace(0, 10, 200)
    ax1.add_patch(Polygon([[3, 4], [3, 8], [5, 6]], closed=True, facecolor=TINTS[theme]["loss"], edgecolor="none", zorder=1, label="$PIE$"))
    ax1.plot(Q, 11 - Q, color=ROLES["c1"], lw=2.4, label="$D$")
    ax1.plot(Q, 1 + Q, color=ROLES["c2"], lw=2.4, label="$S$")
    ax1.axhline(4, color=ROLES["endow"], lw=2.2, ls="--", label="$P_{\\max}=4$")
    ax1.annotate("", xy=(7, 3.2), xytext=(3, 3.2), arrowprops=dict(arrowstyle="<->", color=ROLES["endow"], lw=1.8))
    ax1.text(5, 2.2, "Escasez", ha="center", color=ROLES["endow"], fontweight="bold", bbox=halo(theme))
    ax1.set_title("Precio máximo ($P_{\\max} < P^*$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$Q$"); ax1.set_ylabel("$P$"); ax1.set_xlim(0, 10); ax1.set_ylim(0, 12)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax2.add_patch(Polygon([[3, 4], [3, 8], [5, 6]], closed=True, facecolor=TINTS[theme]["loss"], edgecolor="none", zorder=1, label="$PIE$"))
    ax2.plot(Q, 11 - Q, color=ROLES["c1"], lw=2.4, label="$D$")
    ax2.plot(Q, 1 + Q, color=ROLES["c2"], lw=2.4, label="$S$")
    ax2.axhline(8, color=ROLES["alt"], lw=2.2, ls="--", label="$P_{\\min}=8$")
    ax2.annotate("", xy=(7, 8.8), xytext=(3, 8.8), arrowprops=dict(arrowstyle="<->", color=ROLES["alt"], lw=1.8))
    ax2.text(5, 9.6, "Excedente", ha="center", color=ROLES["alt"], fontweight="bold", bbox=halo(theme))
    ax2.set_title("Precio mínimo ($P_{\\min} > P^*$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$Q$"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 12)
    ax2.legend(loc="lower right", frameon=False, fontsize=8.5)
    fig.suptitle("Controles de precios y pérdida irrecuperable de eficiencia", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
