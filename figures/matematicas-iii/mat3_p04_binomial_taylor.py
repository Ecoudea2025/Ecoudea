"""Práctica 04 Fig 1: Serie binomial (1+2x)^{-1/2} vs P1(x) y P3(x) en [-0.4, 0.5]."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(-0.4, 0.5, 240)
    f = (1.0 + 2.0 * x) ** (-0.5)
    p1 = 1.0 - x
    p3 = 1.0 - x + 1.5 * (x ** 2) - 2.5 * (x ** 3)

    ax.axvline(-0.5, color=THEMES[theme]["muted"], lw=1.2, ls=":")
    ax.plot(x, f, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot(x, p1, color=ROLES["c2"], lw=2.0, ls="--", zorder=3)
    ax.plot(x, p3, color=ROLES["budget"], lw=2.2, ls="-.", zorder=4)
    ax.plot(0, 1, "o", ms=7, color=accent(theme), zorder=5)

    end_label(ax, 0.53, f[-1] + 0.18, "(1+2x)^(−1/2)", ROLES["c1"], ha="left", fontsize=10.5)
    end_label(ax, 0.53, p3[-1] + 0.02, "P₃(x)", ROLES["budget"], ha="left", fontsize=10.5)
    end_label(ax, 0.53, p1[-1] - 0.16, "P₁(x)", ROLES["c2"], ha="left", fontsize=10.5)

    ax.set_xlim(-0.52, 0.85)
    ax.set_ylim(0.2, 2.45)
    pure_axes(ax, [-0.5, 0, 0.5], ["-0.5", "0", "0.5"], [0.5, 1.0, 2.0], ["0.5", "1", "2"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p04-binomial-taylor", theme=th, outdir=OUTDIR_MD)
