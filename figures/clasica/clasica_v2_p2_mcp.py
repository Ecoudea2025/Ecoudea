"""Economía Clásica M2 Práctica 2 Fig 1: Recta sraffiana r = R(1 - omega) con R = 1.1920."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, OUTDIR_MD, accent, pure_axes, project, label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    om = np.linspace(0, 1, 100)
    R = 1.1920
    r_line = R * (1.0 - om)

    ax.plot(om, r_line, color=ROLES["c1"], lw=2.8)
    ax.plot(0.60, 0.4768, "o", ms=8, color=accent(theme), zorder=5)
    ax.plot(0.0, R, "o", ms=7.5, color=ROLES["c2"], zorder=5)

    project(ax, 0.60, 0.4768, theme)
    label(ax, 0.62, 0.56, "(ω = 0.60, r = 47.68%)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, 0.04, R + 0.04, "R = 119.2% (ω = 0)", ROLES["c2"], theme, ha="left", fontsize=10)

    ax.set_xlim(-0.05, 1.12)
    ax.set_ylim(-0.05, 1.38)
    pure_axes(ax, [0, 0.60, 1], ["0", "0.60", "1"], [0, 0.4768, R], ["0%", "47.7%", "119.2%"], xlabel="ω", ylabel="r")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-p2-recta-sraffa", theme=th, outdir=OUTDIR_MD)
