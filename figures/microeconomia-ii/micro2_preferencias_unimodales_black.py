"""Preferencias unimodales vs. bimodales y Teorema del Votante Mediano"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/preferencias-unimodales-black"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 2, figsize=(10.6, 4.5))
    x = np.linspace(0, 10, 250)

    ax = axes[0]
    u1 = 9 - 0.8 * np.abs(x - 2.2)
    u2 = 9 - 0.7 * np.abs(x - 5.0)
    u3 = 9 - 0.8 * np.abs(x - 8.2)
    ax.plot(x, u1, color=ROLES["c1"], lw=2.3, label="Votante 1 (pico $2.2$)")
    ax.plot(x, u2, color=accent(theme), lw=2.7, label="Votante mediano $m=5.0$")
    ax.plot(x, u3, color=ROLES["c2"], lw=2.3, label="Votante 3 (pico $8.2$)")
    ax.axvline(5.0, color=accent(theme), ls="--", lw=1.6)
    ax.scatter([5.0], [9.0], color=accent(theme), s=75, zorder=6)
    ax.annotate(r"Ganador Condorcet" + "\n" + r"$x^* = x_{med}$", xy=(5.0, 9.0), xytext=(5.6, 9.4), fontsize=9,
                fontweight="bold", color=accent(theme), bbox=halo(theme))
    ax.set_title("(a) Preferencias unimodales (sin ciclos)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Política pública ($x$)"); ax.set_ylabel("Utilidad $U_i(x)$")
    ax.set_xlim(0, 10); ax.set_ylim(1, 10.8)
    ax.legend(loc="lower center", frameon=False, fontsize=8.2)

    ax = axes[1]
    ax.plot(x, u1, color=ROLES["c1"], lw=2.0, label="Votante 1 (unimodal)")
    ub = 4.5 + 3.5 * np.cos((x - 1.5) * np.pi / 3.5)
    ub = np.where(x < 5, 8.5 - 1.2*(x-1.5)**2/2.5, 8.5 - 1.2*(x-8.5)**2/2.5)
    ub = np.clip(ub, 2.0, 9.5)
    ax.plot(x, ub, color="#e11d48", lw=2.5, label="Votante 2 (bimodal: valle en $5$)")
    ax.scatter([5.0], [2.62], color="#e11d48", s=70, zorder=6)
    ax.annotate(r"Valle interior:" + "\n" + r"rompe unimodalidad", xy=(5.0, 2.62), xytext=(5.2, 4.3), fontsize=9,
                fontweight="bold", color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.set_title("(b) Preferencia bimodal (posible ciclo)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Política pública ($x$)"); ax.set_xlim(0, 10); ax.set_ylim(1, 10.8)
    ax.legend(loc="upper center", frameon=False, fontsize=8.2)

    fig.suptitle("Teorema de Black: de preferencias unimodales al votante mediano", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
