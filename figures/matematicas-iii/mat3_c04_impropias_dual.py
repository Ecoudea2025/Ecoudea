"""Clase 04 Fig 1: Integrales impropias — Tipo I convergente (e^{-x}) vs Tipo II divergente (1/x^2)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, OUTDIR_MD, save, pure_axes, label, end_label, shade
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
    fig.subplots_adjust(wspace=0.26, top=0.86)

    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    x1 = np.linspace(-1.2, 5.0, 250)
    xs1 = np.linspace(-1.0, 5.0, 220)
    shade(ax1, xs1, 0.0, np.exp(-xs1), theme, "excl")
    ax1.axhline(0, color=t["edge"], lw=1.0)
    ax1.plot(x1, np.exp(-x1), color=ROLES["c1"], lw=2.5)
    label(ax1, 0.65, 1.35, "A = ∫₋₁^∞ e⁻ˣ dx = e", ROLES["c1"], theme, ha="left", fontsize=10.5)
    end_label(ax1, 5.08, np.exp(-5.0) + 0.16, "y = e⁻ˣ", ROLES["c1"], ha="left", fontsize=11)
    ax1.set_xlim(-1.4, 6.2)
    ax1.set_ylim(-0.2, 3.4)
    ax1.set_title("Tipo I convergente", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [-1, 0, 2, 4], ["-1", "0", "2", "4"], [0, 1, 2, 3], ["0", "1", "2", "3"], xlabel="x", ylabel="y")

    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    xl = np.linspace(-2.0, -0.28, 160)
    xr = np.linspace(0.28, 1.0, 140)
    shade(ax2, xl, 0.0, 1.0 / (xl ** 2), theme, "loss")
    shade(ax2, xr, 0.0, 1.0 / (xr ** 2), theme, "loss")
    ax2.axhline(0, color=t["edge"], lw=1.0)
    ax2.axvline(0, color=t["muted"], lw=1.3, ls="--")
    ax2.plot(xl, 1.0 / (xl ** 2), color=ROLES["c1"], lw=2.5)
    ax2.plot(xr, 1.0 / (xr ** 2), color=ROLES["c1"], lw=2.5)
    label(ax2, -1.25, 6.0, "Diverge (x = 0)", "#e11d48", theme, ha="center", fontsize=10.5)
    end_label(ax2, 1.06, 1.0, "y = 1/x²", ROLES["c1"], ha="left", fontsize=11)
    ax2.set_xlim(-2.2, 1.8)
    ax2.set_ylim(-0.4, 10.5)
    ax2.set_title("Tipo II divergente", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [-2, -1, 0, 1], ["-2", "-1", "0", "1"], [0, 5, 10], ["0", "5", "10"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c04-impropias-dual", theme=th, outdir=OUTDIR_MD)
