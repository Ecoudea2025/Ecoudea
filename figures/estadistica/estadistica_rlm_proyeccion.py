"""Geometría de MCO en Regresión Lineal Múltiple: proyección ortogonal de y
sobre el subespacio columna col(X) con e = y - ŷ perpendicular a col(X). Clase 18."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from matplotlib.patches import Polygon
from style import (
    setup_eco, save, ROLES, THEMES, TINTS, OUTDIR_MD,
    accent, label, flow
)


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(6.8, 4.4))
    t = THEMES[theme]
    ax.axis("off")

    # Plano col(X) en perspectiva limpia (tinta sólida, sin alpha)
    plane_pts = np.array([[0.8, 1.0], [7.2, 1.0], [8.8, 3.6], [2.4, 3.6]])
    plane = Polygon(plane_pts, closed=True, facecolor=TINTS[theme]["excl"],
                    edgecolor=t["muted"], lw=1.2, zorder=1)
    ax.add_patch(plane)
    label(ax, 7.8, 3.25, "col(X)", t["muted"], theme, ha="right", fontsize=11.5, italic=True, pad=1.3)

    # Vectores en R^n: origen O, proyección ŷ sobre el plano, vector y arriba
    O = (2.2, 1.7)
    y_hat = (6.0, 2.5)
    y_vec = (6.0, 6.8)

    # Dirección base de x1 y x2 sobre el plano para dar intuición de subespacio
    flow(ax, (4.3, 1.4), O, t["muted"], lw=1.5, dashed=True)
    label(ax, 4.45, 1.25, "x₁", t["muted"], theme, ha="left", fontsize=10.5, pad=1.2)
    flow(ax, (3.2, 3.1), O, t["muted"], lw=1.5, dashed=True)
    label(ax, 2.85, 3.1, "x₂", t["muted"], theme, ha="right", fontsize=10.5, pad=1.2)

    # Vector y (observado), proyección ŷ = X β̂ y residual e = y - ŷ
    flow(ax, y_vec, O, ROLES["c1"], lw=2.6)
    label(ax, 3.75, 4.65, "y", ROLES["c1"], theme, ha="right", fontsize=13, pad=1.4)

    flow(ax, y_hat, O, accent(theme), lw=2.6)
    label(ax, 4.45, 1.92, "ŷ = Xβ̂", accent(theme), theme, ha="left", fontsize=12, pad=1.4)

    flow(ax, y_vec, y_hat, ROLES["c2"], lw=2.4, dashed=True)
    label(ax, 6.35, 4.75, "e = y − ŷ", ROLES["c2"], theme, ha="left", fontsize=12, pad=1.4)

    # Marca de ortogonalidad (90°) entre e y ŷ en col(X)
    dx = (O[0] - y_hat[0]) * 0.12
    dy = (O[1] - y_hat[1]) * 0.12
    ax.plot([y_hat[0] + dx, y_hat[0] + dx, y_hat[0]],
            [y_hat[1] + dy, y_hat[1] + dy + 0.45, y_hat[1] + 0.45],
            color=t["muted"], lw=1.4, zorder=3)

    ax.plot(*O, "o", ms=6.5, color=t["fg"], zorder=5)
    ax.plot(*y_hat, "o", ms=7.5, color=accent(theme), zorder=5)
    ax.plot(*y_vec, "o", ms=7.5, color=ROLES["c1"], zorder=5)

    ax.set_xlim(0.5, 9.2)
    ax.set_ylim(0.6, 7.5)
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "estadistica/rlm-proyeccion-ortogonal", theme=th, outdir=OUTDIR_MD)
