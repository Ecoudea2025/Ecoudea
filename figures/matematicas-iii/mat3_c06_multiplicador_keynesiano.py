"""Clase 06 Fig 2: Multiplicador keynesiano S_n = sum_{k=0}^{n-1} 100(0.8)^k -> 500."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    n = np.arange(1, 21)
    Sn = 500.0 * (1.0 - 0.8 ** n)

    ax.bar(n, Sn, width=0.62, color=ROLES["c1"], edgecolor=ROLES["c1"], zorder=3)
    ax.axhline(500.0, color=ROLES["c2"], lw=2.2, ls="--", zorder=4)

    label(ax, 20.0, 522.0, "S = 500", ROLES["c2"], theme, ha="right", fontsize=11)
    label(ax, 10.5, 240.0, "c = 0.8 ⇒ k = 1/(1−c) = 5", THEMES[theme]["fg"], theme, ha="center", fontsize=11)

    ax.set_xlim(0.2, 21.5)
    ax.set_ylim(0, 580)
    pure_axes(ax, [1, 5, 10, 15, 20], ["1", "5", "10", "15", "20"], [0, 250, 500], ["0", "250", "500"], xlabel="Ronda n", ylabel="Sₙ")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c06-multiplicador-keynesiano", theme=th, outdir=OUTDIR_MD)
