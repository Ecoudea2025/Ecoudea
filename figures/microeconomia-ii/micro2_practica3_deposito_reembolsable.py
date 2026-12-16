"""Sistema de depósito reembolsable para residuos reciclables"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from matplotlib.patches import Polygon
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/practica3-deposito-reembolsable"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    r = np.linspace(0, 10, 250)
    # Beneficio marginal social del reciclaje (evitar daño ambiental) vs costo marginal de recoleccion
    cmg_rec = 1.0 + 0.9 * r
    bmg_soc = 10.0 - 0.6 * r  # r* = 6, BMg=6.4

    ax.add_patch(Polygon([[2.0, 2.8], [2.0, 8.8], [6.0, 6.4]], closed=True, facecolor=TINTS[theme]["loss"],
                         label=r"Pérdida sin depósito ($r_0 \to r^*$)"))
    ax.plot(r, cmg_rec, color=ROLES["c2"], lw=2.5, label="Costo marginal de reciclaje $CMg_R$")
    ax.plot(r, bmg_soc, color=ROLES["c1"], lw=2.5, label="Beneficio marginal social $BMgS$")
    ax.axhline(6.4, color=accent(theme), lw=1.9, ls="--", label="Reembolso óptimo $d^* = BMgS(r^*)$")
    ax.axvline(2.0, color=t["muted"], lw=1.4, ls=":")

    ax.scatter([2.0, 6.0], [2.8, 6.4], color=["#e11d48", accent(theme)], s=75, zorder=7)
    ax.annotate("Sin incentivo ($r_0=2$)", xy=(2.0, 2.8), xytext=(0.4, 4.6), fontsize=9, fontweight="bold",
                color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.annotate("Óptimo con depósito ($r^*=6$)", xy=(6.0, 6.4), xytext=(6.2, 8.2), fontsize=9, fontweight="bold",
                color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 10); ax.set_ylim(0, 11.5)
    ax.set_xlabel("Tasa de retorno / reciclaje ($r$)"); ax.set_ylabel("Valor marginal ($)")
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)
    fig.suptitle("Depósito reembolsable: combinando impuesto al consumo y subsidio al retorno", fontsize=11.8, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
