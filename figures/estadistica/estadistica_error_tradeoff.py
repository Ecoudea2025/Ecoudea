"""Frontera de compensacion (trade-off) entre Error Tipo I (alfa) y Error Tipo II (beta).

Genera: public/assets/figures/estadistica/error-tradeoff-{light,dark}.svg
Uso: python figures/estadistica_error_tradeoff.py [--theme light|dark|both]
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


def norm_ppf_scalar(p):
    """Aproximacion racional de Peter John Acklam (error < 1.15e-9)."""
    a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02,
         1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02,
         6.680131188771972e+01, -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00,
         -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00,
         3.754408661907416e+00]
    plow, phigh = 0.02425, 1.0 - 0.02425
    if p < plow:
        q = math.sqrt(-2.0 * math.log(p))
        return (((((c[0]*q + c[1])*q + c[2])*q + c[3])*q + c[4])*q + c[5]) / \
               ((((d[0]*q + d[1])*q + d[2])*q + d[3])*q + 1.0)
    if p > phigh:
        q = math.sqrt(-2.0 * math.log(1.0 - p))
        return -(((((c[0]*q + c[1])*q + c[2])*q + c[3])*q + c[4])*q + c[5]) / \
                ((((d[0]*q + d[1])*q + d[2])*q + d[3])*q + 1.0)
    q = p - 0.5
    r = q * q
    return (((((a[0]*r + a[1])*r + a[2])*r + a[3])*r + a[4])*r + a[5]) * q / \
           (((((b[0]*r + b[1])*r + b[2])*r + b[3])*r + b[4])*r + 1.0)


def norm_ppf(p):
    if np.isscalar(p):
        return norm_ppf_scalar(float(p))
    return np.vectorize(norm_ppf_scalar)(np.asarray(p, dtype=float))


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.4))
    t = THEMES[theme]

    alphas = np.linspace(0.002, 0.45, 300)
    z_a = norm_ppf(1.0 - alphas)

    ncp1 = 0.35 * np.sqrt(20)
    ncp2 = 0.35 * np.sqrt(50)

    beta1 = norm_cdf(z_a - ncp1)
    beta2 = norm_cdf(z_a - ncp2)

    c1 = PALETTE["micro"]
    c2 = PALETTE["estadistica"]
    c_pt = PALETTE["macro"]

    ax.plot(alphas, beta1, color=c1, lw=2.4, zorder=2)
    ax.plot(alphas, beta2, color=c2, lw=2.4, zorder=2)

    a_5, b_5 = 0.05, norm_cdf(norm_ppf(0.95) - ncp1)
    a_1, b_1 = 0.01, norm_cdf(norm_ppf(0.99) - ncp1)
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
