"""Comparacion visual entre Region Critica (alfa) y P-valor observado.

Genera: public/assets/figures/estadistica/pvalor-interpretacion-{light,dark}.svg
Uso: python figures/estadistica_pvalor_interpretacion.py [--theme light|dark|both]
"""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, PALETTE, OUTDIR_MD, label, shade, flow


def norm_pdf(x, mu=0.0, sigma=1.0):
    return (1.0 / (sigma * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.3))

    x = np.linspace(-3.6, 4.0, 400)
    y = norm_pdf(x, 0, 1)

    z_crit = 1.645   # alfa = 0.05
    z_obs = 2.15     # estadistico observado Z_c

    shade(ax, x, 0, y, theme, "debt", where=(x >= z_crit) & (x <= z_obs))
    shade(ax, x, 0, y, theme, "loss", where=(x >= z_obs))

    ax.plot(x, y, color=PALETTE["macro"], lw=2.4, zorder=4)

    ax.plot([z_crit, z_crit], [0, 0.30], color=PALETTE["micro"], ls="--", lw=1.8, zorder=3)
    ax.plot([z_obs, z_obs], [0, 0.21], color=PALETTE["matematicas"], ls="-", lw=2.0, zorder=3)

    label(ax, 0, 0.435, r"Distribución bajo $H_0 \sim N(0,1)$", PALETTE["macro"], theme, ha="center", fontsize=11)

    label(ax, 2.15, 0.34, r"$Z_{\alpha} = 1.645$ ($\alpha = 0.05$)", PALETTE["micro"], theme, ha="left", fontsize=9.5)
    flow(ax, (1.66, 0.27), (2.10, 0.33), PALETTE["micro"], lw=1.3)

    label(ax, 2.45, 0.23, r"$Z_c = 2.15$ (P-valor = 0.0158)", PALETTE["matematicas"], theme, ha="left", fontsize=9.5)
    flow(ax, (2.17, 0.18), (2.42, 0.22), PALETTE["matematicas"], lw=1.3)

    label(ax, 3.05, 0.11, r"P-valor < $\alpha$" + "\n" + r"(Rechazar $H_0$)", PALETTE["matematicas"], theme, ha="center", fontsize=9)
    flow(ax, (2.45, 0.012), (2.95, 0.07), PALETTE["matematicas"], lw=1.3)

    ax.set_xticks([0, z_crit, z_obs])
    ax.set_xticklabels(["0", r"$Z_{\alpha}$", r"$Z_c$"], fontsize=11, fontweight="bold")
    ax.set_yticks([])
    ax.set_xlim(-3.6, 4.1)
    ax.set_ylim(0, 0.49)
    ax.grid(False)
    return fig


if __name__ == "__main__":
    arg = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if arg == "both" else [arg]):
        save(draw(th), "estadistica/pvalor-interpretacion", theme=th, outdir=OUTDIR_MD)
