"""Derivacion de Yd desde la linea de 45 grados en 2 paneles. Clase 21."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, OUTDIR_MD, save, label, end_label, pure_axes


def draw(theme):
    plt.rcParams["svg.hashsalt"] = "ecoudea"
    t = THEMES[theme]
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "DejaVu Sans"],
        "font.size": 10.5,
        "axes.edgecolor": t["muted"],
        "axes.labelcolor": t["fg"],
        "text.color": t["fg"],
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 7.6), sharex=True)
    fig.patch.set_alpha(0.0)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")
        ax.grid(True, linestyle="--", linewidth=0.7, color=t["grid"], alpha=0.6)

    Y = np.linspace(0, 13.8, 200)
    pmc = 0.45
    A1, A2 = 5.5, 3.3
    Y1 = A1 / (1 - pmc)  # 10.0
    Y2 = A2 / (1 - pmc)  # 6.0

    # Panel 1: Linea de 45 grados
    ax1.plot(Y, Y, color=t["muted"], lw=1.4, ls="--")
    end_label(ax1, 14.0, 14.0, "45° (DA = Y₁)", t["muted"], ha="left")
    ax1.plot(Y, A1 + pmc * Y, color=ROLES["c1"], lw=2.5)
    ax1.plot(Y, A2 + pmc * Y, color=ROLES["alt"], lw=2.4)
    end_label(ax1, 14.0, A1 + pmc * 13.8, "DA(r1)", ROLES["c1"], ha="left")
    end_label(ax1, 14.0, A2 + pmc * 13.8, "DA(r2)", ROLES["alt"], ha="left")

    ax1.plot(Y1, Y1, "o", ms=7, color=ROLES["c1"], zorder=5)
    ax1.plot(Y2, Y2, "o", ms=7, color=ROLES["alt"], zorder=5)
    ax1.plot([Y1, Y1], [0, Y1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax1.plot([Y2, Y2], [0, Y2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax1.annotate("", xy=(1.8, A2 + pmc * 1.8 + 0.15), xytext=(1.8, A1 + pmc * 1.8 - 0.15),
                 arrowprops=dict(arrowstyle="->", color=ROLES["alt"], lw=1.8))
    label(ax1, 2.2, 0.5 * (A1 + A2) + pmc * 1.8, "↑ r", ROLES["alt"], theme, fontsize=10, ha="left")
    ax1.set_ylim(0, 15.2)
    pure_axes(ax1, [], [], [0], ["0"], xlabel="", ylabel="DA")

    # Panel 2: Curva Yd en (Y1, r)
    r1, r2 = 3.0, 6.5
    Yp = np.linspace(5.5, 13.5, 200)
    slope = (r2 - r1) / (Y2 - Y1)
    rp = r1 + slope * (Yp - Y1)
    ax2.plot(Yp, rp, color=ROLES["c2"], lw=2.7)
    end_label(ax2, 13.7, r1 + slope * (13.5 - Y1), "Yd", ROLES["c2"], ha="left")
    ax2.plot(Y1, r1, "o", ms=7, color=ROLES["c1"], zorder=5)
    ax2.plot(Y2, r2, "o", ms=7, color=ROLES["alt"], zorder=5)
    ax2.plot([Y1, Y1], [0, r1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax2.plot([Y2, Y2], [0, r2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax2.plot([0, Y1], [r1, r1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax2.plot([0, Y2], [r2, r2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    label(ax2, Y1, -0.55, "Y1", ROLES["c1"], theme, fontsize=10.5)
    label(ax2, Y2, -0.55, "Y2", ROLES["alt"], theme, fontsize=10.5)
    label(ax2, -0.35, r1, "r1", ROLES["c1"], theme, fontsize=10.5, ha="right")
    label(ax2, -0.35, r2, "r2", ROLES["alt"], theme, fontsize=10.5, ha="right")
    ax2.set_xlim(0, 17.5)
    ax2.set_ylim(-0.9, 9.2)
    pure_axes(ax2, [0], ["0"], [0], ["0"], xlabel="Y₁", ylabel="r")

    fig.tight_layout()
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/derivacion-yd-45grados", theme=th, outdir=OUTDIR_MD)
