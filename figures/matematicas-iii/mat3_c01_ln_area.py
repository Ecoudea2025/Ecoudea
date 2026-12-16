"""Clase 01 Fig 1: Área bajo y = ln(x) en [1, e] mediante integración por partes."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, project, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    x = np.linspace(0.45, 3.2, 300)
    y = np.log(x)

    xs = np.linspace(1.0, np.e, 200)
    shade(ax, xs, 0.0, np.log(xs), theme, "debt")

    ax.axhline(0, color=t["edge"], lw=1.1)
    ax.axvline(0, color=t["muted"], lw=1.2, ls=":")
    ax.plot(x, y, color=ROLES["c1"], lw=2.6)
    ax.plot([1.0, np.e], [0.0, 1.0], "o", ms=7, color=accent(theme), zorder=5)

    project(ax, np.e, 1.0, theme)
    label(ax, 2.1, 0.36, "A = 1", ROLES["c2"], theme, ha="center")
    label(ax, 1.0, -0.26, "(1, 0)", t["fg"], theme, ha="center", fontsize=11)
    label(ax, np.e, 1.18, "(e, 1)", accent(theme), theme, ha="center", fontsize=11)
    end_label(ax, 3.26, np.log(3.2) + 0.04, "y = ln x", ROLES["c1"], ha="left")

    ax.set_xlim(-0.15, 3.95)
    ax.set_ylim(-0.95, 1.48)
    pure_axes(ax, [1.0, np.e], ["1", "e"], [0.0, 1.0], ["0", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c01-ln-area", theme=th, outdir=OUTDIR_MD)
