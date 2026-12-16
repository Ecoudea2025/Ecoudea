"""Normas uniformes frente a impuestos/permisos con costos heterogéneos"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from matplotlib.patches import Polygon
from style import setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/normas-vs-impuestos"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 2, figsize=(10.6, 4.5))
    a = np.linspace(0, 10, 200)

    # Firma 1 (barata): CMgA1 = 1.0 * a; Firma 2 (cara): CMgA2 = 2.0 * a
    # Meta total A = 9 -> norma uniforme: a1=4.5, a2=4.5
    # Optimo costo-efectivo: t* = a1 = 2*a2, a1+a2=9 -> a2=3, a1=6, t*=6
    ax = axes[0]
    ax.fill_between(a[a<=4.5], 0, a[a<=4.5], color=TINTS[theme]["excl"])
    ax.fill_between(a[a<=6.0], 0, a[a<=6.0], color=TINTS[theme]["save"])
    ax.add_patch(Polygon([[4.5, 0], [6.0, 0], [6.0, 6.0], [4.5, 4.5]], closed=True, facecolor=TINTS[theme]["save"], label="Abatimiento extra eficiente"))
    ax.plot(a, 1.0*a, color=ROLES["c1"], lw=2.5, label="$CMgA_1 = a_1$ (tecnología limpia)")
    ax.axhline(6.0, color=accent(theme), lw=1.8, ls="--", label="Tasa $t^* = 6$")
    ax.axvline(4.5, color=t["muted"], lw=1.4, ls=":")
    ax.scatter([4.5, 6.0], [4.5, 6.0], color=[t["fg"], accent(theme)], s=65, zorder=6)
    ax.annotate("$a_1^*=6$", xy=(6, 6), xytext=(6.4, 7.6), fontsize=9.5, fontweight="bold", color=accent(theme),
                arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.set_title("(a) Firma 1 (bajo costo de abatimiento)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Abatimiento $a_1$"); ax.set_ylabel("$CMgA$ ($)")
    ax.set_xlim(0, 9.5); ax.set_ylim(0, 12.5)
    ax.legend(loc="upper left", frameon=False, fontsize=8.2)

    ax = axes[1]
    ax.add_patch(Polygon([[3.0, 0], [4.5, 0], [4.5, 9.0], [3.0, 6.0]], closed=True, facecolor=TINTS[theme]["loss"], label="Sobrecosto evitado por tasa"))
    ax.plot(a, 2.0*a, color=ROLES["c2"], lw=2.5, label="$CMgA_2 = 2a_2$ (tecnología cara)")
    ax.axhline(6.0, color=accent(theme), lw=1.8, ls="--", label="Tasa $t^* = 6$")
    ax.axvline(4.5, color=t["muted"], lw=1.4, ls=":")
    ax.scatter([4.5, 3.0], [9.0, 6.0], color=["#e11d48", accent(theme)], s=65, zorder=6)
    ax.annotate("Norma $4.5$ ($CMgA_2=9$)", xy=(4.5, 9.0), xytext=(4.8, 10.5), fontsize=9, fontweight="bold",
                color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.annotate("$a_2^*=3$", xy=(3, 6), xytext=(0.7, 7.8), fontsize=9.5, fontweight="bold",
                color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.set_title("(b) Firma 2 (alto costo de abatimiento)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Abatimiento $a_2$")
    ax.set_xlim(0, 9.5); ax.set_ylim(0, 12.5)
    ax.legend(loc="upper left", frameon=False, fontsize=8.2)

    fig.suptitle("Principio de equimarginalidad: por qué la tasa ambiental supera a la norma uniforme", fontsize=12, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
