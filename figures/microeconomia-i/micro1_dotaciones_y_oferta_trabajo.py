"""Dotaciones iniciales y curva de oferta de trabajo"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/dotaciones-y-oferta-trabajo"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    ax1.plot([0, 10], [10, 0], color=ROLES["c1"], lw=2.2, label="RP inicial ($p_1/p_2=1$)")
    ax1.plot([0, 7.5], [15, 0], color=ROLES["c2"], lw=2.2, ls="--", label="Sube $p_1$ (pivote en $\\omega$)")
    ax1.scatter([5], [5], color=t["fg"], s=75, zorder=6)
    ax1.text(5.3, 5.2, "$\\omega$", fontweight="bold", bbox=halo(theme))
    ax1.text(3.8, 11.5, "Vendedor neto\n($x_1 < \\omega_1$)", color=ROLES["c2"], fontsize=8.8, fontweight="bold", bbox=halo(theme))
    ax1.text(8.2, 3.2, "Comprador neto\n($x_1 > \\omega_1$)", color=ROLES["c1"], fontsize=8.8, fontweight="bold", bbox=halo(theme))
    ax1.set_title("Restricción con dotación inicial", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$x_1$"); ax1.set_ylabel("$x_2$"); ax1.set_xlim(0, 11.5); ax1.set_ylim(0, 15.5)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.5)

    w = np.linspace(1, 12, 250)
    L_s = 10 * w * np.exp(-0.14 * w) + 2
    ax2.plot(L_s, w, color=ROLES["alt"], lw=2.6, label="Oferta $L^s(w)$")
    w_peak = 1 / 0.14
    L_peak = 10 * w_peak * np.exp(-1) + 2
    ax2.axhline(w_peak, color=t["muted"], ls=":", lw=1.3)
    ax2.scatter([L_peak], [w_peak], color=ROLES["c2"], s=60, zorder=5)
    ax2.text(12.0, 4.8, "$ES > |EI|$ (+)", color=accent(theme), fontsize=9, fontweight="bold", bbox=halo(theme))
    ax2.text(16, 9.8, "$|EI| > ES$ (hacia atrás)", color=ROLES["c2"], fontsize=9, fontweight="bold", bbox=halo(theme))
    ax2.set_title("Oferta de trabajo doblada hacia atrás", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("Horas ($L$)"); ax2.set_ylabel("Salario real ($w$)"); ax2.set_xlim(10, 32); ax2.set_ylim(1, 12.5)
    ax2.legend(loc="lower right", frameon=False, fontsize=9)
    fig.suptitle("Economías con dotaciones y oferta laboral", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
