"""Selección adversa en seguros (Rothschild-Stiglitz): equilibrio separador"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/practica5-seleccion-adversa-seguros"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    # Espacio (w1 sin siniestro, w2 con siniestro), dotacion W=(10, 2)
    # Riesgo alto p_H=0.5 -> recta justa pasa por (10,2): w2 = 12 - w1 -> seguro total (6, 6)
    # Riesgo bajo p_L=0.2 -> recta justa pasa por (10,2): w2 = 42 - 4*w1 -> seguro total (8.4, 8.4)
    ax.plot([1.0, 10.2], [1.0, 10.2], color=t["muted"], lw=1.4, ls=":", label="Certeza ($w_1 = w_2$)")
    x1 = np.linspace(4.5, 10.2, 100)
    ax.plot(x1, 12.0 - x1, color="#e11d48", lw=2.3, label="Actuarialmente justa Riesgo Alto ($p_H=0.5$)")
    x2 = np.linspace(7.8, 10.2, 100)
    ax.plot(x2, 42.0 - 4.0*x2, color=ROLES["c1"], lw=2.3, label="Actuarialmente justa Riesgo Bajo ($p_L=0.2$)")

    # Contrato separador para L sobre recta justa de L que no atrae a H: (8.8, 6.8) aprox
    ax.scatter([10, 6.0, 8.85], [2.0, 6.0, 6.6], color=[t["fg"], "#e11d48", accent(theme)], s=70, zorder=7)
    ax.annotate(r"Dotación $\omega=(10,2)$", xy=(10, 2), xytext=(6.8, 1.0), fontsize=9, fontweight="bold",
                color=t["fg"], arrowprops=dict(arrowstyle="->", color=t["fg"]), bbox=halo(theme))
    ax.annotate("Contrato $H$ (cobertura total)", xy=(6, 6), xytext=(1.5, 6.2), fontsize=9, fontweight="bold",
                color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.annotate("Contrato $L$ (cobertura parcial)", xy=(8.85, 6.6), xytext=(4.8, 9.0), fontsize=9, fontweight="bold",
                color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0.5, 11); ax.set_ylim(0.5, 10.8)
    ax.set_xlabel("Riqueza sin siniestro ($w_1$)"); ax.set_ylabel("Riqueza con siniestro ($w_2$)")
    ax.legend(loc="lower left", frameon=False, fontsize=8.2)
    fig.suptitle("Equilibrio separador de Rothschild-Stiglitz: racionamiento para el bajo riesgo", fontsize=11.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
