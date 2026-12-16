"""Clase 05 Fig 2: Retrato de fase logístico y comparación exacta vs Euler."""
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

    # Panel izquierdo: Retrato de fase dy/dx = y(2 - 0.5y) -> equilibrios y=0 (repelente) y y=4 (atractor)
    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    x_p = np.linspace(0, 5, 160)
    # Algunas trayectorias logísticas
    for y0, col in [(5.5, ROLES["c2"]), (2.2, ROLES["c1"]), (0.6, ROLES["budget"])]:
        A = (4.0 - y0) / y0
        ax1.plot(x_p, 4.0 / (1.0 + A * np.exp(-2.0 * x_p)), color=col, lw=2.3)
    ax1.axhline(4.0, color=accent(theme), lw=2.0, ls="--")
    ax1.axhline(0.0, color="#e11d48", lw=1.8, ls="--")
    # Flechas de fase en x=0.35
    flow(ax1, (0.35, 3.6), (0.35, 1.5), accent(theme), lw=2.0)
    flow(ax1, (0.35, 4.4), (0.35, 5.6), ROLES["c2"], lw=2.0)
    label(ax1, 4.8, 4.25, "y = a/b (atractor)", accent(theme), theme, ha="right", fontsize=10)
    label(ax1, 4.8, 0.35, "y = 0 (repelente)", "#e11d48", theme, ha="right", fontsize=10)
    ax1.set_xlim(0, 5.1)
    ax1.set_ylim(-0.4, 6.1)
    ax1.set_title("Retrato de fase logístico", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [0, 2, 4], ["0", "2", "4"], [0, 4], ["0", "a/b"], xlabel="x", ylabel="y")

    # Panel derecho: Exacta y = e^{0.1(x^2-1)} vs Euler h=0.25 en [1, 2]
    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    xe = np.linspace(1.0, 2.0, 150)
    ye = np.exp(0.1 * (xe ** 2 - 1.0))
    # Euler: y_{n+1} = y_n + h * 0.2 * x_n * y_n
    xh = [1.0, 1.25, 1.5, 1.75, 2.0]
    yh = [1.0]
    for xi in xh[:-1]:
        yh.append(yh[-1] + 0.25 * (0.2 * xi * yh[-1]))

    ax2.plot(xe, ye, color=ROLES["c1"], lw=2.6)
    ax2.plot(xh, yh, "o-", color=ROLES["c2"], lw=2.1, ms=6.5, zorder=5)
    end_label(ax2, 2.03, ye[-1] + 0.03, "Exacta", ROLES["c1"], ha="left", fontsize=10.5)
    end_label(ax2, 2.03, yh[-1] - 0.03, "Euler h=0.25", ROLES["c2"], ha="left", fontsize=10.5)
    ax2.set_xlim(0.95, 2.42)
    ax2.set_ylim(0.95, 1.42)
    ax2.set_title("Exacta vs Método de Euler", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [1.0, 1.5, 2.0], ["1.0", "1.5", "2.0"], [1.0, 1.2, 1.4], ["1.0", "1.2", "1.4"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c05-logistica-euler", theme=th, outdir=OUTDIR_MD)
