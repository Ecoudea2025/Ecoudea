"""Clase 04 Fig 2: Integral impropia de y = ln(x) en (0, e] con área neta cero."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    x = np.linspace(0.02, np.e, 350)
    y = np.log(x)

    x_neg = np.linspace(0.02, 1.0, 180)
    x_pos = np.linspace(1.0, np.e, 180)
    shade(ax, x_neg, 0.0, np.log(x_neg), theme, "loss")
    shade(ax, x_pos, 0.0, np.log(x_pos), theme, "save")

    ax.axhline(0, color=t["edge"], lw=1.0)
    ax.axvline(0, color=t["muted"], lw=1.3, ls="--")
    ax.plot(x, y, color=ROLES["c1"], lw=2.6)
    ax.plot([1.0, np.e], [0.0, 1.0], "o", ms=7, color=accent(theme), zorder=5)

    label(ax, 1.15, -1.35, "−A₁ = −1", "#e11d48", theme, ha="left", fontsize=11)
    label(ax, 2.05, 0.35, "+A₂ = +1", ROLES["budget"], theme, ha="center", fontsize=11)
    label(ax, 1.65, -2.5, "Área neta = 0", t["fg"], theme, ha="center", fontsize=11)
    end_label(ax, np.e + 0.06, 1.0, "y = ln x", ROLES["c1"], ha="left", fontsize=11)

    ax.set_xlim(-0.15, 3.55)
    ax.set_ylim(-3.9, 1.45)
    pure_axes(ax, [0, 1, np.e], ["0", "1", "e"], [-2, 0, 1], ["-2", "0", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c04-ln-impropia-cero", theme=th, outdir=OUTDIR_MD)
