"""Señalización en el mercado laboral: equilibrio separador de Spence"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/spence-equilibrio-separador"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.6, 5.0))
    e = np.linspace(0, 6.5, 250)
    # wH = 10, wL = 4 -> premio = 6
    # cH(e) = 1.0 * e, cL(e) = 2.0 * e -> rango separador: 3 <= e* <= 6
    cL = 2.0 * e
    cH = 1.0 * e
    ax.axvspan(3.0, 6.0, color=TINTS[theme]["save"], label=r"Rango separador válido ($3 \leq e^* \leq 6$)")
    ax.plot(e, cL, color="#e11d48", lw=2.4, label="Costo tipo bajo $c_L(e) = 2e$")
    ax.plot(e, cH, color=ROLES["c1"], lw=2.4, label="Costo tipo alto $c_H(e) = e$")
    ax.axhline(6.0, color=accent(theme), lw=2.0, ls="--", label=r"Premio salarial $\Delta w = w_H - w_L = 6$")

    ax.scatter([3.0, 6.0], [6.0, 6.0], color=[accent(theme), ROLES["c1"]], s=75, zorder=7)
    ax.annotate(r"Mínimo separador $e^*=3$" + "\n" + r"(menor costo social)", xy=(3.0, 6.0), xytext=(0.4, 8.2),
                fontsize=9, fontweight="bold", color=accent(theme),
                arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 6.6); ax.set_ylim(0, 12.5)
    ax.set_xlabel("Nivel de educación / señal ($e$)"); ax.set_ylabel("Costo de señalizar y Premio salarial ($)")
    ax.legend(loc="upper left", frameon=False, fontsize=8.2)
    fig.suptitle("Equilibrio separador de Spence: condición de cruce único", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
