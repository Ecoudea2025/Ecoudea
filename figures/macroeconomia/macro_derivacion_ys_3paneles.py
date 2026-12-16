"""Derivacion simultanea de Ys en 3 paneles. Clase 21."""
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
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(7.0, 9.8))
    fig.patch.set_alpha(0.0)
    for ax in (ax1, ax2, ax3):
        ax.set_facecolor("none")
        ax.grid(True, linestyle="--", linewidth=0.7, color=t["grid"], alpha=0.6)

    N = np.linspace(1.0, 8.6, 300)
    w_nd = 3.8 * (N / 4.0) ** (-0.45)
    w_ns1 = 2.1 * N / (9.6 - N + 1.5)
    w_ns2 = 1.2 * N / (9.6 - N + 1.5)

    i1 = int(np.argmin(np.abs(w_nd - w_ns1)))
    i2 = int(np.argmin(np.abs(w_nd - w_ns2)))
    N1, w1 = N[i1], w_nd[i1]
    N2, w2 = N[i2], w_nd[i2]

    # Panel 1: Mercado de trabajo (N1, w1)
    ax1.plot(N, w_nd, color=ROLES["c1"], lw=2.5)
    ax1.plot(N, w_ns1, color=ROLES["budget"], lw=2.5)
    ax1.plot(N, w_ns2, color=ROLES["alt"], lw=2.3, ls="--")
    end_label(ax1, 8.8, w_nd[-1], "Nd", ROLES["c1"], ha="left")
    end_label(ax1, 8.8, w_ns1[-1] + 0.15, "Ns(r1)", ROLES["budget"], ha="left")
    end_label(ax1, 8.8, w_ns2[-1] - 0.15, "Ns(r2)", ROLES["alt"], ha="left")
    ax1.plot(N1, w1, "o", ms=7, color=ROLES["budget"], zorder=5)
    ax1.plot(N2, w2, "o", ms=7, color=ROLES["alt"], zorder=5)
    ax1.plot([N1, N1], [0, w1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax1.plot([N2, N2], [0, w2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    label(ax1, N1, -0.48, "N1", ROLES["budget"], theme, fontsize=10.5)
    label(ax1, N2, -0.48, "N2", ROLES["alt"], theme, fontsize=10.5)
    ax1.annotate("", xy=(N2 - 0.2, 2.0), xytext=(N1 + 0.2, 2.0),
                 arrowprops=dict(arrowstyle="->", color=ROLES["alt"], lw=1.8))
    ax1.set_xlim(0, 11.4)
    ax1.set_ylim(-0.85, 7.6)
    pure_axes(ax1, [0], ["0"], [0], ["0"], xlabel="N₁", ylabel="w₁")

    # Panel 2: Funcion de produccion (N1, Y1)
    Y_fn = lambda x: 6.2 * (x ** 0.72)
    Y1, Y2 = Y_fn(N1), Y_fn(N2)
    ax2.plot(N, Y_fn(N), color=ROLES["c1"], lw=2.6)
    end_label(ax2, 8.8, Y_fn(8.6), "Y = z₁K₁^α N₁^(1-α)", ROLES["c1"], ha="left")
    ax2.plot(N1, Y1, "o", ms=7, color=ROLES["budget"], zorder=5)
    ax2.plot(N2, Y2, "o", ms=7, color=ROLES["alt"], zorder=5)
    ax2.plot([N1, N1], [0, Y1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax2.plot([N2, N2], [0, Y2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax2.plot([0, N1], [Y1, Y1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax2.plot([0, N2], [Y2, Y2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    label(ax2, -0.25, Y1, "Y1", ROLES["budget"], theme, fontsize=10.5, ha="right")
    label(ax2, -0.25, Y2, "Y2", ROLES["alt"], theme, fontsize=10.5, ha="right")
    ax2.set_xlim(0, 11.4)
    ax2.set_ylim(0, 32.0)
    pure_axes(ax2, [0], ["0"], [0], ["0"], xlabel="N₁", ylabel="Y₁")

    # Panel 3: Oferta agregada Ys en (Y1, r)
    r1, r2 = 3.2, 6.4
    Y_grid = np.linspace(Y1 - 2.2, Y2 + 2.2, 200)
    slope = (r2 - r1) / (Y2 - Y1)
    r_ys = r1 + slope * (Y_grid - Y1)
    ax3.plot(Y_grid, r_ys, color=ROLES["c1"], lw=2.7)
    end_label(ax3, Y_grid[-1] + 0.35, r_ys[-1], "Ys", ROLES["c1"], ha="left")
    ax3.plot(Y1, r1, "o", ms=7, color=ROLES["budget"], zorder=5)
    ax3.plot(Y2, r2, "o", ms=7, color=ROLES["alt"], zorder=5)
    ax3.plot([Y1, Y1], [0, r1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax3.plot([Y2, Y2], [0, r2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax3.plot([0, Y1], [r1, r1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax3.plot([0, Y2], [r2, r2], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    label(ax3, Y1, -0.55, "Y1", ROLES["budget"], theme, fontsize=10.5)
    label(ax3, Y2, -0.55, "Y2", ROLES["alt"], theme, fontsize=10.5)
    label(ax3, -0.35, r1, "r1", ROLES["budget"], theme, fontsize=10.5, ha="right")
    label(ax3, -0.35, r2, "r2", ROLES["alt"], theme, fontsize=10.5, ha="right")
    ax3.set_xlim(0, 32.0)
    ax3.set_ylim(-0.9, 9.2)
    pure_axes(ax3, [0], ["0"], [0], ["0"], xlabel="Y₁", ylabel="r")

    fig.tight_layout()
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/derivacion-ys-3paneles", theme=th, outdir=OUTDIR_MD)
