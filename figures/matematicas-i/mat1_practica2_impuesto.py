"""Impuesto por unidad y cuna fiscal en equilibrio parcial (Matematicas I, Practica 02)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, project, label, shade


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # Demanda: p = 100 - 2q; Oferta inicial: p = 10 + q; Con impuesto t=9: p = 19 + q
    # E0: 100 - 2q = 10 + q => q0 = 30, p0 = 40
    # E1: 100 - 2q = 19 + q => q1 = 27, p1 = 46 (vendedor recibe 46 - 9 = 37)
    q = np.linspace(0, 50, 200)
    pd = 100.0 - 2.0 * q
    ps0 = 10.0 + q
    ps1 = 19.0 + q

    q_wedge = np.linspace(0, 27, 100)
    shade(ax, q_wedge, 37.0 + 0 * q_wedge, 46.0 + 0 * q_wedge, theme, "excl")

    ax.plot(q, pd, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(q, ps0, color=ROLES["c2"], lw=2.4, zorder=3)
    ax.plot(q, ps1, color=ROLES["alt"], lw=2.4, ls="--", zorder=3)

    ax.plot(30.0, 40.0, "o", ms=9, color=ROLES["c2"], zorder=6)
    ax.plot(27.0, 46.0, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot([27.0, 27.0], [0.0, 46.0], color=accent(theme), lw=1.4, ls=":", zorder=2)

    label(ax, 12.0, 82.0, "Demanda: p = 100 - 2q", ROLES["c1"], theme, ha="left", fontsize=9.8)
    label(ax, 40.0, 44.0, "Oferta S0", ROLES["c2"], theme, ha="left", fontsize=9.8)
    label(ax, 44.0, 72.0, "Oferta S1 (+t)", ROLES["alt"], theme, ha="left", fontsize=9.8)
    label(ax, 40.0, 29.0, "E0 = (30, 40)", ROLES["c2"], theme, ha="left", fontsize=9.8)
    label(ax, 16.5, 51.0, "E1 = (27, 46)", accent(theme), theme, ha="center", fontsize=9.8)
    label(ax, 9.5, 41.5, "Recaudacion (t = 9)", ROLES["alt"], theme, ha="center", fontsize=9.5)

    ax.set_xlim(0.0, 52.0)
    ax.set_ylim(0.0, 105.0)
    pure_axes(
        ax,
        [27.0, 30.0, 50.0], ["27", "30", "50"],
        [10.0, 19.0, 37.0, 46.0, 100.0], ["10", "19", "37", "46", "100"],
        xlabel="Cantidad (q)",
        ylabel="Precio (p)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/practica2-impuesto", theme=th, outdir="public/assets/figures")
