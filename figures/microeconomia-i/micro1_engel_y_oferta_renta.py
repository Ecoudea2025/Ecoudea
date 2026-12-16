"""Curva oferta-renta y curvas de Engel"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/engel-y-oferta-renta"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    for W, col in [(4, t["muted"]), (8, ROLES["c1"]), (12, ROLES["alt"])]:
        ax1.plot([0, W], [W, 0], color=col, lw=1.8)
        x = np.linspace(max(0.6, W/2 - 2.5), min(12.5, W/2 + 4), 150)
        ax1.plot(x, (W/2)**2 / x, color=col, lw=1.5, ls="--")
        ax1.scatter([W/2], [W/2], color=accent(theme), s=55, zorder=5)
    ax1.plot([0, 7.5], [0, 7.5], color=ROLES["c2"], lw=2.3, label="Senda de expansión")
    ax1.set_title("Curva oferta-renta", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$x_1$"); ax1.set_ylabel("$x_2$"); ax1.set_xlim(0, 13); ax1.set_ylim(0, 13)
    ax1.legend(loc="upper right", frameon=False, fontsize=9)

    W_vals = np.linspace(0, 14, 200)
    ax2.plot(W_vals, 0.5 * W_vals, color=ROLES["c1"], lw=2.4, label="Homotético ($\\epsilon_W = 1$)")
    ax2.plot(W_vals, 0.04 * W_vals**2, color=accent(theme), lw=2.2, ls="--", label="Lujo ($\\epsilon_W > 1$)")
    ax2.plot(W_vals, np.maximum(0, 4.5 * np.sin(W_vals / 4.2)), color=ROLES["c2"], lw=2.2, ls="-.", label="Normal $\\to$ Inferior")
    ax2.set_title("Curvas de Engel", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("Ingreso ($W$)"); ax2.set_ylabel("$x_1^*$"); ax2.set_xlim(0, 14); ax2.set_ylim(0, 8.5)
    ax2.legend(loc="upper left", frameon=False, fontsize=8.8)
    fig.suptitle("Respuesta de la demanda ante variaciones del ingreso", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
