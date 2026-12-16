"""Caso de esquina en Caja de Edgeworth: preferencias lineales"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/practica1-edgeworth-esquina"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.9))
    # Carlos: U_C = 2W + R -> RMS_C = 2
    # Diana: U_D = W + R -> RMS_D = 1
    # Curva de contrato: borde superior (R_C=10) + borde derecho (W_C=10)
    ax.plot([0, 10, 10], [10, 10, 0], color=accent(theme), lw=3.6, label="Curva de contrato (bordes de la caja)")
    w1 = np.linspace(0.15, 3.85, 100); w2 = np.linspace(0.15, 8.85, 100)
    ax.plot(w1, 8 - 2*w1, color=ROLES["c1"], lw=1.8, ls="--", label="Indif. Carlos ($RMS_C = 2$)")
    ax.plot(w2, 9 - w2, color=ROLES["c2"], lw=1.8, ls=":", label="Indif. Diana ($RMS_D = 1$)")

    ax.scatter([10, 4], [10, 0], color=[accent(theme), "#e11d48"], s=70, zorder=7)
    ax.annotate(r"Esquina eficiente $(10, 10)$" + "\n" + r"(Carlos acapara $W$ primero)", xy=(10, 10), xytext=(3.8, 8.6),
                fontsize=9, fontweight="bold", color=accent(theme),
                arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.annotate(r"Mejora hacia derecha-abajo" + "\n" + r"$RMS_C > RMS_D$", xy=(5, 4), xytext=(5.5, 5.8),
                fontsize=9, color=t["fg"], arrowprops=dict(arrowstyle="->", color=t["fg"]), bbox=halo(theme))

    for sp in ("top", "right"):
        ax.spines[sp].set_visible(True); ax.spines[sp].set_color(t["edge"])
    ax.set_xlim(-0.4, 10.6); ax.set_ylim(-0.4, 10.8); ax.set_xticks([0,2,4,6,8,10]); ax.set_yticks([0,2,4,6,8,10])
    ax.set_xlabel("Whiskey para Carlos ($W_C$)"); ax.set_ylabel("Ron para Carlos ($R_C$)")
    ax.legend(loc="lower left", frameon=False, fontsize=8.3)
    fig.suptitle("Eficiencia de Pareto en esquina con sustitutos perfectos", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
