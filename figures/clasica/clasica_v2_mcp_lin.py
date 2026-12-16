"""Economía Clásica M2 Fig 4: Linealización MCP r = R(1 - omega) e invarianza de P_MCP."""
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3))
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.28, top=0.86)

    # Panel izquierdo: r = R(1 - omega) con R = 1.565
    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    om = np.linspace(0, 1, 100)
    R = 1.565
    ax1.plot(om, R * (1.0 - om), color=ROLES["c1"], lw=2.8)
    ax1.plot([0, 1], [R, 0], "o", ms=7, color=accent(theme), zorder=5)
    label(ax1, 0.52, 0.95, "r = R(1 − ω)", ROLES["c1"], theme, ha="left", fontsize=11)
    ax1.set_xlim(-0.05, 1.12)
    ax1.set_ylim(-0.05, 1.78)
    ax1.set_title("Linealización con PNP = 1", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [0, 0.5, 1], ["0", "0.5", "1"], [0, 0.78, R], ["0", "0.78", "R=1.565"], xlabel="ω", ylabel="r")

    # Panel derecho: precios normalizados p1 (-37%), p2 (+23.3%) y P_MCP constante = 1.631
    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    r_dom = np.linspace(0, 1.565, 120)
    p1 = 2.0 * (1.0 - 0.37 * (r_dom / 1.565))
    p2 = 1.35 * (1.0 + 0.233 * (r_dom / 1.565))
    pmcp = np.full_like(r_dom, 1.631)

    ax2.plot(r_dom, p1, color=ROLES["c2"], lw=2.4)
    ax2.plot(r_dom, p2, color=ROLES["budget"], lw=2.4)
    ax2.plot(r_dom, pmcp, color=ROLES["c1"], lw=2.8, ls="--")

    end_label(ax2, 1.60, p1[-1], "p₁ (−37%)", ROLES["c2"], ha="left", fontsize=10)
    end_label(ax2, 1.60, p2[-1] + 0.08, "p₂ (+23%)", ROLES["budget"], ha="left", fontsize=10)
    end_label(ax2, 1.60, 1.631 - 0.08, "P_MCP = 1.63", ROLES["c1"], ha="left", fontsize=10)

    ax2.set_xlim(0, 2.22)
    ax2.set_ylim(1.0, 2.15)
    ax2.set_title("Invarianza de la MCP", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [0, 0.8, 1.565], ["0", "0.8", "R"], [1.2, 1.631, 2.0], ["1.2", "1.63", "2.0"], xlabel="r", ylabel="Precios")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-linealizacion-mcp", theme=th, outdir=OUTDIR_MD)
