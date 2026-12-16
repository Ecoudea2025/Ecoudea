"""Clase 08 Fig 1: Serie alternada sum (-1)^{k+1}/k oscilando hacia ln(2)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, label, end_label, gap_caps
)


def draw(theme):
    fig, ax = setup_eco(theme)
    n = np.arange(1, 7)
    terms = (-1.0) ** (n + 1) / n
    Sn = np.cumsum(terms)
    L = np.log(2.0)

    ax.axhline(L, color=ROLES["c2"], lw=2.0, ls="--", zorder=2)
    ax.plot(n, Sn, "o-", color=ROLES["c1"], lw=2.1, ms=7.0, zorder=4)

    gap_caps(ax, 3.0, L, Sn[2], accent(theme), cap=0.14, lw=2.0)
    label(ax, 3.25, 0.92, "|S₃ − S| ≤ a₄", accent(theme), theme, ha="left", fontsize=10.5)

    for i, val in enumerate(Sn):
        offset = 0.065 if i % 2 == 0 else -0.085
        label(ax, n[i], val + offset, f"S{n[i]}", ROLES["c1"], theme, ha="center", fontsize=10)

    end_label(ax, 6.25, L + 0.06, "S = ln 2 ≈ 0.693", ROLES["c2"], ha="left", fontsize=10.5)

    ax.set_xlim(0.5, 8.2)
    ax.set_ylim(0.38, 1.15)
    pure_axes(ax, [1, 2, 3, 4, 5, 6], ["1", "2", "3", "4", "5", "6"], [0.5, L, 1.0], ["0.5", "ln 2", "1.0"], xlabel="n", ylabel="Sₙ")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c08-serie-alternada", theme=th, outdir=OUTDIR_MD)
