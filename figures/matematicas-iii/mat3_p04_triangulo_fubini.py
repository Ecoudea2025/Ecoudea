"""Práctica 04 Fig 2: Triángulo R (y=x, x=0, y=1) con barrido horizontal 0 <= x <= y."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label, shade, flow
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(0, 1, 150)
    shade(ax, x, x, 1.0, theme, "excl")

    ax.plot(x, x, color=ROLES["c1"], lw=2.6)
    ax.plot([0, 1], [1, 1], color=ROLES["c2"], lw=2.4)
    ax.plot([0, 0], [0, 1], color=THEMES[theme]["edge"], lw=1.6)

    flow(ax, (0.62, 0.65), (0.04, 0.65), ROLES["c2"], lw=2.2)
    label(ax, 0.34, 0.74, "0 ≤ x ≤ y", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, 0.25, 0.85, "R", ROLES["c1"], theme, ha="center", fontsize=13)
    end_label(ax, 1.04, 1.0, "y = 1", ROLES["c2"], ha="left", fontsize=11)
    end_label(ax, 1.04, 0.88, "y = x", ROLES["c1"], ha="left", fontsize=11)

    ax.set_xlim(-0.08, 1.35)
    ax.set_ylim(-0.08, 1.2)
    pure_axes(ax, [0, 1], ["0", "1"], [0, 1], ["0", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p04-triangulo-fubini", theme=th, outdir=OUTDIR_MD)
