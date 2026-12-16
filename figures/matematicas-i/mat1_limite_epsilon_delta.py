"""Definicion formal epsilon-delta de limite (Matematicas I, Clase 07)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label, span


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.8))
    t = THEMES[theme]

    # f(x) = 1.5*(x - 2) + 3, a = 2, L = 3, eps = 0.75 => delta = 0.5
    x = np.linspace(0.4, 3.6, 150)
    y = 1.5 * (x - 2.0) + 3.0

    span(ax, 1.5, 2.5, theme, "save")
    ax.axhspan(2.25, 3.75, color=THEMES[theme]["grid"], alpha=0.35, zorder=0)

    ax.plot(x, y, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot([0.4, 3.6], [2.25, 2.25], color=ROLES["alt"], lw=1.6, ls="--", zorder=3)
    ax.plot([0.4, 3.6], [3.75, 3.75], color=ROLES["alt"], lw=1.6, ls="--", zorder=3)
    ax.plot([1.5, 1.5], [0.0, 3.75], color=ROLES["c2"], lw=1.6, ls="--", zorder=3)
    ax.plot([2.5, 2.5], [0.0, 3.75], color=ROLES["c2"], lw=1.6, ls="--", zorder=3)

    ax.plot(2.0, 3.0, "o", ms=9, mfc=("#f9f7f0" if theme == "light" else "#0b1218"), mec=accent(theme), mew=2.4, zorder=6)

    label(ax, 0.75, 4.05, "L + eps", ROLES["alt"], theme, ha="center", fontsize=9.8)
    label(ax, 0.75, 1.95, "L - eps", ROLES["alt"], theme, ha="center", fontsize=9.8)
    label(ax, 2.0, 4.65, "Entorno (a - d, a + d)", ROLES["c2"], theme, ha="center", fontsize=10.0)
    label(ax, 2.75, 3.15, "(a, L)", accent(theme), theme, ha="left", fontsize=10.0)

    ax.set_xlim(0.4, 3.6)
    ax.set_ylim(0.5, 5.2)
    pure_axes(ax, [2.0], ["a"], [2.25, 3.0, 3.75], ["L - eps", "L", "L + eps"],
              xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/limite-epsilon-delta", theme=th, outdir="public/assets/figures")
