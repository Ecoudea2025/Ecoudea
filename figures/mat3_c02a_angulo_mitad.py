"""Clase 02A Fig 2: Identidad ángulo mitad sin^2(x) = (1 - cos 2x)/2 en [0, pi]."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(0, np.pi, 260)
    y_sin2 = np.sin(x) ** 2
    y_cos2 = np.cos(x) ** 2

    shade(ax, x, 0.0, y_sin2, theme, "excl")
    ax.axhline(0.5, color=THEMES[theme]["muted"], lw=1.6, ls="--", zorder=2)
    ax.plot(x, y_sin2, color=ROLES["c1"], lw=2.6, zorder=4)
    ax.plot(x, y_cos2, color=ROLES["c2"], lw=2.2, ls="-.", zorder=3)

    label(ax, np.pi / 2.0, 0.25, "Área = π/2", ROLES["c1"], theme, ha="center", fontsize=11)
    label(ax, np.pi / 2.0, 0.58, "y = 1/2", THEMES[theme]["muted"], theme, ha="center", fontsize=10.5)
    end_label(ax, np.pi + 0.05, 0.05, "sin² x", ROLES["c1"], ha="left", fontsize=11)
    end_label(ax, np.pi + 0.05, 0.96, "cos² x", ROLES["c2"], ha="left", fontsize=11)

    ax.set_xlim(-0.08, np.pi + 0.72)
    ax.set_ylim(-0.08, 1.15)
    pure_axes(ax, [0, np.pi / 2, np.pi], ["0", "π/2", "π"], [0, 0.5, 1.0], ["0", "0.5", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c02a-angulo-mitad", theme=th, outdir=OUTDIR_MD)
