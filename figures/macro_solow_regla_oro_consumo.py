# -*- coding: utf-8 -*-
"""Solow regla oro consumo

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

def _lab(ax, *args, **kw):
    """label() con el texto POR ENCIMA de las curvas (z=6): el halo nunca
    queda debajo del trazo."""
    label(ax, *args, **kw)
    ax.texts[-1].set_zorder(6)


def draw(theme):
    fig, (ax1, ax2) = setup_grid(theme, nrows=1, ncols=2, figsize=(9.6, 4.4))
    fig.subplots_adjust(top=0.84, wspace=0.28, bottom=0.18)
    t = THEMES[theme]
    A, alpha, nd = 2.4, 0.42, 0.22
    k_or = (alpha * A / nd) ** (1.0 / (1.0 - alpha))  # ~ 9.25 -> escalar para buena vista
    # Ajustamos nd para que k_or quede centrado en [0, 12]:
    nd = 0.28
    k_or = (alpha * A / nd) ** (1.0 / (1.0 - alpha))  # ~ 6.17
    y_or = A * (k_or ** alpha)
    dep_or = nd * k_or
    c_or = y_or - dep_or

    k = np.linspace(0.0, 12.0, 400)
    y = A * (k ** alpha)
    dep = nd * k
    c_ss = y - dep

    # Panel 1: y(k) y (n+delta)k + tangente paralela en k_OR
    ax1.plot(k, y, color=ROLES["c1"], lw=2.8, zorder=4)
    ax1.plot(k, dep, color=t["muted"], lw=2.3, zorder=3)
    tang = y_or + nd * (k - k_or)
    mask_t = (k >= 2.2) & (k <= 10.2)
    ax1.plot(k[mask_t], tang[mask_t], color=ROLES["c2"], lw=1.9, linestyle="--", zorder=4)

    gap_caps(ax1, k_or, dep_or, y_or, accent(theme), theme, cap=0.30, lw=2.4)
    ax1.plot([k_or, k_or], [0, dep_or], linestyle=":", lw=1.2, color=t["muted"])
    ax1.plot(k_or, y_or, "o", ms=8, color=accent(theme), zorder=6)

    _lab(ax1, k_or - 0.9, 3.5, "c_OR*\nmáximo",
         accent(theme), theme, ha="right", va="center", fontsize=10.5)
    _lab(ax1, 8.2, 6.75, "f'(k_OR) = n+δ", ROLES["c2"], theme,
         ha="center", va="bottom", fontsize=10)

    tx = end_label(ax1, 12.15, y[-1], "Ak^α", ROLES["c1"], ha="left", fontsize=10.5)
    tx.set_zorder(6)
    tx = end_label(ax1, 12.15, dep[-1], "(n+δ)k", t["muted"], ha="left", fontsize=10.5)
    tx.set_zorder(6)

    ax1.set_xlim(0, 14.8)
    ax1.set_ylim(0, 7.6)
    ax1.set_title("Pendiente igual a (n + δ)", fontsize=11.5, fontweight="bold", pad=10)
    pure_axes(ax1, [k_or], ["k_OR"], [], [], xlabel="k*")

    # Panel 2: Consumo de estado estacionario c*(k*)
    span(ax2, k_or, 12.0, theme, "loss")
    ax2.plot(k, c_ss, color=ROLES["c1"], lw=2.9, zorder=4)
    project(ax2, k_or, c_or, theme)
    ax2.plot(k_or, c_or, "o", ms=9, color=accent(theme), zorder=6)

    _lab(ax2, k_or, c_or + 0.18, "Máximo c_OR*", accent(theme), theme,
         ha="center", va="bottom", fontsize=10.5)
    _lab(ax2, 10.9, 1.45, "Ineficiencia\ndinámica\n(s > α)", ROLES["c2"], theme,
         ha="center", va="center", fontsize=9.5)
    _lab(ax2, 4.6, 2.0, "Subacumulación\n(s < α)", ROLES["budget"], theme,
         ha="center", va="center", fontsize=10)

    ax2.set_xlim(0, 12.5)
    ax2.set_ylim(0, 4.2)
    ax2.set_title("Consumo en estado estacionario c*(k*)", fontsize=11.5, fontweight="bold", pad=10)
    pure_axes(ax2, [k_or], ["k_OR"], [c_or], ["c_OR*"], xlabel="k*")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-regla-oro-consumo", theme=th, outdir=OUTDIR)
