"""Dominancia estricta de una estrategia pura (C) por una estrategia mixta (Ejemplo 3, Tabla 7)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label, end_label, span


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))
    t = THEMES[theme]

    p = np.linspace(0, 1, 200)
    pay_DE = 1.0 + 4.0 * p
    pay_F = 8.0 - 6.0 * p

    span(ax, 0.25, 2.0 / 3.0, theme, "save")

    ax.plot(p, pay_DE, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(p, pay_F, color=ROLES["c2"], lw=2.6, zorder=3)

    ax.plot([0.0, 1.0], [2.0, 2.0], color=ROLES["c1"], lw=1.6, ls="--", zorder=2)
    ax.plot([0.0, 1.0], [4.0, 4.0], color=ROLES["c2"], lw=1.6, ls="--", zorder=2)

    ax.plot(0.25, 2.0, "o", ms=7, color=ROLES["c1"], zorder=5)
    ax.plot(2.0 / 3.0, 4.0, "o", ms=7, color=ROLES["c2"], zorder=5)
    ax.plot([0.5, 0.5], [0.5, 8.05], color=accent(theme), lw=1.5, ls=":", zorder=2)
    ax.plot(0.5, 3.0, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot(0.5, 5.0, "o", ms=9, color=accent(theme), zorder=6)

    end_label(ax, 1.02, 5.0, "Mezcla vs. D, E (1+4p)", ROLES["c1"], ha="left", fontsize=10.2)
    end_label(ax, 1.02, 2.0, "Pura C vs. D, E (= 2)", ROLES["c1"], ha="left", fontsize=10.0)
    end_label(ax, 1.02, 4.0, "Pura C vs. F (= 4)", ROLES["c2"], ha="left", fontsize=10.0)
    label(ax, 0.56, 6.45, "Mezcla vs. F (8-6p)", ROLES["c2"], theme, ha="left", fontsize=10.2)

    label(ax, 0.5, 8.45, "Dominancia: p in (1/4, 2/3)", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 0.54, 2.65, "3 > 2", accent(theme), theme, ha="left", fontsize=10.0)
    label(ax, 0.54, 5.45, "5 > 4", accent(theme), theme, ha="left", fontsize=10.0)

    ax.set_xlim(0.0, 1.48)
    ax.set_ylim(0.5, 9.1)
    pure_axes(
        ax,
        [0.0, 0.25, 0.5, 2.0 / 3.0, 1.0], ["0", "1/4", "1/2", "2/3", "1"],
        [2.0, 4.0, 8.0], ["2", "4", "8"],
        xlabel="Probabilidad asignada a A (sigma_1A)",
        ylabel="Pago esperado de 1"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/dominancia-mixta-ejemplo3", theme=th, outdir="public/assets/figures")
