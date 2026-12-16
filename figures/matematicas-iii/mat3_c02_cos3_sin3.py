"""Clase 02 Fig 1: Área encerrada entre y = cos^3(x) y y = sin^3(x) en [-3pi/4, pi/4]."""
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

    x1, x2 = -0.75 * np.pi, 0.25 * np.pi
    x = np.linspace(x1 - 0.35, x2 + 0.35, 350)
    y_cos = np.cos(x) ** 3
    y_sin = np.sin(x) ** 3

    xs = np.linspace(x1, x2, 250)
    shade(ax, xs, np.sin(xs) ** 3, np.cos(xs) ** 3, theme, "debt")

    ax.axhline(0, color=t["edge"], lw=1.0)
    ax.axvline(0, color=t["edge"], lw=1.0)
    ax.plot(x, y_cos, color=ROLES["c1"], lw=2.6)
    ax.plot(x, y_sin, color=ROLES["c2"], lw=2.4)

    pts_x = [x1, x2]
    pts_y = [np.cos(x1) ** 3, np.cos(x2) ** 3]
    ax.plot(pts_x, pts_y, "o", ms=7.5, color=accent(theme), zorder=5)

    label(ax, -0.38, 0.32, "R", ROLES["c2"], theme, ha="center", fontsize=14)
    label(ax, x1 - 0.08, pts_y[0] - 0.32, "(−3π/4, −√2/4)", accent(theme), theme, ha="left", fontsize=10)
    label(ax, x2 - 0.15, pts_y[1] + 0.35, "(π/4, √2/4)", accent(theme), theme, ha="center", fontsize=10)
    end_label(ax, x[-1] + 0.06, y_cos[-1], "cos³ x", ROLES["c1"], ha="left", fontsize=11)
    end_label(ax, x[-1] + 0.06, y_sin[-1], "sin³ x", ROLES["c2"], ha="left", fontsize=11)

    ax.set_xlim(x1 - 0.45, x2 + 1.15)
    ax.set_ylim(-1.18, 1.18)
    pure_axes(
        ax,
        [x1, 0.0, x2],
        ["−3π/4", "0", "π/4"],
        [-1.0, 0.0, 1.0],
        ["−1", "0", "1"],
        xlabel="x",
        ylabel="y",
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c02-cos3-sin3", theme=th, outdir=OUTDIR_MD)
