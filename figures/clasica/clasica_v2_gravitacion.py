"""Economía Clásica M2 Fig 5: Gravitación de Boggio y demanda efectiva y*p = 36."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, OUTDIR_MD, save, accent, pure_axes, label, end_label, flow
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
    fig.subplots_adjust(wspace=0.28, top=0.86)

    # Panel izquierdo: trayectoria temporal p_it hacia p*=4 desde p0=12 y p0=2.4
    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    t_dom = np.arange(0, 11)
    p_high = 4.0 + 8.0 * (0.62 ** t_dom)
    p_low = 4.0 - 1.6 * (0.62 ** t_dom)

    ax1.axhline(4.0, color=accent(theme), lw=2.0, ls="--")
    ax1.plot(t_dom, p_high, "o-", color=ROLES["c2"], lw=2.2, ms=5.5)
    ax1.plot(t_dom, p_low, "o-", color=ROLES["c1"], lw=2.2, ms=5.5)

    label(ax1, 0.3, 11.4, "Escasez (p₀=12)", ROLES["c2"], theme, ha="left", fontsize=10)
    label(ax1, 0.3, 1.6, "Abundancia (p₀=2.4)", ROLES["c1"], theme, ha="left", fontsize=10)
    end_label(ax1, 10.2, 4.0, "p* = 4", accent(theme), ha="left", fontsize=10.5)
    ax1.set_xlim(-0.3, 11.8)
    ax1.set_ylim(0.5, 13.0)
    ax1.set_title("Convergencia de precio de mercado", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [0, 5, 10], ["0", "5", "10"], [2.4, 4, 12], ["2.4", "4", "12"], xlabel="t", ylabel="pᵢₜ")

    # Panel derecho: hipérbola y*p = 36, equilibrio (9, 4)
    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    yg = np.linspace(2.8, 16.0, 200)
    ax2.plot(yg, 36.0 / yg, color=ROLES["c1"], lw=2.6)
    ax2.plot([3, 9, 15], [12, 4, 2.4], "o", ms=7, color=ROLES["c2"], zorder=5)
    ax2.plot(9, 4, "o", ms=8.5, color=accent(theme), zorder=6)

    flow(ax2, (7.6, 4.7), (4.2, 8.6), ROLES["c2"], lw=1.8)
    flow(ax2, (10.4, 3.45), (13.8, 2.65), ROLES["c1"], lw=1.8)
    label(ax2, 9.2, 5.2, "E*(9, 4)", accent(theme), theme, ha="left", fontsize=10.5)
    ax2.set_xlim(2.0, 17.0)
    ax2.set_ylim(1.0, 13.5)
    ax2.set_title("Hipérbola yᵢₜ·pᵢₜ = 36", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [3, 9, 15], ["3", "9", "15"], [2.4, 4, 12], ["2.4", "4", "12"], xlabel="yᵢₜ", ylabel="pᵢₜ")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-gravitacion-boggio", theme=th, outdir=OUTDIR_MD)
