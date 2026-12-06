"""Equilibrio de mercado oferta y demanda lineales (Matematicas I, Clase 03)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.8))

    # Demanda: p = 40 - q/3; Oferta: p = 5 + q/4
    # Equilibrio: 40 - q/3 = 5 + q/4 => 35 = (7/12)q => q* = 60, p* = 20.
    q = np.linspace(0, 120, 200)
    pd = 40.0 - q / 3.0
    ps = 5.0 + q / 4.0

    ax.plot(q, pd, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(q, ps, color=ROLES["c2"], lw=2.6, zorder=3)

    ax.plot(60.0, 20.0, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, 60.0, 20.0, theme)

    label(ax, 22.0, 35.5, "Demanda: p = 40 - q/3", ROLES["c1"], theme, ha="left", fontsize=10.2)
    label(ax, 102.0, 36.5, "Oferta: p = 5 + q/4", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, 58.0, 29.5, "Equilibrio E* = (60, 20)", accent(theme), theme, ha="center", fontsize=10.5)

    ax.set_xlim(0.0, 125.0)
    ax.set_ylim(0.0, 44.0)
    pure_axes(
        ax,
        [0, 60, 120], ["0", "60", "120"],
        [0, 5, 20, 40], ["0", "5", "20", "40"],
        xlabel="Cantidad (q)",
        ylabel="Precio (p)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/oferta-demanda-lineal", theme=th, outdir="public/assets/figures")
