"""Clase 07 Fig 1: Criterio de la integral — 1/x^2 (converge) vs 1/x (diverge)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, TINTS, OUTDIR_MD, save, pure_axes, label, end_label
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.25, top=0.86)

    x = np.linspace(0.75, 6.2, 240)
    ks = np.arange(1, 6)

    # Panel izquierdo: y = 1/x^2 con rectángulos inscritos derechos [k, k+1] altura 1/(k+1)^2
    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    for k in ks:
        h = 1.0 / ((k + 1) ** 2)
        ax1.bar(k + 0.5, h, width=1.0, color=TINTS[theme]["debt"], edgecolor=ROLES["c2"], lw=1.3, zorder=2)
    ax1.plot(x, 1.0 / (x ** 2), color=ROLES["c1"], lw=2.6, zorder=4)
    label(ax1, 2.8, 0.55, "∑ 1/k² ≤ 1 + ∫₁^∞ x⁻² dx", ROLES["c1"], theme, ha="left", fontsize=10)
    ax1.set_xlim(0.5, 6.3)
    ax1.set_ylim(0, 1.25)
    ax1.set_title("Serie p = 2 (converge)", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [1, 2, 3, 4, 5, 6], ["1", "2", "3", "4", "5", "6"], [0, 0.5, 1.0], ["0", "0.5", "1"], xlabel="x, k", ylabel="y")

    # Panel derecho: y = 1/x con rectángulos circunscritos izquierdos [k, k+1] altura 1/k
    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    for k in ks:
        h = 1.0 / k
        ax2.bar(k + 0.5, h, width=1.0, color=TINTS[theme]["loss"], edgecolor="#e11d48", lw=1.3, zorder=2)
    ax2.plot(x, 1.0 / x, color=ROLES["c1"], lw=2.6, zorder=4)
    label(ax2, 2.7, 0.72, "∑ 1/k > ∫₁^∞ (1/x) dx = ∞", "#e11d48", theme, ha="left", fontsize=10)
    ax2.set_xlim(0.5, 6.3)
    ax2.set_ylim(0, 1.25)
    ax2.set_title("Serie armónica p = 1 (diverge)", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [1, 2, 3, 4, 5, 6], ["1", "2", "3", "4", "5", "6"], [0, 0.5, 1.0], ["0", "0.5", "1"], xlabel="x, k", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c07-criterio-integral", theme=th, outdir=OUTDIR_MD)
