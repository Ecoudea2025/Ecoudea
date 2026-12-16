"""Economía Clásica M2 Práctica 2 Fig 2: Hipérbola y*p = 50 y convergencia desde (20, 2.50)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, OUTDIR_MD, accent, pure_axes, label, flow
)


def draw(theme):
    fig, ax = setup_eco(theme)
    y = np.linspace(4.0, 22.0, 200)
    ax.plot(y, 50.0 / y, color=ROLES["c1"], lw=2.6)
    ax.plot(10.0, 5.0, "o", ms=8.5, color=accent(theme), zorder=5)
    ax.plot(20.0, 2.5, "o", ms=7.5, color=ROLES["c2"], zorder=5)

    flow(ax, (11.5, 4.45), (18.5, 2.75), ROLES["c2"], lw=2.0)
    label(ax, 10.3, 6.2, "Equilibrio (10, 5)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, 19.6, 3.4, "Inicial (20, 2.5)", ROLES["c2"], theme, ha="right", fontsize=10)

    ax.set_xlim(3.0, 23.0)
    ax.set_ylim(0.5, 13.5)
    pure_axes(ax, [5, 10, 20], ["5", "10", "20"], [2.5, 5, 10], ["2.5", "5", "10"], xlabel="yᵢₜ", ylabel="pᵢₜ")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-p2-hiperbola", theme=th, outdir=OUTDIR_MD)
