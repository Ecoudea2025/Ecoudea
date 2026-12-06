"""Clase 02 Fig 2: Triángulos de sustitución trigonométrica y f(x) = sqrt(x^2-1)/x."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, OUTDIR_MD, save, accent, pure_axes, label, end_label, shade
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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.6))
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.28, top=0.86)

    ax1.set_facecolor("none")
    ax1.axis("off")
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10.5)
    ax1.set_title("Triángulos de referencia", fontsize=12, fontweight="bold", pad=8)

    cases = [
        (7.4, "x = a sin θ", "a", "x", "√(a² − x²)", ROLES["c1"]),
        (4.0, "x = a tan θ", "√(a² + x²)", "x", "a", ROLES["budget"]),
        (0.6, "x = a sec θ", "x", "√(x² − a²)", "a", ROLES["c2"]),
    ]
    for y0, title_c, hyp, opp, adj, col in cases:
        bx, by = 0.7, y0
        w, h = 2.6, 1.7
        ax1.plot([bx, bx + w, bx + w, bx], [by, by, by + h, by], color=col, lw=2.2)
        ax1.plot([bx + w - 0.26, bx + w - 0.26, bx + w], [by, by + 0.26, by + 0.26], color=col, lw=1.2)
        label(ax1, bx + 0.95, by + 0.26, "θ", col, theme, ha="center", fontsize=10)
        label(ax1, bx + w / 2 - 0.55, by + h / 2 + 0.52, hyp, col, theme, ha="right", fontsize=10)
        label(ax1, bx + w + 0.28, by + h / 2, opp, t["fg"], theme, ha="left", fontsize=10)
        label(ax1, bx + w / 2, by - 0.42, adj, t["fg"], theme, ha="center", fontsize=10)
        label(ax1, 6.2, by + h / 2, title_c, col, theme, ha="left", fontsize=11)

    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    x_neg = np.linspace(-2.35, -1.0, 200)
    x_pos = np.linspace(1.0, 2.35, 200)
    y_neg = np.sqrt(x_neg ** 2 - 1.0) / x_neg
    y_pos = np.sqrt(x_pos ** 2 - 1.0) / x_pos

    xs = np.linspace(-2.0, -1.0, 150)
    shade(ax2, xs, 0.0, np.sqrt(xs ** 2 - 1.0) / xs, theme, "loss")

    ax2.axhline(0, color=t["edge"], lw=1.0)
    ax2.axvline(0, color=t["edge"], lw=1.0)
    ax2.axhline(1, color=t["muted"], lw=1.1, ls=":")
    ax2.axhline(-1, color=t["muted"], lw=1.1, ls=":")
    ax2.plot(x_neg, y_neg, color=ROLES["c1"], lw=2.5)
    ax2.plot(x_pos, y_pos, color=ROLES["c1"], lw=2.5)
    ax2.plot([-1, 1], [0, 0], "o", ms=6.5, color=accent(theme), zorder=5)

    label(ax2, -1.55, -0.32, "Área < 0", "#e11d48", theme, ha="center", fontsize=10)
    end_label(ax2, 2.42, y_pos[-1] - 0.06, "f(x)", ROLES["c1"], ha="left", fontsize=11)

    ax2.set_xlim(-2.5, 3.0)
    ax2.set_ylim(-1.18, 1.18)
    ax2.set_title("f(x) = √(x² − 1) / x", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [-2, -1, 0, 1, 2], ["-2", "-1", "0", "1", "2"], [-1, 0, 1], ["-1", "0", "1"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c02-triangulos-sustitucion", theme=th, outdir=OUTDIR_MD)
