"""Modelo Tobón-Vasco de mitigación con salto discontinuo"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/tobon-vasco-mitigacion"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    a = np.linspace(0, 10, 300)
    # Costo marginal de abatimiento continuo vs salto fijo de tecnologia limpia en a_umbral = 5
    cmga = 1.2 * a
    t_alta = 7.5
    t_baja = 4.2

    ax.fill_between(a[a<=6.25], 0, cmga[a<=6.25], color=TINTS[theme]["excl"], label="Costo total de abatimiento")
    ax.plot(a, cmga, color=ROLES["c1"], lw=2.5, label="$CMgA(a)$")
    ax.axhline(t_baja, color=ROLES["c2"], lw=1.8, ls="--", label="Tasa baja ($t_1$): prefiere pagar tasa")
    ax.axhline(t_alta, color=accent(theme), lw=2.0, ls="--", label="Tasa alta ($t_2 > CMgA$): adopta mitigación")

    ax.scatter([3.5, 6.25], [t_baja, t_alta], color=[ROLES["c2"], accent(theme)], s=70, zorder=7)
    ax.annotate(r"Umbral $a_1$: paga multa" + "\n" + r"sobre emisiones restantes", xy=(3.5, t_baja), xytext=(4.5, 2.2),
                fontsize=9, color=ROLES["c2"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=ROLES["c2"]), bbox=halo(theme))
    ax.annotate("Salto hacia mitigación $a_2^*$", xy=(6.25, t_alta), xytext=(2.0, 9.2),
                fontsize=9, color=accent(theme), fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 10); ax.set_ylim(0, 12.2)
    ax.set_xlabel("Nivel de mitigación / abatimiento ($a$)"); ax.set_ylabel("Tasa y Costo marginal ($)")
    ax.legend(loc="upper left", frameon=False, fontsize=8.2)
    fig.suptitle("Decisión óptima de mitigación frente a tasas ambientales (Tobón-Vasco)", fontsize=12, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
