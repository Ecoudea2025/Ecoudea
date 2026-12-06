"""Funciones trigonometricas sen(x), cos(x) y tan(x) con asintotas (Matematicas I, Clase 06)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import THEMES, ROLES, accent, pure_axes, label, save


def draw(theme):
    t = THEMES[theme]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.3), facecolor="none")
    fig.subplots_adjust(wspace=0.25)
    for ax in (ax1, ax2):
        ax.set_facecolor("none")

    x = np.linspace(-np.pi, 2 * np.pi, 300)
    ax1.plot(x, np.sin(x), color=ROLES["c1"], lw=2.6, zorder=3)
    ax1.plot(x, np.cos(x), color=ROLES["c2"], lw=2.4, ls="--", zorder=3)
    label(ax1, 2.1, 1.32, "sen(x)", ROLES["c1"], theme, ha="center", fontsize=10.0)
    label(ax1, 0.0, -1.28, "cos(x)", ROLES["c2"], theme, ha="center", fontsize=10.0)
    ax1.set_xlim(-np.pi - 0.2, 2 * np.pi + 0.2)
    ax1.set_ylim(-1.55, 1.6)
    pure_axes(ax1, [-np.pi, 0, np.pi, 2 * np.pi], ["-pi", "0", "pi", "2pi"],
              [-1, 0, 1], ["-1", "0", "1"], xlabel="x", ylabel="y")

    # tan(x) en (-pi/2, pi/2) y (pi/2, 3pi/2)
    for lo, hi in [(-1.35, 1.35), (np.pi - 1.35, np.pi + 1.35)]:
        xt = np.linspace(lo, hi, 150)
        ax2.plot(xt, np.tan(xt), color=accent(theme), lw=2.5, zorder=3)
    for av in [-np.pi / 2, np.pi / 2, 1.5 * np.pi]:
        ax2.plot([av, av], [-4.2, 4.2], color=ROLES["alt"], lw=1.6, ls="--", zorder=2)

    label(ax2, 0.0, 2.8, "tan(x)", accent(theme), theme, ha="center", fontsize=10.2)
    ax2.set_xlim(-2.1, 5.2)
    ax2.set_ylim(-4.2, 4.2)
    pure_axes(ax2, [0, np.pi], ["0", "pi"],
              [-2, 0, 2], ["-2", "0", "2"], xlabel="x", ylabel="tan(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/trigonometricas", theme=th, outdir="public/assets/figures")
