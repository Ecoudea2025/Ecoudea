"""Problema Principal-Agente: restricción de participación (IR) e incentivos (IC)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/riesgo-moral-contrato"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    w_ex = np.linspace(0, 14, 250)
    # Espacio de pagos contingentes (w_E = exito, w_F = fracaso)
    # Certeza (first-best): w_E = w_F = 4
    # Restriccion IC: w_E - w_F >= 4 -> w_F <= w_E - 4
    ic = w_ex - 4.0
    # Restriccion IR: 0.75*w_E + 0.25*w_F >= 6 -> w_F >= 24 - 3*w_E
    ir = 24.0 - 3.0 * w_ex

    ax.fill_between(w_ex, np.maximum(0, ir), np.maximum(0, ic), where=(ic >= ir) & (ic >= 0),
                    color=TINTS[theme]["save"], label="Contratos factibles (IR + IC)")
    ax.plot([0.5, 11.2], [0.5, 11.2], color=t["muted"], lw=1.4, ls=":", label="Seguro total ($w_E = w_F$)")
    ax.plot(w_ex[ic>=0.4], ic[ic>=0.4], color=ROLES["c1"], lw=2.4, label=r"Restricción IC ($w_E - w_F \geq \Delta)$")
    ax.plot(w_ex[ir>=0.4], ir[ir>=0.4], color=ROLES["c2"], lw=2.4, label=r"Restricción IR ($E[u] \geq \bar{u}$)")

    # Interseccion IC & IR: w_E - 4 = 24 - 3*w_E -> 4*w_E = 28 -> w_E = 7, w_F = 3
    ax.scatter([6.0, 7.0], [6.0, 3.0], color=[t["fg"], accent(theme)], s=75, zorder=7)
    ax.annotate(r"First-best $(6,6)$" + "\n" + r"(esfuerzo observable)", xy=(6, 6), xytext=(1.4, 8.2), fontsize=9,
                fontweight="bold", color=t["fg"], arrowprops=dict(arrowstyle="->", color=t["fg"]), bbox=halo(theme))
    ax.annotate(r"Second-best $(7,3)$" + "\n" + r"(incentivo con riesgo)", xy=(7, 3), xytext=(8.5, 1.5), fontsize=9,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 12.5); ax.set_ylim(0, 11.5)
    ax.set_xlabel("Pago en éxito ($w_E$)"); ax.set_ylabel("Pago en fracaso ($w_F$)")
    ax.legend(loc="upper left", frameon=False, fontsize=8.2)
    fig.suptitle("Riesgo moral: intercambio entre seguro e incentivos (Second-Best)", fontsize=12, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
