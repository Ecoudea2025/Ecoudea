# -*- coding: utf-8 -*-
"""Solow ahorro poblacion inversion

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
    fig, (ax1, ax2) = setup_grid(theme, nrows=1, ncols=2, figsize=(9.6, 4.3))
    fig.subplots_adjust(top=0.84, wspace=0.28, bottom=0.18)
    t = THEMES[theme]
    years = np.linspace(1956, 2003, 96)
    tau = (years - 1956) / 47.0

    # Panel 1: Crecimiento poblacional (%)
    n_col = 3.25 - 1.65 * (tau ** 0.85) - 0.35 * np.exp(-((years - 1979) / 4.0) ** 2)
    n_bra = 3.05 - 1.88 * (tau ** 1.05)
    n_uru = 1.50 - 0.85 * (1 / (1 + np.exp(-(years - 1972) / 3.0)))

    ax1.plot(years, n_col, color=ROLES["c2"], lw=2.6)
    ax1.plot(years, n_bra, color=ROLES["c1"], lw=2.3)
    ax1.plot(years, n_uru, color=t["muted"], lw=2.1, linestyle="--")

    end_label(ax1, 2003.8, n_col[-1], "Colombia", ROLES["c2"], ha="left", fontsize=10.5)
    end_label(ax1, 2003.8, n_bra[-1], "Brasil", ROLES["c1"], ha="left", fontsize=10.5)
    end_label(ax1, 2003.8, n_uru[-1], "Uruguay", t["muted"], ha="left", fontsize=10.5)

    ax1.set_xlim(1955, 2016)
    ax1.set_ylim(0, 3.8)
    ax1.set_title("Crecimiento poblacional (n, %)", fontsize=11.5, fontweight="bold", pad=10)
    pure_axes(ax1, [1956, 1975, 1990, 2003], ["1956", "1975", "1990", "2003"],
              [0, 1, 2, 3], ["0%", "1%", "2%", "3%"], xlabel="Año")

    # Panel 2: Tasas de ahorro vs inversión en Colombia (% PIB)
    s_col = 21.5 - 2.5 * np.sin(3.5 * tau) - 3.5 * (tau ** 2.2)
    i_col = 8.2 + 6.5 * tau + 13.5 * (1 / (1 + np.exp(-(years - 1994) / 2.5)))
    s_bra = 18.0 + 11.5 * np.exp(-((years - 1980) / 12.0) ** 2)

    ax2.plot(years, s_bra, color=ROLES["c1"], lw=2.2, linestyle="--")
    ax2.plot(years, i_col, color=ROLES["budget"], lw=2.7)
    ax2.plot(years, s_col, color=ROLES["c2"], lw=2.6)

    end_label(ax2, 2003.8, i_col[-1], "Inversión (Col)", ROLES["budget"], ha="left", fontsize=10.5)
    end_label(ax2, 2003.8, s_col[-1] - 0.3, "Ahorro (Col)", ROLES["c2"], ha="left", fontsize=10.5)
    # Ahorro (Bra) acaba casi al mismo nivel que Ahorro (Col, ~18.9 vs ~18.3):
    # se ancla sobre el maximo de la curva (1980) para separar las etiquetas.
    label(ax2, 1980, 31.4, "Ahorro (Bra)", ROLES["c1"], theme,
          ha="center", fontsize=10.5)

    ax2.set_xlim(1955, 2019)
    ax2.set_ylim(5, 34)
    ax2.set_title("Ahorro e inversión (% del PIB)", fontsize=11.5, fontweight="bold", pad=10)
    pure_axes(ax2, [1956, 1975, 1990, 2003], ["1956", "1975", "1990", "2003"],
              [10, 20, 30], ["10%", "20%", "30%"], xlabel="Año")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-ahorro-poblacion-inversion", theme=th, outdir=OUTDIR)
