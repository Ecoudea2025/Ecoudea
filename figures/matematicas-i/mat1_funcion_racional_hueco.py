"""Funcion racional f(x) = (x^2 - 2x - 3)/(x^2 - 1) con asintota y hueco en (-1, 2) (Matematicas I, Clase 05)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))
    t = THEMES[theme]

    # f(x) = (x - 3)(x + 1)/((x - 1)(x + 1)) = (x - 3)/(x - 1) para x != -1, 1.
    # AV: x = 1; AH: y = 1; Hueco: (-1, (-1-3)/(-1-1)) = (-1, 2); Cortes: (0, 3), (3, 0).
    xl = np.linspace(-4.0, 0.72, 200)
    xr = np.linspace(1.28, 6.0, 200)
    ax.plot(xl, (xl - 3.0) / (xl - 1.0), color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(xr, (xr - 3.0) / (xr - 1.0), color=ROLES["c1"], lw=2.6, zorder=3)

    ax.plot([1.0, 1.0], [-5.2, 6.2], color=ROLES["alt"], lw=1.8, ls="--", zorder=2)
    ax.plot([-4.2, 6.2], [1.0, 1.0], color=ROLES["c2"], lw=1.8, ls="--", zorder=2)

    ax.plot(0.0, 3.0, "o", ms=8, color=ROLES["c1"], zorder=5)
    ax.plot(3.0, 0.0, "o", ms=8, color=ROLES["c1"], zorder=5)
    ax.plot(-1.0, 2.0, "o", ms=9, mfc=("#f9f7f0" if theme == "light" else "#0b1218"), mec=accent(theme), mew=2.4, zorder=6)

    label(ax, -1.25, 2.55, "Hueco (-1, 2)", accent(theme), theme, ha="right", fontsize=9.8)
    label(ax, 1.15, 5.2, "AV: x = 1", ROLES["alt"], theme, ha="left", fontsize=9.8)
    label(ax, 4.8, 1.45, "AH: y = 1", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax, -0.25, 3.55, "(0, 3)", ROLES["c1"], theme, ha="right", fontsize=9.5)
    label(ax, 3.2, -0.65, "(3, 0)", ROLES["c1"], theme, ha="left", fontsize=9.5)

    ax.set_xlim(-4.2, 6.2)
    ax.set_ylim(-5.2, 6.2)
    pure_axes(ax, [-3, -1, 0, 1, 3, 5], ["-3", "-1", "0", "1", "3", "5"],
              [-4, 0, 1, 3, 5], ["-4", "0", "1", "3", "5"], xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/funcion-racional-hueco", theme=th, outdir="public/assets/figures")
