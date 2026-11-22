"""Curvas de funcion de potencia (1 - beta) segun tamano muestral n.

Genera: public/assets/figures/estadistica/potencia-n-{light,dark}.svg
Uso: python figures/estadistica_potencia_n.py [--theme light|dark|both]
"""
import sys
import math
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, PALETTE, THEMES, OUTDIR_MD, label, flow


def norm_cdf(x):
    if np.isscalar(x):
        return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))
    return 0.5 * (1.0 + np.vectorize(math.erf)(np.asarray(x) / math.sqrt(2.0)))


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.4))
    t = THEMES[theme]

    delta = np.linspace(0, 1.0, 300)
    z_alpha = 1.6448536269514722  # norm.ppf(0.95)

    curves = [
        (20, PALETTE["micro"]),
        (50, PALETTE["macro"]),
        (150, PALETTE["econometria"]),
        (500, PALETTE["estadistica"]),
    ]
    for n, col in curves:
        pwr = 1.0 - norm_cdf(z_alpha - delta * np.sqrt(n))
        ax.plot(delta, pwr, color=col, lw=2.3, zorder=2)

    ax.axhline(0.05, color=PALETTE["matematicas"], ls=":", lw=1.4, zorder=1)
    ax.axhline(0.80, color=t["muted"], ls="--", lw=1.3, zorder=1)

    # Etiquetas en zonas despejadas con flechas cortas
    label(ax, 0.01, 0.65, "n = 500", PALETTE["estadistica"], theme, ha="left", fontsize=9.5)
    flow(ax, (0.08, 0.56), (0.04, 0.61), PALETTE["estadistica"], lw=1.2)

    label(ax, 0.21, 0.42, "n = 150", PALETTE["econometria"], theme, ha="left", fontsize=9.5)
    label(ax, 0.38, 0.48, "n = 50", PALETTE["macro"], theme, ha="left", fontsize=9.5)
    label(ax, 0.58, 0.50, "n = 20", PALETTE["micro"], theme, ha="left", fontsize=9.5)

    label(ax, 0.80, 0.11, r"$\alpha = 0.05$ (en $\delta=0$)", PALETTE["matematicas"], theme, ha="center", fontsize=9)
    label(ax, 0.80, 0.84, "Potencia mínima deseada (0.80)", t["muted"], theme, ha="center", fontsize=9)

    ax.set_xlabel(r"Tamaño del efecto estandarizado ($\delta = |\mu_1 - \mu_0| / \sigma$)", fontsize=11, fontweight="bold")
    ax.set_ylabel(r"Potencia estadística ($1 - \beta$)", fontsize=11, fontweight="bold")
    ax.set_xlim(-0.04, 1.04)
    ax.set_ylim(0, 1.06)
    return fig


if __name__ == "__main__":
    arg = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if arg == "both" else [arg]):
        save(draw(th), "estadistica/potencia-n", theme=th, outdir=OUTDIR_MD)
