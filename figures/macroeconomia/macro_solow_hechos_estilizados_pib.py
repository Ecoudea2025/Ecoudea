# -*- coding: utf-8 -*-
"""Solow hechos estilizados pib

Figura de macroeconomia (Solow-Swan). Genera light + dark.
"""
import sys

sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, setup_grid, save, ROLES, THEMES, accent,
    pure_axes, end_label, project, label, gap_caps, shade, span, flow,
)

OUTDIR = "public/assets/figures"

def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.5))
    t = THEMES[theme]
    years = np.linspace(1955, 2014, 120)
    tau = (years - 1955) / 59.0

    # Trayectorias estilizadas basadas en PWT (miles de USD PPP constantes)
    usa = 15.0 + 37.0 * (tau ** 1.05) + 0.8 * np.sin(9 * tau)
    corea = 1.1 + 34.0 * (np.maximum(0, tau - 0.08) / 0.92) ** 1.65
    chile = 2.6 + 18.5 * (np.maximum(0, tau - 0.25) / 0.75) ** 1.45
    colombia = 2.2 + 10.3 * (tau ** 1.25) + 0.35 * np.sin(7 * tau)
    bolivia = 1.6 + 4.3 * (tau ** 1.15)

    ax.plot(years, usa, color=t["muted"], lw=2.2, linestyle="--")
    ax.plot(years, corea, color=ROLES["c1"], lw=2.8)
    ax.plot(years, chile, color=ROLES["budget"], lw=2.3)
    ax.plot(years, colombia, color=ROLES["c2"], lw=2.8)
    ax.plot(years, bolivia, color=ROLES["alt"], lw=2.0, alpha=0.85)

    # Cruce Corea vs Colombia (~1983)
    idx_cruce = np.argmin(np.abs(corea - colombia))
    ax.plot(years[idx_cruce], corea[idx_cruce], "o", ms=7, color=accent(theme), zorder=6)
    label(ax, years[idx_cruce] - 1.5, corea[idx_cruce] + 3.0,
          "Corea supera\na Colombia", accent(theme), theme,
          ha="right", va="bottom", fontsize=10)

    end_label(ax, 2014.8, usa[-1], "EE.UU.", t["muted"], ha="left", fontsize=11)
    end_label(ax, 2014.8, corea[-1], "Corea del Sur", ROLES["c1"], ha="left", fontsize=11)
    end_label(ax, 2014.8, chile[-1], "Chile", ROLES["budget"], ha="left", fontsize=11)
    end_label(ax, 2014.8, colombia[-1], "Colombia", ROLES["c2"], ha="left", fontsize=11)
    end_label(ax, 2014.8, bolivia[-1], "Bolivia", ROLES["alt"], ha="left", fontsize=11)

    ax.set_xlim(1954, 2027)
    ax.set_ylim(0, 58)
    pure_axes(
        ax,
        [1955, 1970, 1985, 2000, 2014],
        ["1955", "1970", "1985", "2000", "2014"],
        [0, 15, 30, 45],
        ["0", "15k", "30k", "45k"],
        xlabel="Año",
        ylabel="PIB per cápita (USD PPP)",
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-hechos-estilizados-pib", theme=th, outdir=OUTDIR)
