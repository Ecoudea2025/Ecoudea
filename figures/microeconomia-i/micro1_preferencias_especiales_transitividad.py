"""Bienes neutrales, males, saciedad y quiebre de transitividad"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/preferencias-especiales-transitividad"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 3, figsize=(12.2, 4.1))
    ax = axes[0]
    for y0 in [2, 5, 8]:
        ax.axhline(y0, color=ROLES["c1"], lw=2.2)
    ax.annotate("", xy=(5, 9.2), xytext=(5, 1.5), arrowprops=dict(arrowstyle="->", color=accent(theme), lw=2.0))
    ax.text(5.3, 6.2, "Mejora", color=accent(theme), fontweight="bold", bbox=halo(theme))
    ax.set_title("(a) $x_1$ neutral", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$ (neutral)")
    ax.set_ylabel("$x_2$ (bien)")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10.5)

    ax = axes[1]
    th = np.linspace(0, 2*np.pi, 200)
    for r, col in [(1.5, accent(theme)), (2.8, ROLES["c1"]), (4.0, t["muted"])]:
        ax.plot(5 + r*np.cos(th), 5 + r*np.sin(th), color=col, lw=2.0)
    ax.scatter([5], [5], color=ROLES["c2"], s=70, zorder=5)
    ax.annotate("Saciedad", xy=(5, 5), xytext=(5.0, 0.5), ha="center", arrowprops=dict(arrowstyle="->", color=ROLES["c2"]), color=ROLES["c2"], fontweight="bold", fontsize=9, bbox=halo(theme))
    ax.set_title("(b) Punto de saciedad", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10.5)

    ax = axes[2]
    x = np.linspace(1.2, 9.5, 200)
    ax.plot(x, 12 / x, color=ROLES["c1"], lw=2.2, label="$U_1$")
    ax.plot(x, 4 + 8 / x - 0.5*x, color=ROLES["c2"], lw=2.2, label="$U_2$")
    ax.scatter([1.6, 4.0, 5.2], [7.5, 3.0, 4.5], color=t["fg"], s=55, zorder=5)
    ax.text(0.5, 8.6, "$A$", fontweight="bold", bbox=halo(theme))
    ax.text(4.3, 1.0, "$B$", fontweight="bold", bbox=halo(theme))
    ax.text(5.4, 4.9, "$C$", fontweight="bold", bbox=halo(theme))
    ax.set_title("(c) Cruce imposible (viola transitividad)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.suptitle("Casos especiales de preferencias e imposibilidad de cruce", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
