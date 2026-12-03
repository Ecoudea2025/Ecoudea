"""Dividir un pastel: frontera eficiente g(x, y) = 1 y conjunto de Equilibrios de Nash (Practica 01)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, TINTS, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.0, 4.8))
    t = THEMES[theme]
    tints = TINTS[theme]

    # Frontera convexa g(x, y) <= 1 (ejemplo cuadratico suave: (x/8)^2 + (y/8)^2 <= 1, x,y >= 0)
    x = np.linspace(0.0, 8.0, 300)
    y_front = np.sqrt(np.maximum(0.0, 64.0 - x ** 2))

    # Punto status quo (x0, y0) = (2.0, 2.0)
    x0, y0 = 2.0, 2.0
    x_ef = np.linspace(x0, np.sqrt(64.0 - y0 ** 2), 200)
    y_ef = np.sqrt(np.maximum(0.0, 64.0 - x_ef ** 2))

    # Zona factible (g <= 1) con tinta solida
    ax.fill_between(x, 0.0, y_front, color=tints["save"], zorder=1)
    ax.plot(x, y_front, color=t["muted"], lw=2.0, ls="--", zorder=2)

    # Arco eficiente de Pareto / Equilibrios de Nash desde (x0, y0)
    ax.plot(x_ef, y_ef, color=accent(theme), lw=3.6, zorder=4)

    # Status quo
    ax.plot([x0, x0], [y0, np.sqrt(64.0 - x0 ** 2)], color=ROLES["c1"], lw=1.4, ls=":", zorder=3)
    ax.plot([x0, np.sqrt(64.0 - y0 ** 2)], [y0, y0], color=ROLES["c2"], lw=1.4, ls=":", zorder=3)
    ax.plot(x0, y0, "o", ms=9, color=ROLES["c1"], zorder=6)

    # Un equilibrio tipico sobre la frontera
    xe = 3.8
    ye = np.sqrt(64.0 - xe ** 2)
    ax.plot(xe, ye, "o", ms=10, color=accent(theme), zorder=6)

    label(ax, x0 - 0.15, y0 - 0.55, "(x0, y0) status quo", ROLES["c1"], theme, ha="center", fontsize=10.0)
    label(ax, xe + 0.35, ye + 0.45, "Frontera EN: g(x*, y*) = 1", accent(theme), theme, ha="left", fontsize=10.2)
    label(ax, 3.6, 3.8, "Acuerdos factibles\ng(x, y) <= 1", ROLES["budget"], theme, ha="center", fontsize=9.8)
    label(ax, 8.0, 5.8, "Infactible (g > 1)\ncae a (x0, y0)", t["muted"], theme, ha="center", fontsize=9.8)

    ax.set_xlim(0.0, 9.6)
    ax.set_ylim(0.0, 9.2)
    pure_axes(
        ax,
        [x0, 8.0], ["x0", "x_max"],
        [y0, 8.0], ["y0", "y_max"],
        xlabel="Demanda de Jugador 1 (x)",
        ylabel="Demanda de Jugador 2 (y)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica1-pastel-frontera", theme=th, outdir="public/assets/figures")
