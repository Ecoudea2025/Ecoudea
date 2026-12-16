# -*- coding: utf-8 -*-
"""Solow tasa crecimiento k

Figura de macroeconomia (Solow-Swan). Genera light + dark.
"""
import sys

sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, setup_grid, save, ROLES, THEMES, accent,
    pure_axes, end_label, project, label, halo, gap_caps, shade, span, flow,
)

OUTDIR = "public/assets/figures"

def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.4))
    t = THEMES[theme]
    s, A, alpha, nd = 0.30, 2.2, 0.38, 0.18  # n + delta = 0.18
    k_star = (s * A / nd) ** (1.0 / (1.0 - alpha))  # ~ 8.13

    k = np.linspace(0.65, 11.5, 400)
    gamma_k = s * A * (k ** (alpha - 1.0)) - nd

    ax.axhline(0.0, color=t["edge"], lw=1.3, zorder=2)
    ax.axhline(-nd, color=t["muted"], lw=1.5, linestyle=(0, (5, 4)), zorder=2)

    ax.plot(k, gamma_k, color=ROLES["c1"], lw=2.8, zorder=4)
    end_label(ax, 11.6, gamma_k[-1], "γ_k", ROLES["c1"], ha="left", fontsize=11)
    # Fórmula completa en la zona libre superior derecha (la curva es
    # decreciente y a la derecha ya cae bajo 0), con halo y sobre la curva.
    ax.text(15.0, 0.47, "γ_k = sAk^(α−1) − (δ+n)", fontsize=11,
            fontweight="bold", color=ROLES["c1"], ha="right", va="center",
            bbox=halo(theme, pad=1.6), zorder=7)

    ax.plot(k_star, 0.0, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot([k_star, k_star], [-0.28, 0.0], linestyle=":", lw=1.3, color=t["muted"])

    label(ax, k_star, 0.035, "k* (γ_k = 0)", accent(theme), theme,
          ha="center", va="bottom", fontsize=11)
    label(ax, 1.3, -nd - 0.025, "Asíntota: −(δ + n)", t["muted"], theme,
          ha="left", va="top", fontsize=10.5)

    # Regiones
    label(ax, 3.0, 0.28, "k < k* ⇒ γ_k > 0", ROLES["budget"], theme,
          ha="left", va="center", fontsize=10.5)
    label(ax, 10.8, -0.10, "k > k* ⇒ γ_k < 0", ROLES["c2"], theme,
          ha="center", va="top", fontsize=10.5)

    ax.set_xlim(0, 15.2)
    ax.set_ylim(-0.28, 0.62)
    pure_axes(ax, [k_star], ["k*"], [-nd, 0.0], ["−(δ+n)", "0"],
              xlabel="k = K / L (capital por trabajador)", ylabel="")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-tasa-crecimiento-k", theme=th, outdir=OUTDIR)
