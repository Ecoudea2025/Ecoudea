"""Seguros en estados contingentes y Línea del Mercado de Valores (CAPM)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/seguros-capm-sml"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 2, figsize=(10.6, 4.5))

    # Panel (a): Seguro completo en espacio contingente
    ax = axes[0]
    w1 = np.linspace(1.5, 10, 200)
    ax.plot([0, 10], [0, 10], color=t["muted"], lw=1.5, ls=":", label="Recta de certidumbre ($w_1=w_2$)")
    # Dotacion sin seguro: w1=10 (sin siniestro), w2=2 (con siniestro); prob=0.25 -> prima justa = 0.25
    # Recta justa: 0.75*w1 + 0.25*w2 = 0.75*10 + 0.25*2 = 8 -> w2 = 32 - 3*w1
    xs = np.linspace(7.2, 10.2, 80)
    ax.plot(xs, 32.0 - 3.0*xs, color=ROLES["c1"], lw=2.3, label="Restricción prima justa")
    ax.scatter([10, 8], [2, 8], color=["#e11d48", accent(theme)], s=70, zorder=6)
    ax.annotate(r"Sin seguro" + "\n" + r"$(10, 2)$", xy=(10, 2), xytext=(6.6, 1.5), fontsize=8.8, fontweight="bold",
                color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.annotate(r"Seguro total" + "\n" + r"$(8, 8)$", xy=(8, 8), xytext=(4.2, 8.6), fontsize=8.8, fontweight="bold",
                color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.set_title("(a) Seguro completo bajo prima actuarialmente justa", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Riqueza sin siniestro ($w_1$)"); ax.set_ylabel("Riqueza con siniestro ($w_2$)")
    ax.set_xlim(0, 11); ax.set_ylim(0, 11)
    ax.legend(loc="lower left", frameon=False, fontsize=8.2)

    # Panel (b): SML del CAPM
    ax = axes[1]
    beta = np.linspace(0, 2.0, 200)
    rf, rm = 0.04, 0.10
    sml = rf + beta * (rm - rf)
    ax.plot(beta, sml*100, color=accent(theme), lw=2.6, label=r"$E[R_i] = R_f + \beta_i(E[R_m]-R_f)$")
    ax.scatter([0, 1.0, 1.4], [rf*100, rm*100, 14.2], color=[t["fg"], ROLES["c1"], ROLES["budget"]], s=70, zorder=6)
    ax.annotate(r"Mercado ($\beta=1$)", xy=(1.0, 10.0), xytext=(1.1, 7.6), fontsize=8.8, fontweight="bold",
                color=ROLES["c1"], arrowprops=dict(arrowstyle="->", color=ROLES["c1"]), bbox=halo(theme))
    ax.annotate(r"Activo infravalorado" + "\n" + r"($\alpha > 0$)", xy=(1.4, 14.2), xytext=(0.45, 14.8), fontsize=8.8, fontweight="bold",
                color=ROLES["budget"], arrowprops=dict(arrowstyle="->", color=ROLES["budget"]), bbox=halo(theme))
    ax.set_title("(b) Línea del Mercado de Valores (CAPM)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel(r"Riesgo sistemático ($\beta_i$)"); ax.set_ylabel("Retorno esperado (%)")
    ax.set_xlim(-0.05, 2.1); ax.set_ylim(2, 17.5)
    ax.legend(loc="lower right", frameon=False, fontsize=8.2)

    fig.suptitle("Mercados de riesgo: cobertura de seguros y valoración de activos (CAPM)", fontsize=12, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
