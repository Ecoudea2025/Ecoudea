"""Clase 03 Fig 2: Fracción impropia (x^3 - 2x)/(x^2 + 3x + 2) y asíntota oblicua y = x - 3."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    f = lambda x: (x ** 3 - 2.0 * x) / (x ** 2 + 3.0 * x + 2.0)
    x1 = np.linspace(-6.0, -2.18, 220)
    x2 = np.linspace(-1.82, -1.18, 160)
    x3 = np.linspace(-0.82, 4.5, 240)
    xa = np.linspace(-6.0, 4.5, 200)

    ax.axhline(0, color=t["edge"], lw=1.0)
    ax.axvline(-2.0, color=t["muted"], lw=1.3, ls=":")
    ax.axvline(-1.0, color=t["muted"], lw=1.3, ls=":")
    ax.plot(xa, xa - 3.0, color=ROLES["c2"], lw=1.9, ls="--")
    ax.plot(x1, f(x1), color=ROLES["c1"], lw=2.5)
    ax.plot(x2, f(x2), color=ROLES["c1"], lw=2.5)
    ax.plot(x3, f(x3), color=ROLES["c1"], lw=2.5)

    label(ax, -2.45, 9.2, "x = −2", t["muted"], theme, ha="right", fontsize=10)
    label(ax, -0.55, 9.2, "x = −1", t["muted"], theme, ha="left", fontsize=10)
    end_label(ax, 4.62, f(4.5) + 0.85, "f(x)", ROLES["c1"], ha="left", fontsize=11)
    end_label(ax, 4.62, 4.5 - 3.0 - 0.55, "y = x − 3", ROLES["c2"], ha="left", fontsize=11)

    ax.set_xlim(-6.2, 6.2)
    ax.set_ylim(-11, 11)
    pure_axes(ax, [-4, -2, -1, 0, 2, 4], ["-4", "-2", "-1", "0", "2", "4"], [-5, 0, 5], ["-5", "0", "5"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c03-racional-impropia", theme=th, outdir=OUTDIR_MD)
