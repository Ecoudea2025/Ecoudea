"""Problema 2 (Williamson Cap. 11): Huerto de cocos de Tom — Y'(K') y MP_K' - d."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, OUTDIR_MD, accent, save, label, end_label, pure_axes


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

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.2, 7.6), sharex=True)
    fig.patch.set_alpha(0.0)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")
        ax.grid(True, linestyle="--", linewidth=0.7, color=t["grid"], alpha=0.6)

    K = np.array([15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], dtype=float)
    Y = np.array([155.0, 162.0, 168.0, 173.0, 177.0, 180.0, 182.0, 183.8, 184.8, 185.2, 185.4])
    K_mp = K[1:]
    MP_net = np.diff(Y) - 0.1  # d = 0.1

    # Panel (a): Y'(K')
    ax1.plot(K, Y, color=ROLES["c1"], lw=2.5, marker="o", ms=4.5, zorder=3)
    k_opt, y_opt = 22.0, 183.8
    ax1.plot(k_opt, y_opt, "o", ms=8.0, color=accent(theme), zorder=6)
    ax1.plot([k_opt, k_opt], [150, y_opt], color=accent(theme), lw=1.2, ls=(0, (3, 3)))
    ax1.plot([14.4, k_opt], [y_opt, y_opt], color=accent(theme), lw=1.2, ls=(0, (3, 3)))
    label(ax1, 21.6, 187.5, "Óptimo: K'* = 22, Y'* = 183.8", accent(theme), theme, ha="right", fontsize=10.5)
    end_label(ax1, 25.25, Y[-1], "Y'(K')", ROLES["c1"], ha="left", fontsize=11)
    ax1.set_ylim(150, 193)
    pure_axes(ax1, [], [], [155, 170, 183.8], ["155", "170", "183.8"], xlabel="", ylabel="Y'")

    # Panel (b): MP_K' - d vs r = 1.0
    ax2.plot(K_mp, MP_net, color=ROLES["budget"], lw=2.5, marker="o", ms=4.5, zorder=3)
    ax2.axhline(1.0, color=ROLES["endow"], lw=1.8, ls="--", zorder=2)
    end_label(ax2, 25.35, 1.32, "r = 1.0", ROLES["endow"], ha="left", fontsize=10.5)
    end_label(ax2, 25.35, MP_net[-1] + 0.05, "MP_K' - d", ROLES["budget"], ha="left", fontsize=10.5)

    mp_opt = 1.7
    ax2.plot(k_opt, mp_opt, "o", ms=8.0, color=accent(theme), zorder=6)
    ax2.plot([k_opt, k_opt], [0, mp_opt], color=accent(theme), lw=1.2, ls=(0, (3, 3)))
    label(ax2, 22.3, 3.6, "I* = 4 (1.7 > r)", accent(theme), theme, ha="left", fontsize=10.0)
    label(ax2, 23.1, 1.85, "K'=23: 0.9 < r", t["muted"], theme, ha="left", fontsize=9.5, bold=False)

    ax2.set_xlim(14.4, 27.8)
    ax2.set_ylim(0, 7.8)
    pure_axes(ax2, [15, 18, 20, 22, 25], ["15", "18", "20", "22*", "25"], [0, 1.0, 3.0, 5.0, 7.0], ["0", "1.0", "3.0", "5.0", "7.0"], xlabel="K'", ylabel="MP_K' - d")

    fig.tight_layout()
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/williamson-tom-cocos", theme=th, outdir=OUTDIR_MD)
