"""Problema 12 (Williamson Cap. 11): Destruccion de capital K como colateral."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, OUTDIR_MD, accent, save, label, end_label, pure_axes, flow


def w_nd(N, scale=1.0):
    return 3.6 * scale * (np.maximum(N, 0.5) / 4.5) ** (-0.42)


def w_ns(N, shift=1.0):
    return 1.8 * shift * N / (9.2 - N + 1.5)


def ys_curve(Y, shift=0.0):
    return 0.45 * (Y - shift) ** 1.15 - 0.8


def yd_curve(Y, shift=0.0):
    return 8.4 - 0.72 * (Y - shift)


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

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.8))
    fig.patch.set_alpha(0.0)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")
        ax.grid(True, linestyle="--", linewidth=0.7, color=t["grid"], alpha=0.6)

    # Panel (a): (N, w)
    N = np.linspace(1.0, 8.2, 260)
    ax1.plot(N, w_nd(N, 1.0), color=ROLES["c1"], lw=2.3, ls="--")
    ax1.plot(N, w_nd(N, 0.72), color=ROLES["c1"], lw=2.5)
    ax1.plot(N, w_ns(N, 1.0), color=ROLES["budget"], lw=2.3, ls="--")
    ax1.plot(N, w_ns(N, 0.72), color=ROLES["budget"], lw=2.5)

    i1 = int(np.argmin(np.abs(w_nd(N, 1.0) - w_ns(N, 1.0))))
    i2 = int(np.argmin(np.abs(w_nd(N, 0.72) - w_ns(N, 0.72))))
    n1, w1 = N[i1], w_nd(N[i1], 1.0)
    n2, w2 = N[i2], w_nd(N[i2], 0.72)

    ax1.plot(n1, w1, "o", ms=6.5, color=t["muted"], zorder=5)
    ax1.plot(n2, w2, "o", ms=7.5, color=accent(theme), zorder=6)
    ax1.plot([n1, n1], [0, w1], color=t["muted"], lw=1.0, ls=(0, (3, 3)))
    ax1.plot([n2, n2], [0, w2], color=accent(theme), lw=1.0, ls=(0, (3, 3)))

    end_label(ax1, 8.35, w_nd(8.2, 1.0), "Nd1", ROLES["c1"], ha="left", fontsize=10)
    end_label(ax1, 8.35, w_nd(8.2, 0.72), "Nd2", ROLES["c1"], ha="left", fontsize=10)
    end_label(ax1, 8.35, w_ns(8.2, 1.0), "Ns1", ROLES["budget"], ha="left", fontsize=10)
    end_label(ax1, 8.35, w_ns(8.2, 0.72), "Ns2", ROLES["budget"], ha="left", fontsize=10)

    flow(ax1, (2.2, w_nd(2.2, 0.72) + 0.15), (2.2, w_nd(2.2, 1.0) - 0.15), ROLES["c1"], lw=1.8)
    flow(ax1, (6.5, w_ns(6.5, 0.72) + 0.12), (6.5, w_ns(6.5, 1.0) - 0.12), ROLES["budget"], lw=1.8)

    ax1.set_xlim(0, 9.8)
    ax1.set_ylim(0, 7.6)
    pure_axes(ax1, [n2, n1], ["N2*", "N1*"], [0], ["0"], xlabel="N", ylabel="w")
    ax1.set_title("(a) Mercado laboral: choque de K y fricción", fontsize=11, pad=10)
    label(ax1, n1, w1 + 1.45, "E1", t["muted"], theme, ha="center", fontsize=10)
    label(ax1, n2 - 0.55, w2 - 1.1, "E2", accent(theme), theme, ha="right", fontsize=10.5)

    # Panel (b): (Y, r)
    Y1 = np.linspace(1.5, 8.5, 250)
    Y2 = np.linspace(1.0, 8.5, 250)
    ax2.plot(Y1, ys_curve(Y1, 0.0), color=ROLES["budget"], lw=2.3, ls="--")
    ax2.plot(Y2, ys_curve(Y2, -1.1), color=ROLES["budget"], lw=2.5)
    ax2.plot(Y1, yd_curve(Y1, 0.0), color=ROLES["c1"], lw=2.3, ls="--")
    ax2.plot(Y2[:220], yd_curve(Y2[:220], -2.0), color=ROLES["c1"], lw=2.5)

    y_grid = np.linspace(1.5, 8.0, 300)
    j1 = int(np.argmin(np.abs(ys_curve(y_grid, 0.0) - yd_curve(y_grid, 0.0))))
    j2 = int(np.argmin(np.abs(ys_curve(y_grid, -1.1) - yd_curve(y_grid, -2.0))))
    yx1, rx1 = y_grid[j1], ys_curve(y_grid[j1], 0.0)
    yx2, rx2 = y_grid[j2], ys_curve(y_grid[j2], -1.1)

    ax2.plot(yx1, rx1, "o", ms=6.5, color=t["muted"], zorder=5)
    ax2.plot(yx2, rx2, "o", ms=7.5, color=accent(theme), zorder=6)
    ax2.plot([yx1, yx1], [0, rx1], color=t["muted"], lw=1.0, ls=(0, (3, 3)))
    ax2.plot([yx2, yx2], [0, rx2], color=accent(theme), lw=1.0, ls=(0, (3, 3)))

    end_label(ax2, 8.65, ys_curve(8.5, 0.0), "Ys1", ROLES["budget"], ha="left", fontsize=10)
    end_label(ax2, 8.65, ys_curve(8.5, -1.1), "Ys2", ROLES["budget"], ha="left", fontsize=10)
    end_label(ax2, 8.65, yd_curve(8.5, 0.0), "Yd1", ROLES["c1"], ha="left", fontsize=10)
    end_label(ax2, Y2[219] + 0.15, yd_curve(Y2[219], -2.0), "Yd2", ROLES["c1"], ha="left", fontsize=10)

    flow(ax2, (2.2, yd_curve(2.2, -2.0) - 0.15), (3.4, yd_curve(3.4, 0.0) - 0.15), ROLES["c1"], lw=1.8)

    ax2.set_xlim(0, 10.2)
    ax2.set_ylim(0, 8.2)
    pure_axes(ax2, [yx2, yx1], ["Y2*", "Y1*"], [rx2, rx1], ["r2*", "r1*"], xlabel="Y", ylabel="r")
    ax2.set_title("(b) Mercado de bienes: caída severa de Y*", fontsize=11, pad=10)
    label(ax2, yx1, rx1 + 1.45, "E1", t["muted"], theme, ha="center", fontsize=10)
    label(ax2, yx2 - 0.55, rx2 - 1.15, "E2", accent(theme), theme, ha="right", fontsize=10.5)

    fig.tight_layout()
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/williamson-colateral-k", theme=th, outdir=OUTDIR_MD)
