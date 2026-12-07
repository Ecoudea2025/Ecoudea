"""Economía Clásica M2 Práctica 1 Fig 2: Frontera w_l1 - r (gamma > 0 vs gamma = 0)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, OUTDIR_MD, accent, pure_axes, label, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    # Punto 6: a12=0.25, l1=0.5, a22=0.2, l2=0.8 => gamma = 0.25*0.8 - 0.2*0.5 = +0.10 > 0
    # Frontera: 0.5*w + 0.1*w*(1+r) + 0.2*(1+r) = 1 => w(r) = (0.8 - 0.2r) / (0.6 + 0.1r)
    r = np.linspace(0, 4.0, 200)
    w_conv = (0.8 - 0.2 * r) / (0.6 + 0.1 * r)
    w_lin = (0.8 - 0.2 * r) / 0.6

    ax.plot(r, w_lin, color=ROLES["budget"], lw=2.0, ls="--")
    ax.plot(r, w_conv, color=ROLES["c1"], lw=2.7)
    ax.plot([0, 4.0], [4.0 / 3.0, 0], "o", ms=7, color=accent(theme), zorder=5)

    label(ax, 1.4, 0.55, "γ = +0.10 > 0 (convexa)", ROLES["c1"], theme, ha="left", fontsize=10.5)
    label(ax, 2.0, 0.88, "γ = 0 (lineal)", ROLES["budget"], theme, ha="left", fontsize=10.5)
    end_label(ax, 4.08, 0.06, "R = 4", accent(theme), ha="left", fontsize=10.5)

    ax.set_xlim(-0.1, 4.7)
    ax.set_ylim(-0.08, 1.52)
    pure_axes(ax, [0, 1, 2, 4], ["0", "1", "2", "R=4"], [0, 0.67, 4 / 3], ["0", "0.67", "Ŵ=1.33"], xlabel="r", ylabel="wₗ₁")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-p1-wr-gamma", theme=th, outdir=OUTDIR_MD)
