"""Producción a corto plazo: producto total, medio y marginal"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/produccion-corto-plazo"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 2, 1, figsize=(8.2, 6.8), sharex=True)
    L = np.linspace(0, 10.5, 300)
    PT = 6 * L**2 - 0.5 * L**3
    PMg = 12 * L - 1.5 * L**2
    PMe = 6 * L - 0.5 * L**2

    ax1.plot(L, PT, color=ROLES["c1"], lw=2.6, label="Producto total $PT(L)$")
    ax1.plot([0, 6], [0, 6*36 - 0.5*216], color=t["muted"], ls="--", lw=1.3)
    ax1.scatter([4, 6, 8], [6*16-0.5*64, 6*36-0.5*216, 6*64-0.5*512], color=[ROLES["endow"], accent(theme), ROLES["c2"]], s=60, zorder=5)
    ax1.axvline(6, color=accent(theme), ls=":", lw=1.2)
    ax1.axvline(8, color=ROLES["c2"], ls=":", lw=1.2)
    ax1.text(2.5, 118, "Etapa I", color=ROLES["endow"], fontweight="bold")
    ax1.text(7.0, 136, "Etapa II", ha="center", color=accent(theme), fontweight="bold")
    ax1.text(9.3, 136, "Etapa III", ha="center", color=ROLES["c2"], fontweight="bold")
    ax1.set_ylabel("Producto total ($q$)")
    ax1.set_xlim(0, 10.5); ax1.set_ylim(0, 145)
    ax1.legend(loc="upper left", frameon=False, fontsize=9)

    ax2.plot(L, PMg, color=ROLES["c2"], lw=2.4, label="$PMg_L$")
    ax2.plot(L, PMe, color=accent(theme), lw=2.4, label="$PMe_L$")
    ax2.axhline(0, color=t["fg"], lw=1.0)
    ax2.axvline(6, color=accent(theme), ls=":", lw=1.2)
    ax2.axvline(8, color=ROLES["c2"], ls=":", lw=1.2)
    ax2.scatter([4, 6, 8], [24, 18, 0], color=[ROLES["endow"], accent(theme), ROLES["c2"]], s=60, zorder=5)
    ax2.annotate("Máximo $PMe_L = PMg_L$", xy=(6, 18), xytext=(6.6, 22), fontsize=9, color=t["fg"], bbox=halo(theme),
                 arrowprops=dict(arrowstyle="->", color=t["fg"]))
    ax2.set_xlabel("Trabajo ($L$)"); ax2.set_ylabel("$PMe_L$ / $PMg_L$")
    ax2.set_xlim(0, 10.5); ax2.set_ylim(-8, 29)
    ax2.legend(loc="upper right", frameon=False, fontsize=9)
    fig.suptitle("Las tres etapas de la producción a corto plazo", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
