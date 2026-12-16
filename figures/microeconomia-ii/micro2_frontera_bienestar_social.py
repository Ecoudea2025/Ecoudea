"""Frontera de Posibilidades de Utilidad y funciones de bienestar social"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/frontera-bienestar-social"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 5.0))
    u1 = np.linspace(0, 10, 300)
    fpu = np.sqrt(np.maximum(0, 100 - 0.6 * u1**2))
    # Ajustemos FPU simple simetrica concava: u2 = 10 - 0.1*u1^2
    fpu = 10.0 - 0.1 * u1**2
    ax.fill_between(u1, 0, fpu, color=TINTS[theme]["save"], label="Utilidades factibles (FPU)")
    ax.plot(u1, fpu, color=ROLES["budget"], lw=2.6, label="FPU (óptimos de Pareto)")

    # Recta Utilitarista (pendiente -1): tangente cuando -0.2 u1 = -1 -> u1 = 5, u2 = 7.5
    ax.plot([1, 9.5], [11.5, 3.0], color=ROLES["c1"], lw=1.8, ls="--", label="Bentham ($W = U_1 + U_2$)")
    # Rawls (45 grados): u1 = u2 -> u1 + 0.1 u1^2 = 10 -> u1 = 6.18
    ur = 6.18
    ax.plot([0, 9.5], [0, 9.5], color=t["muted"], lw=1.3, ls=":")
    ax.plot([ur, 9.8], [9.8, ur], color=ROLES["c2"], lw=0.0) # dummy
    ax.plot([ur, 9.8], [ur, ur], color=ROLES["c2"], lw=2.0, label=r"Rawls ($W = \min(U_1, U_2)$)")
    ax.plot([ur, ur], [ur, 9.8], color=ROLES["c2"], lw=2.0)

    ax.scatter([5.0, ur], [7.5, ur], color=[ROLES["c1"], accent(theme)], s=75, zorder=7)
    ax.annotate("Óptimo Utilitarista $(5, 7.5)$", xy=(5.0, 7.5), xytext=(1.2, 8.8), fontsize=9,
                fontweight="bold", color=ROLES["c1"], arrowprops=dict(arrowstyle="->", color=ROLES["c1"]), bbox=halo(theme))
    ax.annotate("Óptimo Rawlsiano $(6.18, 6.18)$", xy=(ur, ur), xytext=(2.0, 3.5), fontsize=9,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 11); ax.set_ylim(0, 11.5)
    ax.set_xlabel("Utilidad del Agente 1 ($U_1$)"); ax.set_ylabel("Utilidad del Agente 2 ($U_2$)")
    ax.legend(loc="lower left", frameon=False, fontsize=8.2)
    fig.suptitle("Elección sobre la FPU: criterio utilitarista frente a criterio rawlsiano", fontsize=12, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
