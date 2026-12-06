"""Derivada de la funcion inversa: f(x)=x^2+1 y f^-1(x)=sqrt(x-1) con pendientes 4 y 1/4 (Matematicas I, Clase 08)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(6.8, 5.2))
    t = THEMES[theme]

    xf = np.linspace(0.0, 2.45, 150)
    xi = np.linspace(1.0, 6.2, 150)

    ax.plot([0.0, 6.2], [0.0, 6.2], color=t["muted"], lw=1.4, ls=":", zorder=1)
    ax.plot(xf, xf ** 2 + 1.0, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(xi, np.sqrt(xi - 1.0), color=ROLES["c2"], lw=2.6, zorder=3)

    # Tangente en (2, 5) con m = 4
    xt1 = np.linspace(1.55, 2.35, 50)
    ax.plot(xt1, 5.0 + 4.0 * (xt1 - 2.0), color=accent(theme), lw=2.0, ls="--", zorder=4)
    # Tangente en (5, 2) con m = 1/4
    xt2 = np.linspace(3.5, 6.1, 50)
    ax.plot(xt2, 2.0 + 0.25 * (xt2 - 5.0), color=accent(theme), lw=2.0, ls="--", zorder=4)

    ax.plot(2.0, 5.0, "o", ms=9, color=ROLES["c1"], zorder=6)
    ax.plot(5.0, 2.0, "o", ms=9, color=ROLES["c2"], zorder=6)

    label(ax, 1.35, 5.55, "(2, 5), m = 4", ROLES["c1"], theme, ha="right", fontsize=9.8)
    label(ax, 4.9, 1.35, "(5, 2), m = 1/4", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax, 5.8, 5.15, "y = x", t["muted"], theme, ha="center", fontsize=9.5)

    ax.set_aspect("equal")
    ax.set_xlim(-0.2, 6.4)
    ax.set_ylim(-0.2, 6.4)
    pure_axes(ax, [1, 2, 5], ["1", "2", "5"], [1, 2, 5], ["1", "2", "5"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/inversa-pendientes", theme=th, outdir="public/assets/figures")
