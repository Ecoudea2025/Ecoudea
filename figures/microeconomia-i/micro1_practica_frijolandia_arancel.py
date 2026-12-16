"""Práctica 03: comercio internacional y arancel en Frijolandia"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/practica-frijolandia-arancel"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.7))
    Q = np.linspace(0, 12, 250)
    # D: P=12-Q, S: P=Q => Eq autarquia (6,6). Pm=2 => Qd=10, Qs=2, M=8.
    # Arancel t=2 => Pt=4 => Qd=8, Qs=4, M=4. Recaudacion=4*2=8. PIE = 0.5*2*2 + 0.5*2*2 = 4.
    ax.add_patch(Polygon([[4, 2], [8, 2], [8, 4], [4, 4]], closed=True, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1, label="Recaudación ($8$)"))
    ax.add_patch(Polygon([[2, 2], [4, 2], [4, 4]], closed=True, facecolor=TINTS[theme]["loss"], edgecolor="none", zorder=1, label="$PIE$ ($4$)"))
    ax.add_patch(Polygon([[8, 4], [8, 2], [10, 2]], closed=True, facecolor=TINTS[theme]["loss"], edgecolor="none", zorder=1))
    ax.plot(Q, 12 - Q, color=ROLES["c1"], lw=2.4, label="Demanda interna")
    ax.plot(Q, Q, color=ROLES["c2"], lw=2.4, label="Oferta interna")
    ax.axhline(2, color=accent(theme), lw=2.0, ls="--", label="$P_W = 2$")
    ax.axhline(4, color=ROLES["endow"], lw=2.0, ls="-.", label="$P_W + t = 4$")
    ax.set_xlim(0, 12); ax.set_ylim(0, 12.5)
    ax.set_xlabel("Cantidad ($Q$)"); ax.set_ylabel("Precio ($P$)")
    fig.suptitle("Práctica 03: impacto de un arancel específico sobre importaciones", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.96)
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
