"""Clase 10 Fig 2: Región polar 0 <= r <= sqrt(8), pi/4 <= theta <= pi/2."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, TINTS, OUTDIR_MD,
    pure_axes, label
)


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(6.2, 5.2))
    t = THEMES[theme]
    Rmax = np.sqrt(8.0)

    th = np.linspace(np.pi / 4, np.pi / 2, 120)
    poly_x = np.concatenate([[0.0], Rmax * np.cos(th), [0.0]])
    poly_y = np.concatenate([[0.0], Rmax * np.sin(th), [0.0]])
    ax.fill(poly_x, poly_y, color=TINTS[theme]["excl"], zorder=1)

    for r in [1.0, 2.0]:
        ax.plot(r * np.cos(th), r * np.sin(th), color=ROLES["c1"], lw=1.0, ls=":", zorder=2)
    ax.plot(Rmax * np.cos(th), Rmax * np.sin(th), color=ROLES["c1"], lw=2.6, zorder=4)
    ax.plot([0, Rmax * np.cos(np.pi / 4)], [0, Rmax * np.sin(np.pi / 4)], color=ROLES["c2"], lw=2.3, zorder=4)
    ax.plot([0, 0], [0, Rmax], color=ROLES["c2"], lw=2.3, zorder=4)

    th_mid = 0.375 * np.pi
    ax.plot([0, Rmax * np.cos(th_mid)], [0, Rmax * np.sin(th_mid)], color=t["muted"], lw=1.1, ls="--", zorder=2)

    label(ax, 1.55, 2.85, "R: r dr dθ", ROLES["c1"], theme, ha="left", fontsize=11)
    label(ax, 2.2, 1.85, "y = x (θ = π/4)", ROLES["c2"], theme, ha="left", fontsize=10.5)
    label(ax, 0.18, 3.02, "r = √8", ROLES["c1"], theme, ha="left", fontsize=10.5)

    ax.set_aspect("equal")
    ax.set_xlim(-0.3, 3.7)
    ax.set_ylim(-0.2, 3.45)
    pure_axes(ax, [0, 2, Rmax], ["0", "2", "√8"], [0, 2, Rmax], ["0", "2", "√8"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c10-region-polar", theme=th, outdir=OUTDIR_MD)
