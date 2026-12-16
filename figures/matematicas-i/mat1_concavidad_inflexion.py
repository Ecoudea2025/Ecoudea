"""Concavidad hacia abajo (f'' < 0) vs arriba (f'' > 0) y punto de inflexion (Matematicas I, Clase 09)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, label, span


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.6))

    # f(x) = (x - 2)^3 - 1.5*(x - 2) + 3 => f''(x) = 6*(x - 2) => inflexion en (2, 3)
    x = np.linspace(0.2, 3.8, 200)
    y = (x - 2.0) ** 3 - 1.5 * (x - 2.0) + 3.0

    span(ax, 0.2, 2.0, theme, "loss")
    span(ax, 2.0, 3.8, theme, "save")

    ax.plot(x, y, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot(2.0, 3.0, "o", ms=10, color=accent(theme), zorder=6)

    label(ax, 1.1, 4.8, "Concava abajo\nf''(x) < 0", ROLES["alt"], theme, ha="center", fontsize=9.8)
    label(ax, 2.9, 1.2, "Concava arriba\nf''(x) > 0", ROLES["budget"], theme, ha="center", fontsize=9.8)
    label(ax, 2.18, 3.35, "Inflexion (c, f(c))", accent(theme), theme, ha="left", fontsize=10.0)

    ax.set_xlim(0.2, 3.8)
    ax.set_ylim(0.2, 5.8)
    pure_axes(ax, [2.0], ["c"], [3.0], ["f(c)"], xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/concavidad-inflexion", theme=th, outdir="public/assets/figures")
