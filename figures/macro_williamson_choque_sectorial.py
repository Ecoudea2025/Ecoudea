"""Problema 14 (Williamson Cap. 11): Choque sectorial combinado con gasto publico."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, OUTDIR_MD, accent, save, label, end_label, pure_axes, flow


def w_nd(N, scale=1.0):
    return 3.5 * scale * (np.maximum(N, 0.5) / 4.5) ** (-0.42)


def w_ns(N, shift=1.0):
    return 1.9 * shift * N / (9.2 - N + 1.5)


def ys_curve(Y, shift=0.0):
    return 0.45 * (Y - shift) ** 1.15 - 0.8


def yd_curve(Y, shift=0.0):
    return 8.2 - 0.70 * (Y - shift)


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
    ax1.plot(N, w_nd(N, 1.0), color=ROLES["c1"], lw=2.1, ls="--")
    ax1.plot(N, w_nd(N, 0.74), color=ROLES["c1"], lw=2.5)
    ax1.plot(N, w_ns(N, 1.0), color=ROLES["budget"], lw=2.1, ls="--")
    ax1.plot(N, w_ns(N, 1.45), color=ROLES["alt"], lw=2.2, ls=":")
    ax1.plot(N, w_ns(N, 1.18), color=ROLES["budget"], lw=2.5)

    i1 = int(np.argmin(np.abs(w_nd(N, 1.0) - w_ns(N, 1.0))))
    i2 = int(np.argmin(np.abs(w_nd(N, 0.74) - w_ns(N, 1.45))))
    i3 = int(np.argmin(np.abs(w_nd(N, 0.74) - w_ns(N, 1.18))))
    n1, w1 = N[i1], w_nd(N[i1], 1.0)
    n2, w2 = N[i2], w_nd(N[i2], 0.74)
    n3, w3 = N[i3], w_nd(N[i3], 0.74)

    ax1.plot(n1, w1, "o", ms=6.0, color=t["muted"], zorder=5)
    ax1.plot(n2, w2, "o", ms=6.0, color=ROLES["alt"], zorder=5)
    ax1.plot(n3, w3, "o", ms=7.5, color=accent(theme), zorder=6)

    end_label(ax1, 8.35, w_nd(8.2, 1.0), "Nd1", ROLES["c1"], ha="left", fontsize=9.5)
    end_label(ax1, 8.35, w_nd(8.2, 0.74), "Nd2", ROLES["c1"], ha="left", fontsize=9.5)
    end_label(ax1, 8.35, w_ns(8.2, 1.45), "Ns2", ROLES["alt"], ha="left", fontsize=9.5)
    end_label(ax1, 8.35, w_ns(8.2, 1.18), "Ns3", ROLES["budget"], ha="left", fontsize=9.5)
    end_label(ax1, 8.35, w_ns(8.2, 1.0) - 0.15, "Ns1", ROLES["budget"], ha="left", fontsize=9.5)

    ax1.set_xlim(0, 9.8)
    ax1.set_ylim(0, 8.0)
    pure_axes(ax1, [n2, n3, n1], ["N2", "N3", "N1"], [0], ["0"], xlabel="N", ylabel="w")
    ax1.set_title("(a) Mercado laboral: desajuste + ΔG > 0", fontsize=11, pad=10)
    label(ax1, n1 + 0.95, w1 - 1.15, "E1", t["muted"], theme, ha="left", fontsize=9.5)
    label(ax1, n2, w2 + 1.25, "E2", ROLES["alt"], theme, ha="center", fontsize=9.5)
    label(ax1, n3 + 0.65, w3 - 0.95, "E3", accent(theme), theme, ha="left", fontsize=10.5)

    # Panel (b): (Y, r)
    Y = np.linspace(1.2, 8.4, 260)
    ax2.plot(Y, ys_curve(Y, 0.0), color=ROLES["budget"], lw=2.1, ls="--")
    ax2.plot(Y, ys_curve(Y, -1.9), color=ROLES["alt"], lw=2.2, ls=":")
    ax2.plot(Y, ys_curve(Y, -1.0), color=ROLES["budget"], lw=2.5)
    ax2.plot(Y, yd_curve(Y, 0.0), color=ROLES["c1"], lw=2.1, ls="--")
    ax2.plot(Y, yd_curve(Y, 1.6), color=ROLES["c1"], lw=2.5)

    j1 = int(np.argmin(np.abs(ys_curve(Y, 0.0) - yd_curve(Y, 0.0))))
    j2 = int(np.argmin(np.abs(ys_curve(Y, -1.9) - yd_curve(Y, 0.0))))
    j3 = int(np.argmin(np.abs(ys_curve(Y, -1.0) - yd_curve(Y, 1.6))))
    yx1, rx1 = Y[j1], ys_curve(Y[j1], 0.0)
    yx2, rx2 = Y[j2], ys_curve(Y[j2], -1.9)
    yx3, rx3 = Y[j3], ys_curve(Y[j3], -1.0)

    ax2.plot(yx1, rx1, "o", ms=6.0, color=t["muted"], zorder=5)
    ax2.plot(yx2, rx2, "o", ms=6.0, color=ROLES["alt"], zorder=5)
    ax2.plot(yx3, rx3, "o", ms=7.5, color=accent(theme), zorder=6)

    end_label(ax2, 8.55, ys_curve(8.4, 0.0), "Ys1", ROLES["budget"], ha="left", fontsize=9.5)
    end_label(ax2, 8.55, ys_curve(8.4, -1.0), "Ys3", ROLES["budget"], ha="left", fontsize=9.5)
    end_label(ax2, 8.55, ys_curve(8.4, -1.9), "Ys2", ROLES["alt"], ha="left", fontsize=9.5)
    end_label(ax2, 8.55, yd_curve(8.4, 0.0), "Yd1", ROLES["c1"], ha="left", fontsize=9.5)
    end_label(ax2, 8.55, yd_curve(8.4, 1.6), "Yd2 (+G)", ROLES["c1"], ha="left", fontsize=9.5)

    flow(ax2, (3.2, yd_curve(3.2, 1.6) + 0.15), (2.2, yd_curve(2.2, 0.0) + 0.15), ROLES["c1"], lw=1.8)

    ax2.set_xlim(0, 10.4)
    ax2.set_ylim(0, 9.8)
    pure_axes(ax2, [yx2, yx3, yx1], ["Y2", "Y3", "Y1"], [rx1, rx2, rx3], ["r1*", "r2*", "r3*"], xlabel="Y", ylabel="r")
    ax2.set_title("(b) Mercado de bienes: fuerte alza en r*", fontsize=11, pad=10)
    label(ax2, yx1 + 0.1, rx1 - 1.35, "E1", t["muted"], theme, ha="center", fontsize=9.5)
    label(ax2, yx2 - 0.85, rx2 + 0.2, "E2", ROLES["alt"], theme, ha="right", fontsize=9.5)
    label(ax2, yx3 + 0.15, rx3 + 1.35, "E3", accent(theme), theme, ha="center", fontsize=10.5)

    fig.tight_layout()
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/williamson-choque-sectorial", theme=th, outdir=OUTDIR_MD)
