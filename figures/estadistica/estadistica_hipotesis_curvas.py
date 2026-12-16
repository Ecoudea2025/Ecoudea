"""Distribuciones H0 y H1 con regiones alfa, beta y potencia (1 - beta).

Genera: public/assets/figures/estadistica/hipotesis-curvas-{light,dark}.svg
Uso: python figures/estadistica_hipotesis_curvas.py [--theme light|dark|both]
"""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, PALETTE, OUTDIR_MD, label, shade, flow


def norm_pdf(x, mu=0.0, sigma=1.0):
    return (1.0 / (sigma * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.8, 4.6))

    mu0 = 0.0
    mu1 = 3.2
    sigma = 1.0
    kc = 1.645  # z_0.05 unilateral derecho

    x = np.linspace(-3.8, 7.0, 500)
    y0 = norm_pdf(x, mu0, sigma)
    y1 = norm_pdf(x, mu1, sigma)

    c_h0 = PALETTE["macro"]
    c_h1 = PALETTE["estadistica"]
    c_kc = PALETTE["matematicas"]

    # Rellenos solidos premezclados (sin alpha)
    shade(ax, x, 0, y1, theme, "debt", where=(x <= kc))
    shade(ax, x, 0, y0, theme, "loss", where=(x >= kc))
    shade(ax, x, 0, y1, theme, "save", where=(x >= kc))

    # Curvas principales
    ax.plot(x, y0, color=c_h0, lw=2.3, zorder=2)
    ax.plot(x, y1, color=c_h1, lw=2.3, zorder=2)

    # Linea del valor critico kc
    ax.plot([kc, kc], [0, 0.33], color=c_kc, ls="--", lw=1.8, zorder=2)

    # Etiquetas de curvas por encima de los picos
    label(ax, mu0, 0.435, r"$H_0: \theta = \theta_0$", c_h0, theme, ha="center", fontsize=11.5)
    label(ax, mu1, 0.435, r"$H_1: \theta = \theta_1$", c_h1, theme, ha="center", fontsize=11.5)

    # Etiqueta valor critico encima de su linea (corta para no tocar H0/H1)
    label(ax, kc, 0.37, r"$k_c$", c_kc, theme, ha="center", fontsize=11)

    # Etiquetas en zonas limpias con flechas apuntando a las regiones
    label(ax, -2.5, 0.28, r"$\beta$ (Error Tipo II)", PALETTE["micro"], theme, ha="center", fontsize=10)
    flow(ax, (1.20, 0.03), (-2.3, 0.24), PALETTE["micro"], lw=1.4)

    label(ax, 5.7, 0.28, r"$\alpha$ (Error Tipo I)", c_kc, theme, ha="center", fontsize=10)
    flow(ax, (2.05, 0.03), (5.5, 0.24), c_kc, lw=1.4)

    # Potencia en el centro amplio de H1
    label(ax, 3.2, 0.18, r"Potencia" + "\n" + r"($1 - \beta$)", c_h1, theme, ha="center", fontsize=10.5)

    # Ejes limpios
    ax.set_xticks([mu0, kc, mu1])
    ax.set_xticklabels([r"$\theta_0$", r"$k_c$", r"$\theta_1$"], fontsize=11.5, fontweight="bold")
    ax.set_yticks([])
    ax.set_xlabel("Estadístico de prueba / Estimador", fontsize=11, fontweight="bold", labelpad=8)
    ax.set_xlim(-3.8, 7.0)
    ax.set_ylim(0, 0.49)
    ax.grid(False)
    return fig


if __name__ == "__main__":
    arg = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if arg == "both" else [arg]):
        save(draw(th), "estadistica/hipotesis-curvas", theme=th, outdir=OUTDIR_MD)
