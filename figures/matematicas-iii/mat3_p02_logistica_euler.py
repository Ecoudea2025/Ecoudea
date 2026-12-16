"""Práctica 02 Fig 2: Logística dy/dx = y(4-y), exacta vs Euler (0,1)->(0.2,1.6)->(0.4,2.368)."""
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

    xs = np.linspace(0.0, 1.4, 13)
    ys = np.linspace(0.2, 4.4, 11)
    X, Y = np.meshgrid(xs, ys)
    S = Y * (4.0 - Y)
    L = np.sqrt(1.0 + S ** 2)
    ax.quiver(X, Y, 0.08 / L, 0.08 * S / L, color=t["muted"], alpha=0.45, angles="xy", scale_units="xy", scale=1, headwidth=0, headlength=0, pivot="mid", zorder=1)

    x = np.linspace(0.0, 1.4, 200)
    y_ex = 4.0 / (1.0 + 3.0 * np.exp(-4.0 * x))

    ax.axhline(4.0, color="#e11d48", lw=1.8, ls="--", zorder=2)
    ax.axhline(0.0, color="#e11d48", lw=1.6, ls="--", zorder=2)
    ax.plot(x, y_ex, color=ROLES["c1"], lw=2.6, zorder=4)

    xe = [0.0, 0.2, 0.4]
    ye = [1.0, 1.6, 2.368]
    ax.plot(xe, ye, "o-", color=ROLES["c2"], lw=2.2, ms=7.0, zorder=5)

    label(ax, 0.48, 2.05, "Euler h=0.2", ROLES["c2"], theme, ha="left", fontsize=10.5)
    end_label(ax, 1.44, 4.22, "y = 4 (atractor)", "#e11d48", ha="left", fontsize=10)
    end_label(ax, 1.44, y_ex[-1] - 0.25, "Exacta", ROLES["c1"], ha="left", fontsize=10.5)
    label(ax, 1.35, 0.28, "y = 0 (repelente)", "#e11d48", theme, ha="right", fontsize=10)

    ax.set_xlim(-0.08, 1.92)
    ax.set_ylim(-0.25, 4.7)
    pure_axes(ax, [0, 0.4, 0.8, 1.2], ["0", "0.4", "0.8", "1.2"], [0, 1, 2, 4], ["0", "1", "2", "4"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p02-logistica-euler", theme=th, outdir=OUTDIR_MD)
