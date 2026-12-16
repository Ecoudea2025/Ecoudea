"""Práctica 03 Fig 2: Intervalo (-1, 3) y convergencia del multiplicador 50(0.6)^k -> 125."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, OUTDIR_MD, save, accent, pure_axes, label, end_label
)


def draw(theme):
    t = THEMES[theme]
    plt.rcParams["svg.hashsalt"] = "ecoudea"
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "DejaVu Sans"],
        "font.size": 11,
        "axes.edgecolor": t["edge"],
        "axes.labelcolor": t["fg"],
        "text.color": t["fg"],
        "xtick.color": t["fg"],
        "ytick.color": t["fg"],
        "grid.color": t["grid"],
        "grid.alpha": 0.65,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 1.3,
    })

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.6, 5.2), gridspec_kw={"height_ratios": [1, 2.2]})
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(hspace=0.42, top=0.90)

    # Panel superior: recta (-1, 3) con a=1, R=2
    ax1.set_facecolor("none")
    ax1.grid(False)
    ax1.spines["left"].set_visible(False)
    ax1.set_yticks([])
    ax1.axhline(0, color=t["muted"], lw=1.3)
    ax1.plot([-1, 3], [0, 0], color=ROLES["c1"], lw=5.0, zorder=3)
    bg_dot = "#faf8f1" if theme == "light" else "#0a0f1a"
    ax1.plot([-1, 3], [0, 0], "o", ms=9.5, mfc=bg_dot, mec=ROLES["c1"], mew=2.2, zorder=5)
    ax1.plot(1, 0, "o", ms=7.5, color=accent(theme), zorder=5)
    label(ax1, 1.0, 0.35, "Centro a = 1, R = 2", accent(theme), theme, ha="center", fontsize=10.5)
    ax1.set_xlim(-2.0, 4.0)
    ax1.set_ylim(-0.45, 0.75)
    ax1.set_xticks([-1, 1, 3])
    ax1.set_title("Intervalo de convergencia (−1, 3)", fontsize=11.5, fontweight="bold", pad=6)

    # Panel inferior: sumas parciales 50(0.6)^k -> 125
    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    n = np.arange(1, 15)
    Sn = 125.0 * (1.0 - 0.6 ** n)
    ax2.bar(n, Sn, width=0.6, color=ROLES["c1"], zorder=3)
    ax2.axhline(125.0, color=ROLES["c2"], lw=2.0, ls="--", zorder=4)
    label(ax2, 14.0, 137.0, "S = 125", ROLES["c2"], theme, ha="right", fontsize=10.5)
    ax2.set_xlim(0.2, 15.2)
    ax2.set_ylim(0, 150)
    ax2.set_title("Multiplicador: ∑ 50(0.6)ᵏ → 125", fontsize=11.5, fontweight="bold", pad=6)
    pure_axes(ax2, [1, 5, 10, 14], ["1", "5", "10", "14"], [0, 50, 100, 125], ["0", "50", "100", "125"], xlabel="n", ylabel="Sₙ")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p03-intervalo-multiplicador", theme=th, outdir=OUTDIR_MD)
