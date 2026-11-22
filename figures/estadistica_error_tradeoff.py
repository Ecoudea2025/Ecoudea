"""Frontera de compensacion (trade-off) entre Error Tipo I (alfa) y Error Tipo II (beta).

Genera: public/assets/figures/estadistica/error-tradeoff-{light,dark}.svg
Uso: python figures/estadistica_error_tradeoff.py [--theme light|dark|both]
"""
import sys
sys.path.insert(0, "figures")
import numpy as np
from scipy.stats import norm
from style import setup_eco, save, PALETTE, THEMES, OUTDIR_MD, label, flow


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.4))
    t = THEMES[theme]

    alphas = np.linspace(0.002, 0.45, 300)
    z_a = norm.ppf(1 - alphas)

    ncp1 = 0.35 * np.sqrt(20)
    ncp2 = 0.35 * np.sqrt(50)

    beta1 = norm.cdf(z_a - ncp1)
    beta2 = norm.cdf(z_a - ncp2)

    c1 = PALETTE["micro"]
    c2 = PALETTE["estadistica"]
    c_pt = PALETTE["macro"]

    ax.plot(alphas, beta1, color=c1, lw=2.4, zorder=2)
    ax.plot(alphas, beta2, color=c2, lw=2.4, zorder=2)

    a_5, b_5 = 0.05, norm.cdf(norm.ppf(0.95) - ncp1)
    a_1, b_1 = 0.01, norm.cdf(norm.ppf(0.99) - ncp1)
    ax.plot([a_5], [b_5], "o", color=c_pt, ms=7.5, zorder=4)
    ax.plot([a_1], [b_1], "o", color=PALETTE["matematicas"], ms=7.5, zorder=4)

    label(ax, a_5 + 0.03, b_5 + 0.06, r"$\alpha=0.05, \beta=" + f"{b_5:.2f}$", c_pt, theme, fontsize=9.5)
    label(ax, a_1 + 0.03, b_1 + 0.06, r"$\alpha=0.01, \beta=" + f"{b_1:.2f}$", PALETTE["matematicas"], theme, fontsize=9.5)

    # Etiquetas de curvas en zonas amplias sin cruces
    label(ax, 0.28, 0.28, "n = 20 (muestra pequeña)", c1, theme, ha="left", fontsize=10)
    label(ax, 0.31, 0.075, "n = 50 (mayor n)", c2, theme, ha="left", fontsize=10)

    # Flecha mostrando desplazamiento al aumentar n
    flow(ax, (0.075, 0.125), (0.145, 0.33), t["muted"], lw=1.6, dashed=True)
    label(ax, 0.15, 0.38, "Aumentar n\nreduce ambos", t["muted"], theme, ha="left", fontsize=9)

    ax.set_xlabel(r"Nivel de significancia ($\alpha$ = Error Tipo I)", fontsize=11, fontweight="bold")
    ax.set_ylabel(r"Error Tipo II ($\beta$)", fontsize=11, fontweight="bold")
    ax.set_xlim(0, 0.47)
    ax.set_ylim(0, 0.98)
    return fig


if __name__ == "__main__":
    arg = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if arg == "both" else [arg]):
        save(draw(th), "estadistica/error-tradeoff", theme=th, outdir=OUTDIR_MD)
