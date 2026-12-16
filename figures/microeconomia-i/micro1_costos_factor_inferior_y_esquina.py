"""Senda de expansión con factor inferior y caso Leontief"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/costos-factor-inferior-y-esquina"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    # Senda que dobla hacia atrás en L (L factor inferior a alta escala)
    K_vals = np.linspace(1, 9, 200)
    L_path = 2.0 + 3.2 * np.sin(0.42 * K_vals) + 0.1 * K_vals
    ax1.plot(L_path, K_vals, color=ROLES["c2"], lw=2.5, label="Senda con factor inferior")
    ax1.scatter([L_path[30], L_path[110], L_path[175]], [K_vals[30], K_vals[110], K_vals[175]], color=accent(theme), s=60, zorder=5)
    ax1.annotate("$L$ se vuelve inferior\n($\\partial L^c / \\partial q < 0$)", xy=(L_path[150], K_vals[150]), xytext=(5.5, 6.8),
                 fontsize=9, color=ROLES["c2"], fontweight="bold", bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=ROLES["c2"]))
    ax1.set_title("(a) Factor inferior en la senda", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$L$"); ax1.set_ylabel("$K$"); ax1.set_xlim(0, 9.5); ax1.set_ylim(0, 10)
    ax1.legend(loc="lower right", frameon=False, fontsize=8.8)

    # Leontief: q = min{L, K}, w=2, r=1 => costo minimo en L=K=q
    for q, col in [(2, t["muted"]), (4, ROLES["alt"]), (6, ROLES["c1"])]:
        ax2.plot([q, q, 9.5], [9.5, q, q], color=col, lw=2.1)
        ax2.plot([0, 1.5*q], [3*q, 0], color=ROLES["c1"], lw=1.4, ls="--")
        ax2.scatter([q], [q], color=accent(theme), s=60, zorder=5)
    ax2.plot([0, 7.5], [0, 7.5], color=ROLES["c2"], lw=2.2, label="Senda Leontief ($L=K$)")
    ax2.set_title("(b) Vértice Leontief (sin tangencia)", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$L$"); ax2.set_xlim(0, 9.5); ax2.set_ylim(0, 10)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.8)
    fig.suptitle("Casos especiales de la senda de expansión de costos", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
