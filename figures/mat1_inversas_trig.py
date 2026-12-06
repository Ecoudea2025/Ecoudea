"""Funciones trigonometricas inversas arcsen(x) y arctan(x) (Matematicas I, Clase 06)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, accent, pure_axes, label, save


def draw(theme):
    t = THEMES[theme]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.4), facecolor="none")
    fig.subplots_adjust(wspace=0.28)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")

    # Panel 1: sen(x) en [-pi/2, pi/2] vs arcsen(x) en [-1, 1], simetria y = x
    xs = np.linspace(-np.pi / 2, np.pi / 2, 150)
    xa = np.linspace(-1.0, 1.0, 150)
    ax1.plot([-1.7, 1.7], [-1.7, 1.7], color=t["muted"], lw=1.4, ls=":", zorder=1)
    ax1.plot(xs, np.sin(xs), color=ROLES["c1"], lw=2.5, zorder=3)
    ax1.plot(xa, np.arcsin(xa), color=ROLES["c2"], lw=2.5, zorder=3)
    label(ax1, 1.3, 0.65, "sen(x)", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax1, -0.75, 1.15, "arcsen(x)", ROLES["c2"], theme, ha="center", fontsize=9.8)
    ax1.set_aspect("equal")
    ax1.set_xlim(-1.85, 1.85)
    ax1.set_ylim(-1.85, 1.85)
    pure_axes(ax1, [-1, 0, 1], ["-1", "0", "1"], [-np.pi / 2, 0, np.pi / 2], ["-pi/2", "0", "pi/2"], xlabel="x", ylabel="y")

    # Panel 2: arctan(x) con asintotas horizontales y = +-pi/2
    xt = np.linspace(-5.5, 5.5, 250)
    ax2.plot(xt, np.arctan(xt), color=accent(theme), lw=2.6, zorder=3)
    ax2.plot([-5.8, 5.8], [np.pi / 2, np.pi / 2], color=ROLES["alt"], lw=1.6, ls="--", zorder=2)
    ax2.plot([-5.8, 5.8], [-np.pi / 2, -np.pi / 2], color=ROLES["alt"], lw=1.6, ls="--", zorder=2)
    label(ax2, 3.2, 0.65, "arctan(x)", accent(theme), theme, ha="center", fontsize=10.2)
    label(ax2, -3.5, 1.85, "y = pi/2", ROLES["alt"], theme, ha="center", fontsize=9.5)
    label(ax2, 3.5, -1.85, "y = -pi/2", ROLES["alt"], theme, ha="center", fontsize=9.5)
    ax2.set_xlim(-5.8, 5.8)
    ax2.set_ylim(-2.2, 2.2)
    pure_axes(ax2, [-4, 0, 4], ["-4", "0", "4"], [-np.pi / 2, 0, np.pi / 2], ["-pi/2", "0", "pi/2"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/inversas-trig", theme=th, outdir="public/assets/figures")
