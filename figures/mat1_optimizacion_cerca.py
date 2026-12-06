"""Optimizacion economica: cerca minima L(x) = 2x + 4500/x con asintota L=2x (Matematicas I, Clase 09)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # L(x) = 2x + 4500/x => x* = 15*sqrt(10) ~ 47.43, L* = 60*sqrt(10) ~ 189.74
    x = np.linspace(12.0, 140.0, 250)
    L = 2.0 * x + 4500.0 / x
    xs = 15.0 * np.sqrt(10.0)
    Ls = 60.0 * np.sqrt(10.0)

    ax.plot(x, L, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot(x, 2.0 * x, color=ROLES["c2"], lw=1.8, ls="--", zorder=2)

    ax.plot(xs, Ls, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, xs, Ls, theme)

    label(ax, 26.0, 355.0, "L(x) = 2x + 4500/x", ROLES["c1"], theme, ha="left", fontsize=10.0)
    label(ax, 110.0, 165.0, "Asintota L = 2x", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax, xs + 12.0, Ls - 125.0, "Minimo (15*sqrt(10), 60*sqrt(10))", accent(theme), theme, ha="left", fontsize=9.8)

    ax.set_xlim(0.0, 145.0)
    ax.set_ylim(0.0, 420.0)
    pure_axes(ax, [xs, 100.0], ["x*", "100"], [Ls, 300.0], ["L*", "300"], xlabel="x (metros)", ylabel="L(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/optimizacion-cerca", theme=th, outdir="public/assets/figures")
