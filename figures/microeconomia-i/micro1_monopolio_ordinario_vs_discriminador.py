"""Monopolista ordinario vs discriminador perfecto en apartamentos"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/monopolio-ordinario-vs-discriminador"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    q = np.linspace(0, 90, 250)
    # p = 1000 - 10Q => IMg = 1000 - 20Q => Qm = 50, pm = 500; si capacidad S = 70
    p = 1000 - 10 * q
    img = 1000 - 20 * q
    ax1.fill_between(q[q <= 50], 0, 500, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1)
    ax1.add_patch(Polygon([[50, 0], [50, 500], [70, 300], [70, 0]], closed=True, facecolor=TINTS[theme]["loss"], edgecolor="none", zorder=1))
    ax1.plot(q, p, color=ROLES["c1"], lw=2.4, label="Demanda $p(Q)$")
    ax1.plot(q[q <= 50], img[q <= 50], color=ROLES["c2"], lw=2.0, ls="--", label="$IMg$")
    ax1.axvline(70, color=t["muted"], lw=2.0, ls=":", label="Capacidad $S=70$")
    ax1.scatter([50], [500], color=ROLES["c2"], s=65, zorder=5)
    ax1.text(24, 150, "Ingreso\n$p_m Q_m$", ha="center", color=ROLES["c1"], fontweight="bold", bbox=halo(theme))
    ax1.text(60, 130, "PIE", ha="center", color=ROLES["c2"], fontweight="bold", bbox=halo(theme))
    ax1.set_title("Monopolista ordinario ($Q_m=50 < S$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$Q$")
    ax1.set_ylabel("$p$")
    ax1.set_xlim(0, 95)
    ax1.set_ylim(0, 1080)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax2.fill_between(q[q <= 70], 0, 1000 - 10 * q[q <= 70], facecolor=TINTS[theme]["save"], edgecolor="none", zorder=1)
    ax2.plot(q, p, color=ROLES["c1"], lw=2.4, label="Demanda $p(Q)$")
    ax2.axvline(70, color=t["muted"], lw=2.0, ls=":", label="Capacidad $S=70$")
    ax2.scatter([70], [300], color=accent(theme), s=65, zorder=5)
    ax2.text(28, 220, "Excedente\n($Q=70$)", ha="center", color=accent(theme), fontweight="bold", bbox=halo(theme))
    ax2.set_title("Monopolista discriminador perfecto", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$Q$")
    ax2.set_ylabel("$p$")
    ax2.set_xlim(0, 95)
    ax2.set_ylim(0, 1080)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.suptitle("Asignación de apartamentos según régimen monopolístico", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
