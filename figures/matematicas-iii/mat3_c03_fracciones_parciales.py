"""Clase 03 Fig 1: Fracciones parciales y = 1/(x(x+1)) con área ln(2) en [0.5, 2]."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    x_l = np.linspace(-2.5, -1.16, 200)
    x_m = np.linspace(-0.84, -0.16, 200)
    x_r = np.linspace(0.18, 2.5, 240)
    f = lambda z: 1.0 / (z * (z + 1.0))

    xs = np.linspace(0.5, 2.0, 200)
    shade(ax, xs, 0.0, f(xs), theme, "debt")

    ax.axhline(0, color=t["edge"], lw=1.0)
    ax.axvline(-1.0, color=t["muted"], lw=1.3, ls="--")
    ax.axvline(0.0, color=t["muted"], lw=1.3, ls="--")
    ax.plot(x_l, f(x_l), color=ROLES["c1"], lw=2.5)
    ax.plot(x_m, f(x_m), color=ROLES["c1"], lw=2.5)
    ax.plot(x_r, f(x_r), color=ROLES["c1"], lw=2.5)

    label(ax, 1.35, 1.55, "A = ln 2 ≈ 0.693", ROLES["c2"], theme, ha="left", fontsize=11)
    label(ax, -1.45, 3.25, "x = −1", t["muted"], theme, ha="center", fontsize=10)
    label(ax, 0.48, 3.25, "x = 0", t["muted"], theme, ha="center", fontsize=10)
    end_label(ax, 2.56, f(2.5) + 0.12, "y = 1/[x(x+1)]", ROLES["c1"], ha="left", fontsize=11)

    ax.set_xlim(-2.5, 3.85)
    ax.set_ylim(-5.5, 3.8)
    pure_axes(ax, [-1, 0, 0.5, 2], ["-1", "0", "0.5", "2"], [0], ["0"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c03-fracciones-parciales", theme=th, outdir=OUTDIR_MD)
