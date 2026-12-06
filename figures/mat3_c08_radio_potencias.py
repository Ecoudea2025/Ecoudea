"""Clase 08 Fig 2: Intervalo de convergencia [2, 8) y sumas parciales de 1/(1-x)."""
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.25, top=0.86)

    ax1.set_facecolor("none")
    ax1.grid(False)
    ax1.spines["left"].set_visible(False)
    ax1.set_yticks([])
    ax1.axhline(0, color=t["muted"], lw=1.4, zorder=1)
    ax1.plot([2, 8], [0, 0], color=ROLES["c1"], lw=5.0, zorder=3)
    ax1.plot(2, 0, "o", ms=9.5, color=ROLES["c1"], zorder=5)
    ax1.plot(8, 0, "o", ms=9.5, mfc="#faf8f1" if theme == "light" else "#0a0f1a", mec=ROLES["c1"], mew=2.2, zorder=5)
    ax1.plot(5, 0, "o", ms=7.5, color=accent(theme), zorder=5)
    ax1.annotate("", xy=(2, 0.25), xytext=(5, 0.25), arrowprops=dict(arrowstyle="<->", color=ROLES["c2"], lw=1.6))
    ax1.annotate("", xy=(5, 0.25), xytext=(8, 0.25), arrowprops=dict(arrowstyle="<->", color=ROLES["c2"], lw=1.6))
    label(ax1, 3.5, 0.36, "R = 3", ROLES["c2"], theme, ha="center", fontsize=10.5)
    label(ax1, 6.5, 0.36, "R = 3", ROLES["c2"], theme, ha="center", fontsize=10.5)
    label(ax1, 5.0, -0.22, "Centro a = 5", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax1, 2.0, -0.22, "2 (incl.)", ROLES["c1"], theme, ha="center", fontsize=10)
    label(ax1, 8.0, -0.22, "8 (excl.)", ROLES["c1"], theme, ha="center", fontsize=10)
    ax1.set_xlim(0.5, 9.5)
    ax1.set_ylim(-0.6, 0.75)
    ax1.set_xticks([2, 5, 8])
    ax1.set_title("Intervalo [2, 8)", fontsize=12, fontweight="bold", pad=8)

    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    x = np.linspace(-1.25, 0.85, 220)
    ax2.plot(x, 1.0 / (1.0 - x), color=ROLES["c1"], lw=2.8, zorder=4)
    for N, col, ls in [(2, ROLES["c2"], "--"), (5, ROLES["budget"], "-."), (8, ROLES["alt"], ":")]:
        s = sum(x ** k for k in range(N + 1))
        ax2.plot(x, s, color=col, lw=1.9, ls=ls, zorder=3)
    ax2.axvline(-1.0, color=t["muted"], lw=1.1, ls=":")
    ax2.axvline(1.0, color=t["muted"], lw=1.1, ls=":")
    end_label(ax2, 0.90, 5.4, "1/(1−x)", ROLES["c1"], ha="left", fontsize=10.5)
    end_label(ax2, -1.30, sum((-1.25) ** k for k in range(3)), "S₂", ROLES["c2"], ha="right", fontsize=10)
    label(ax2, -0.45, 4.35, "Converge en |x| < 1", ROLES["budget"], theme, ha="center", fontsize=10)
    ax2.set_xlim(-1.65, 1.65)
    ax2.set_ylim(-1.2, 6.2)
    ax2.set_title("Aproximación de 1/(1 − x)", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [-1, 0, 1], ["-1", "0", "1"], [0, 2, 4, 6], ["0", "2", "4", "6"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c08-radio-potencias", theme=th, outdir=OUTDIR_MD)
