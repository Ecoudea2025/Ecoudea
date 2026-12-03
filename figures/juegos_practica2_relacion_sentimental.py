"""Mejores respuestas en esfuerzo en una relacion sentimental (Practica 02, Ejercicio 8)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.8))

    # Normalizacion analitica: sea c = 2.
    # e1(e2) = (c + e2)/2 = 1 + 0.5*e2  <=> e2 = 2*e1 - 2
    # e2(e1) = (c + e1)/2 = 1 + 0.5*e1
    # Equilibrio de Nash: e1* = e2* = c = 2.0.
    c = 2.0
    e1_r1 = np.linspace(1.0, 3.6, 200)
    e2_r1 = 2.0 * e1_r1 - c

    e1_r2 = np.linspace(0.0, 4.6, 200)
    e2_r2 = 0.5 * (c + e1_r2)

    ax.plot(e1_r1, e2_r1, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(e1_r2, e2_r2, color=ROLES["c2"], lw=2.6, zorder=3)

    ax.plot(c, c, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, c, c, theme)

    label(ax, 3.1, 4.75, "e1(e2) = (c + e2)/2", ROLES["c1"], theme, ha="right", fontsize=10.2)
    label(ax, 3.9, 2.35, "e2(e1) = (c + e1)/2", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, c + 0.25, c - 0.35, "Equilibrio (c, c)", accent(theme), theme, ha="left", fontsize=10.5)

    ax.set_xlim(0.0, 5.0)
    ax.set_ylim(0.0, 5.2)
    pure_axes(
        ax,
        [1.0, c], ["c/2", "c"],
        [1.0, c], ["c/2", "c"],
        xlabel="Esfuerzo de persona 1 (e1)",
        ylabel="Esfuerzo de persona 2 (e2)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica2-relacion-sentimental", theme=th, outdir="public/assets/figures")
