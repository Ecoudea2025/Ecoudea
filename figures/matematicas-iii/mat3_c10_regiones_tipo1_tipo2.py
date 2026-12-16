"""Clase 10 Fig 1: Regiones Tipo I (barrido dy) y Tipo II (barrido dx) para Fubini."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, OUTDIR_MD, save, pure_axes, label, end_label, shade, flow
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3))
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.25, top=0.86)

    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    x1 = np.linspace(0.5, 3.0, 200)
    g1 = 0.25 * (x1 - 1.5) ** 2 + 0.5
    g2 = -0.3 * (x1 - 1.8) ** 2 + 3.2
    shade(ax1, x1, g1, g2, theme, "excl")
    ax1.plot(x1, g1, color=ROLES["c2"], lw=2.3)
    ax1.plot(x1, g2, color=ROLES["c1"], lw=2.3)
    ax1.plot([0.5, 0.5], [g1[0], g2[0]], color=t["muted"], lw=1.4, ls="--")
    ax1.plot([3.0, 3.0], [g1[-1], g2[-1]], color=t["muted"], lw=1.4, ls="--")
    xm = 1.75
    g1m = 0.25 * (xm - 1.5) ** 2 + 0.5
    g2m = -0.3 * (xm - 1.8) ** 2 + 3.2
    flow(ax1, (xm, g2m - 0.08), (xm, g1m + 0.08), ROLES["c1"], lw=2.2)
    label(ax1, xm + 0.16, 1.85, "dy", ROLES["c1"], theme, ha="left", fontsize=11)
    end_label(ax1, 3.06, g2[-1], "y = g₂(x)", ROLES["c1"], ha="left", fontsize=10)
    end_label(ax1, 3.06, g1[-1], "y = g₁(x)", ROLES["c2"], ha="left", fontsize=10)
    ax1.set_xlim(0, 4.15)
    ax1.set_ylim(0, 3.8)
    ax1.set_title("Región Tipo I (dy dx)", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [0.5, 3.0], ["a", "b"], [0], ["0"], xlabel="x", ylabel="y")

    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    x2 = np.linspace(0.0, 2.0, 180)
    shade(ax2, x2, x2 ** 2, 4.0, theme, "excl")
    ax2.plot(x2, x2 ** 2, color=ROLES["c1"], lw=2.5)
    ax2.plot([0.0, 2.0], [4.0, 4.0], color=ROLES["c2"], lw=2.2)
    ax2.axvline(0.0, color=t["edge"], lw=1.2)
    flow(ax2, (np.sqrt(2.25) - 0.06, 2.25), (0.06, 2.25), ROLES["c2"], lw=2.2)
    label(ax2, 0.75, 2.6, "dx (0 ≤ x ≤ √y)", ROLES["c2"], theme, ha="center", fontsize=10)
    end_label(ax2, 2.08, 4.0, "y = 4", ROLES["c2"], ha="left", fontsize=10.5)
    label(ax2, 1.72, 1.8, "y = x²", ROLES["c1"], theme, ha="left", fontsize=10.5)
    ax2.set_xlim(-0.2, 2.85)
    ax2.set_ylim(-0.2, 4.6)
    ax2.set_title("Región Tipo II (dx dy)", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [0, 2], ["0", "2"], [0, 4], ["0", "4"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c10-regiones-tipo1-tipo2", theme=th, outdir=OUTDIR_MD)
