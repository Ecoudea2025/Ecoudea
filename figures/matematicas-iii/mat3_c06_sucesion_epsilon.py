"""Clase 06 Fig 1: Convergencia de sucesiones (banda epsilon-N y f(x) vs a_n)."""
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.26, top=0.86)

    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    L, eps = 1.0, 0.25
    ax1.axhspan(L - eps, L + eps, color="#E2EACD" if theme == "light" else "#192718", zorder=1)
    ax1.axhline(L, color=accent(theme), lw=1.8, ls="--")
    n = np.arange(1, 15)
    an = L + 1.8 * ((-0.72) ** n)
    ax1.plot(n, an, "o", color=ROLES["c1"], ms=6.0, zorder=5)
    ax1.axvline(6.5, color=t["muted"], lw=1.2, ls=":")
    label(ax1, 6.7, 2.05, "n > N", t["muted"], theme, ha="left", fontsize=10)
    label(ax1, 13.8, L + eps + 0.16, "L + ε", accent(theme), theme, ha="right", fontsize=10)
    label(ax1, 13.8, L - eps - 0.22, "L − ε", accent(theme), theme, ha="right", fontsize=10)
    ax1.set_xlim(0.5, 14.8)
    ax1.set_ylim(-0.5, 2.5)
    ax1.set_title("Definición ε–N de límite", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [1, 6, 12], ["1", "N", "12"], [L - eps, L, L + eps], ["L−ε", "L", "L+ε"], xlabel="n", ylabel="aₙ")

    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    xc = np.linspace(1.0, 12.0, 200)
    ax2.axhline(1.0, color=t["muted"], lw=1.4, ls="--")
    ax2.plot(xc, 1.0 + 1.5 / xc, color=ROLES["c1"], lw=2.2, ls="--")
    nd = np.arange(1, 13)
    ax2.plot(nd, 1.0 + 1.5 / nd, "o", color=ROLES["c2"], ms=6.0, zorder=5)
    end_label(ax2, 12.4, 1.0 + 1.5 / 12.0 + 0.15, "f(x) → L", ROLES["c1"], ha="left", fontsize=10.5)
    label(ax2, 3.2, 1.9, "aₙ = f(n)", ROLES["c2"], theme, ha="left", fontsize=10.5)
    ax2.set_xlim(0.5, 15.2)
    ax2.set_ylim(0.7, 2.75)
    ax2.set_title("Función continua vs sucesión", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [1, 5, 10], ["1", "5", "10"], [1, 2], ["L", "2"], xlabel="n, x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c06-sucesion-epsilon", theme=th, outdir=OUTDIR_MD)
