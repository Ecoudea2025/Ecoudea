"""Clase 10B Fig 2: Región triangular de probabilidad conjunta 0 <= x+y <= 1 y evento Y <= 0.5."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(0, 1, 200)
    y_top = 1.0 - x

    # Sombrear evento Y <= 0.5 dentro del triángulo 0 <= x+y <= 1
    y_ev = np.minimum(0.5, y_top)
    shade(ax, x, 0.0, y_ev, theme, "save")
    # Sombrear el complemento Y > 0.5 en tono neutro/deuda
    x_rem = np.linspace(0, 0.5, 120)
    shade(ax, x_rem, 0.5, 1.0 - x_rem, theme, "excl")

    ax.plot(x, y_top, color=ROLES["c1"], lw=2.6, zorder=4)
    ax.plot([0, 0.5], [0.5, 0.5], color=ROLES["c2"], lw=2.2, ls="--", zorder=4)
    ax.plot([0, 0], [0, 1], color=THEMES[theme]["edge"], lw=1.4)
    ax.plot([0, 1], [0, 0], color=THEMES[theme]["edge"], lw=1.4)

    label(ax, 0.42, 0.22, "Evento Y ≤ 0.5", ROLES["budget"], theme, ha="center", fontsize=11)
    label(ax, 0.16, 0.65, "Y > 0.5", ROLES["c1"], theme, ha="center", fontsize=10)
    end_label(ax, 1.03, 0.05, "x + y = 1", ROLES["c1"], ha="left", fontsize=10.5)

    ax.set_xlim(-0.08, 1.32)
    ax.set_ylim(-0.08, 1.15)
    pure_axes(ax, [0, 0.5, 1], ["0", "0.5", "1"], [0, 0.5, 1], ["0", "0.5", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c10b-probabilidad-conjunta", theme=th, outdir=OUTDIR_MD)
