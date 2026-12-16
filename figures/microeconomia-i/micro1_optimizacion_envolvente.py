"""Optimización parametrizada y Teorema de la Envolvente"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/optimizacion-envolvente"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    x = np.linspace(0, 6, 300)
    for a, col, lbl in [(2, ROLES["c1"], "$a=2$ ($x^*=2$)"), (3, ROLES["alt"], "$a=3$ ($x^*=3$)"), (4, accent(theme), "$a=4$ ($x^*=4$)")]:
        ax1.plot(x, -(x - a)**2 + 2 * a + 1, color=col, lw=2.2, label=lbl)
        ax1.scatter([a], [2 * a + 1], color=col, s=60, zorder=5)
    ax1.set_title("Familia de objetivos $f(x,a)$", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$x$")
    ax1.set_ylabel("$f(x,a)$")
    ax1.set_xlim(0, 6)
    ax1.set_ylim(-2, 11)
    ax1.set_xticks([0, 2, 4, 6])
    ax1.legend(loc="lower right", frameon=False, fontsize=9)

    a_vals = np.linspace(1, 5, 200)
    ax2.plot(a_vals, 2 * a_vals + 1, color=ROLES["c2"], lw=2.6, label="$V(a) = \\max_x f(x,a)$")
    for a0 in [2, 3, 4]:
        ax2.scatter([a0], [2 * a0 + 1], color=t["fg"], s=55, zorder=5)
    ax2.annotate("Pendiente: $\\frac{dV}{da} = \\left.\\frac{\\partial f}{\\partial a}\\right|_{x^*} = 2$",
                 xy=(3, 7), xytext=(1.3, 9.2), fontsize=9.5, color=t["fg"], bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=t["fg"], lw=1.2))
    ax2.set_title("Función valor y Teorema de la Envolvente", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("Parámetro ($a$)")
    ax2.set_ylabel("$V(a)$")
    ax2.set_xlim(0.6, 5.4); ax2.set_xticks([1, 2, 3, 4])
    ax2.set_ylim(1.5, 11.8)
    ax2.legend(loc="lower right", frameon=False, fontsize=9)
    fig.suptitle("Estática comparativa mediante el Teorema de la Envolvente", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
