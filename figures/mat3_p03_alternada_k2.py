"""Práctica 03 Fig 1: Sumas parciales de sum (-1)^{k+1}/k^2 hacia pi^2/12."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    n = np.arange(1, 13)
    Sn = np.cumsum((-1.0) ** (n + 1) / (n ** 2))
    L = (np.pi ** 2) / 12.0

    ax.axhline(L, color=ROLES["c2"], lw=2.0, ls="--", zorder=2)
    ax.plot(n, Sn, "o-", color=ROLES["c1"], lw=2.1, ms=6.5, zorder=4)
    end_label(ax, 12.35, L + 0.03, "π²/12 ≈ 0.8225", ROLES["c2"], ha="left", fontsize=10.5)

    ax.set_xlim(0.4, 15.6)
    ax.set_ylim(0.7, 1.05)
    pure_axes(ax, [1, 4, 8, 12], ["1", "4", "8", "12"], [0.75, L, 1.0], ["0.75", "π²/12", "1.0"], xlabel="n", ylabel="Sₙ")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p03-alternada-k2", theme=th, outdir=OUTDIR_MD)
