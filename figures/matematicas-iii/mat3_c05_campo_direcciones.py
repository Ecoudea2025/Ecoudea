"""Clase 05 Fig 1: Campo de direcciones de dy/dx = x - y y curvas solución."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, label, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    # Campo de direcciones dy/dx = x - y
    xs = np.linspace(-0.5, 4.5, 16)
    ys = np.linspace(-2.0, 5.0, 14)
    X, Y = np.meshgrid(xs, ys)
    S = X - Y
    L = np.sqrt(1.0 + S ** 2)
    dx = 0.22 / L
    dy = 0.22 * S / L
    ax.quiver(X, Y, dx, dy, color=t["muted"], alpha=0.45, angles="xy", scale_units="xy", scale=1, headwidth=0, headlength=0, pivot="mid", zorder=1)

    x = np.linspace(-0.5, 4.5, 250)
    # Solución general: y(x) = x - 1 + C e^{-x}
    ax.plot(x, x - 1.0, color=ROLES["c2"], lw=2.0, ls="--", zorder=3)
    ax.plot(x, x - 1.0 + 5.0 * np.exp(-x), color=ROLES["c1"], lw=2.6, zorder=4)
    ax.plot(x, x - 1.0 + 2.0 * np.exp(-x), color=ROLES["budget"], lw=2.3, zorder=4)
    ax.plot(x, x - 1.0 - 2.5 * np.exp(-x), color=ROLES["alt"], lw=2.3, zorder=4)

    ax.plot(0.0, 4.0, "o", ms=7.5, color=accent(theme), zorder=5)
    label(ax, 0.18, 4.25, "(0, 4), C=5", accent(theme), theme, ha="left", fontsize=10.5)

    end_label(ax, 4.56, 4.5 - 1.0 + 5.0 * np.exp(-4.5) + 0.35, "C = 5", ROLES["c1"], ha="left", fontsize=10.5)
    end_label(ax, 4.56, 4.5 - 1.0 - 0.15, "y = x − 1", ROLES["c2"], ha="left", fontsize=10.5)
    end_label(ax, 4.56, 4.5 - 1.0 - 2.5 * np.exp(-4.5) - 0.65, "C < 0", ROLES["alt"], ha="left", fontsize=10.5)

    ax.set_xlim(-0.6, 5.65)
    ax.set_ylim(-2.2, 5.2)
    pure_axes(ax, [0, 1, 2, 3, 4], ["0", "1", "2", "3", "4"], [-2, 0, 2, 4], ["-2", "0", "2", "4"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c05-campo-direcciones", theme=th, outdir=OUTDIR_MD)
