"""Clase 04B Fig 2: Trompeta de Gabriel y = ±1/x en [1, 8] (volumen finito pi, área infinita)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(1.0, 8.0, 300)
    y = 1.0 / x

    shade(ax, x, -y, y, theme, "excl")
    ax.axhline(0, color=THEMES[theme]["edge"], lw=1.0, ls=":")
    ax.plot([1.0, 1.0], [-1.0, 1.0], color=ROLES["c2"], lw=2.2)
    ax.plot(x, y, color=ROLES["c1"], lw=2.6)
    ax.plot(x, -y, color=ROLES["c1"], lw=2.6)

    label(ax, 3.8, 0.62, "Volumen V = π ∫₁^∞ x⁻² dx = π", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, 3.8, -0.62, "Área S = 2π ∫₁^∞ x⁻¹ dx = ∞", ROLES["c2"], theme, ha="center", fontsize=10.5)
    end_label(ax, 8.08, y[-1] + 0.08, "y = 1/x", ROLES["c1"], ha="left", fontsize=10.5)

    ax.set_xlim(0.7, 9.2)
    ax.set_ylim(-1.15, 1.15)
    pure_axes(ax, [1, 2, 4, 6, 8], ["1", "2", "4", "6", "8"], [-1, 0, 1], ["-1", "0", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c04b-trompeta-gabriel", theme=th, outdir=OUTDIR_MD)
