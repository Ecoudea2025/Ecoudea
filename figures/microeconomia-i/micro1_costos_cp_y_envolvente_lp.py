"""Costos medios y marginales de corto plazo y envolvente LP"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/costos-cp-y-envolvente-lp"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    q = np.linspace(1.2, 12, 300)
    CMe = 30/q + 12 - 2*q + 0.2*q**2
    CVMe = 12 - 2*q + 0.2*q**2
    CMg = 12 - 4*q + 0.6*q**2
    ax1.plot(q, CMg, color=ROLES["c2"], lw=2.4, label="$CMg_{CP}$")
    ax1.plot(q, CMe, color=ROLES["c1"], lw=2.4, label="$CMe_{CP}$")
    ax1.plot(q, CVMe, color=accent(theme), lw=2.2, ls="--", label="$CVMe_{CP}$")
    ax1.scatter([5, 6.72], [7, 12.02], color=[accent(theme), ROLES["c1"]], s=55, zorder=5)
    ax1.set_title("Costos unitarios de corto plazo", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$q$"); ax1.set_ylabel("Costo por unidad"); ax1.set_xlim(0, 12); ax1.set_ylim(0, 28)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.8)

    q2 = np.linspace(1, 13, 300)
    CMe_LP = 0.25 * (q2 - 7)**2 + 6
    ax2.plot(q2, CMe_LP, color=t["fg"], lw=2.6, label="$CMe_{LP}$ (Envolvente)")
    for q0, col in [(3.5, ROLES["c1"]), (7.0, accent(theme)), (10.5, ROLES["alt"])]:
        ql = np.linspace(max(1, q0 - 2.3), min(13, q0 + 2.3), 120)
        slope = 0.5 * (q0 - 7)
        val0 = 0.25 * (q0 - 7)**2 + 6
        ax2.plot(ql, val0 + slope * (ql - q0) + 1.1 * (ql - q0)**2, color=col, lw=1.8, ls="--", label=f"$CMe_{{CP}}$ ($K_{{{int(q0)}}}$)")
        ax2.scatter([q0], [val0], color=col, s=50, zorder=5)
    ax2.set_title("Envolvente de largo plazo", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$q$"); ax2.set_xlim(0, 14); ax2.set_ylim(4, 18)
    ax2.legend(loc="upper center", ncol=2, frameon=False, fontsize=8)
    fig.suptitle("Estructura de costos a corto y largo plazo", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
