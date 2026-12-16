"""Bertrand con productos diferenciados: mejores respuestas en precios (Practica 02, Ejercicio 9)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.8))

    # Normalizacion analitica: sea a = 2, c = 1 => (a + c)/2 = 1.5, y a + c = 3.0.
    # p1(p2) = (a + c + p2)/2 = 1.5 + 0.5*p2  <=> p2 = 2*p1 - 3.0
    # p2(p1) = (a + c + p1)/2 = 1.5 + 0.5*p1
    # Equilibrio de Nash: p1* = p2* = a + c = 3.0.
    ac = 3.0
    p1_r1 = np.linspace(1.5, 4.4, 200)
    p2_r1 = 2.0 * p1_r1 - ac

    p1_r2 = np.linspace(0.0, 5.4, 200)
    p2_r2 = 0.5 * (ac + p1_r2)

    ax.plot(p1_r1, p2_r1, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(p1_r2, p2_r2, color=ROLES["c2"], lw=2.6, zorder=3)

    # Linea de costo marginal c = 1 (para mostrar p* > c)
    ax.plot([1.0, 1.0], [0.0, 5.5], color=ROLES["budget"], lw=1.5, ls=":", zorder=2)

    ax.plot(ac, ac, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, ac, ac, theme)

    label(ax, 3.85, 5.15, "p1(p2) = (a+c+p2)/2", ROLES["c1"], theme, ha="right", fontsize=10.2)
    label(ax, 4.5, 3.05, "p2(p1) = (a+c+p1)/2", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, ac + 0.25, ac - 0.42, "EN: (a+c, a+c)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, 1.08, 4.8, "p1 = c", ROLES["budget"], theme, ha="left", fontsize=9.5)

    ax.set_xlim(0.0, 5.8)
    ax.set_ylim(0.0, 5.8)
    pure_axes(
        ax,
        [1.0, 1.5, ac], ["c", "(a+c)/2", "a+c"],
        [1.5, ac], ["(a+c)/2", "a+c"],
        xlabel="Precio firma 1 (p1)",
        ylabel="Precio firma 2 (p2)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica2-bertrand-diferenciado", theme=th, outdir="public/assets/figures")
