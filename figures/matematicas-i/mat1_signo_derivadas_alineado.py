"""Signos de f'(x) y f''(x) alineados bajo la curva f(x) = x^3 - 3x^2 - 9x + 2 (Matematicas I, Clase 09)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_grid, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 2, 1, figsize=(7.8, 6.4), sharex=True)
    fig.subplots_adjust(hspace=0.16)

    x = np.linspace(-2.4, 4.4, 240)
    f = x ** 3 - 3.0 * x ** 2 - 9.0 * x + 2.0
    fp = 3.0 * x ** 2 - 6.0 * x - 9.0
    fpp = 6.0 * x - 6.0

    # Panel superior: f(x)
    ax1.plot(x, f, color=ROLES["c1"], lw=2.8, zorder=4)
    ax1.plot([-1.0, -1.0], [-36, 7.0], color=t["muted"], lw=1.2, ls=":", zorder=1)
    ax1.plot([1.0, 1.0], [-36, -9.0], color=t["muted"], lw=1.2, ls=":", zorder=1)
    ax1.plot([3.0, 3.0], [-25.0, 15.0], color=t["muted"], lw=1.2, ls=":", zorder=1)
    for xv in (-1.0, 1.0, 3.0):
        ax2.plot([xv, xv], [-20, 28], color=t["muted"], lw=1.2, ls=":", zorder=1)

    ax1.plot(-1.0, 7.0, "o", ms=9, color=accent(theme), zorder=6)
    ax1.plot(1.0, -9.0, "o", ms=9, color=ROLES["alt"], zorder=6)
    ax1.plot(3.0, -25.0, "o", ms=9, color=accent(theme), zorder=6)

    label(ax1, -1.0, 12.6, "Max (-1, 7)", accent(theme), theme, ha="center", fontsize=9.6)
    label(ax1, 1.35, -7.2, "Inflexion (1, -9)", ROLES["alt"], theme, ha="left", fontsize=9.4)
    label(ax1, 3.0, -31.5, "Min (3, -25)", accent(theme), theme, ha="center", fontsize=9.6)
    ax1.set_ylim(-36, 17)
    pure_axes(ax1, [], [], [-25, -9, 7], ["-25", "-9", "7"], ylabel="f(x)")

    # Panel inferior: f'(x) y f''(x)
    ax2.plot([-2.4, 4.4], [0.0, 0.0], color=t["muted"], lw=1.3, ls="--", zorder=2)
    ax2.plot(x, fp, color=ROLES["c2"], lw=2.5, zorder=4)
    ax2.plot(x, fpp, color=ROLES["alt"], lw=2.2, ls="--", zorder=3)
    ax2.plot(-1.0, 0.0, "o", ms=7, color=ROLES["c2"], zorder=6)
    ax2.plot(3.0, 0.0, "o", ms=7, color=ROLES["c2"], zorder=6)
    ax2.plot(1.0, 0.0, "o", ms=7, color=ROLES["alt"], zorder=6)

    label(ax2, -1.85, 22.0, "f'(x) > 0", ROLES["c2"], theme, ha="center", fontsize=9.5)
    label(ax2, 2.0, -15.5, "f'(x) < 0", ROLES["c2"], theme, ha="center", fontsize=9.5)
    label(ax2, 2.05, 16.5, "f''(x) = 6x - 6", ROLES["alt"], theme, ha="center", fontsize=9.5)
    ax2.set_xlim(-2.5, 4.5)
    ax2.set_ylim(-20, 28)
    pure_axes(ax2, [-1, 1, 3], ["-1", "1", "3"], [-12, 0, 15], ["-12", "0", "15"], xlabel="x", ylabel="f'(x), f''(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/signo-derivadas-alineado", theme=th, outdir="public/assets/figures")
