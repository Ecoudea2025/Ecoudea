"""Choques factoriales simultaneos en (N, w) y (N, Y). Clase 20."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, OUTDIR_MD, save, label, end_label, pure_axes


def w_nd(N, scale=1.0):
    return 3.4 * scale * (np.maximum(N, 0.4) / 5.0) ** (-0.42)


def w_ns(N, shift=1.0):
    return 1.5 * shift * N / (10.5 - N + 1.5)


def prod(N, scale=1.0):
    return 5.2 * scale * (N ** 0.55)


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
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.8, 7.6), sharex=True)
    fig.patch.set_alpha(0.0)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")
        ax.grid(True, linestyle="--", linewidth=0.7, color=t["grid"], alpha=0.6)

    N = np.linspace(0.8, 8.8, 300)

    # Panel (a): (N, w)
    ax1.plot(N, w_nd(N, 1.0), color=ROLES["c1"], lw=2.5)
    ax1.plot(N, w_nd(N, 1.28), color=ROLES["c1"], lw=2.0, ls="--")
    ax1.plot(N, w_nd(N, 0.76), color=ROLES["alt"], lw=2.0, ls="--")
    ax1.plot(N, w_ns(N, 1.0), color=ROLES["budget"], lw=2.5)
    ax1.plot(N, w_ns(N, 0.72), color=ROLES["c2"], lw=1.9, ls=":")

    end_label(ax1, 8.8, w_nd(8.8, 1.28) + 0.25, "Nd1 (+z1, +K1)", ROLES["c1"], ha="right")
    end_label(ax1, 8.8, w_nd(8.8, 1.0) - 0.1, "Nd", ROLES["c1"], ha="left")
    end_label(ax1, 8.8, w_nd(8.8, 0.76) - 0.35, "Nd2 (-z1, -K1)", ROLES["alt"], ha="right")
    end_label(ax1, 8.2, w_ns(8.2, 1.0) + 0.35, "Ns(r)", ROLES["budget"], ha="right")
    end_label(ax1, 8.5, w_ns(8.5, 0.72) - 0.35, "Ns(r')", ROLES["c2"], ha="right")

    # Intersecciones
    pts = []
    for sc, col, lbl in [(0.76, ROLES["alt"], "N2*"), (1.0, t["fg"], "N*"), (1.28, ROLES["c1"], "N1*")]:
        idx = int(np.argmin(np.abs(w_nd(N, sc) - w_ns(N, 1.0))))
        nx, wx = N[idx], w_nd(N[idx], sc)
        pts.append((nx, wx, col, lbl))
        ax1.plot(nx, wx, "o", ms=6.5, color=col, zorder=5)
        ax1.plot([nx, nx], [0, wx], color=t["muted"], lw=1.0, ls=(0, (3, 3)))

    ax1.set_ylim(0, 7.6)
    pure_axes(ax1, [], [], [0], ["0"], xlabel="", ylabel="w")

    # Panel (b): (N, Y)
    ax2.plot(N, prod(N, 1.28), color=ROLES["c1"], lw=2.0, ls="--")
    ax2.plot(N, prod(N, 1.0), color=ROLES["c1"], lw=2.6)
    ax2.plot(N, prod(N, 0.76), color=ROLES["alt"], lw=2.0, ls="--")

    end_label(ax2, 8.8, prod(8.8, 1.28) + 0.5, "Y(+z1,+K1)", ROLES["c1"], ha="right")
    end_label(ax2, 8.8, prod(8.8, 1.0), "Y1", ROLES["c1"], ha="left")
    end_label(ax2, 8.8, prod(8.8, 0.76) - 0.6, "Y(-z1,-K1)", ROLES["alt"], ha="right")

    for (nx, _, col, lbl), sc in zip(pts, [0.76, 1.0, 1.28]):
        yx = prod(nx, sc)
        ax2.plot(nx, yx, "o", ms=6.5, color=col, zorder=5)
        ax2.plot([nx, nx], [0, yx], color=t["muted"], lw=1.0, ls=(0, (3, 3)))
        ax1.plot([nx, nx], [0, 0.1], color=t["muted"], lw=1.0)
        label(ax2, nx, -1.0, lbl, col, theme, fontsize=10.5)

    ax2.set_xlim(0, 10.2)
    ax2.set_ylim(-1.6, 24.0)
    pure_axes(ax2, [0], ["0"], [0], ["0"], xlabel="N", ylabel="Y")
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/choques-factoriales", theme=th, outdir=OUTDIR_MD)
