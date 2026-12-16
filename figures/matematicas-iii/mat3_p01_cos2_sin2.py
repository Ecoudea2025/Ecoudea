"""Práctica 01 Fig 2: Área simétrica entre cos^2(x) y sin^2(x) en [0, pi/2]."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, OUTDIR_MD,
    accent, pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(0, np.pi / 2.0, 240)
    yc = np.cos(x) ** 2
    ys = np.sin(x) ** 2

    x1 = np.linspace(0, np.pi / 4.0, 120)
    x2 = np.linspace(np.pi / 4.0, np.pi / 2.0, 120)
    shade(ax, x1, np.sin(x1) ** 2, np.cos(x1) ** 2, theme, "debt")
    shade(ax, x2, np.cos(x2) ** 2, np.sin(x2) ** 2, theme, "debt")

    ax.plot(x, yc, color=ROLES["c1"], lw=2.6)
    ax.plot(x, ys, color=ROLES["c2"], lw=2.6)
    ax.plot(np.pi / 4.0, 0.5, "o", ms=8, color=accent(theme), zorder=5)

    label(ax, np.pi / 4.0, 0.78, "(π/4, 0.5)", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 0.32, 0.45, "A₁", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, 1.25, 0.45, "A₂", ROLES["c2"], theme, ha="center", fontsize=11)
    end_label(ax, np.pi / 2.0 + 0.05, 1.0, "sin² x", ROLES["c2"], ha="left", fontsize=11)
    end_label(ax, np.pi / 2.0 + 0.05, 0.05, "cos² x", ROLES["c1"], ha="left", fontsize=11)

    ax.set_xlim(-0.08, np.pi / 2.0 + 0.45)
    ax.set_ylim(-0.08, 1.15)
    pure_axes(ax, [0, np.pi / 4, np.pi / 2], ["0", "π/4", "π/2"], [0, 0.5, 1.0], ["0", "0.5", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p01-cos2-sin2", theme=th, outdir=OUTDIR_MD)
