"""Punto de Silla en Juego Bilateral de Suma Cero (Maximin v1 = Minimax v2 = 1)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))
    t = THEMES[theme]

    x_rows = np.array([1.2, 2.5, 3.8])
    row_mins = np.array([1.0, -3.0, 0.0])
    row_maxs = np.array([2.0, 0.0, 4.0])

    for x, rmin, rmax in zip(x_rows, row_mins, row_maxs):
        ax.plot([x, x], [rmin, rmax], color=ROLES["c1"], lw=2.8, zorder=3)
        ax.plot(x, rmin, "o", ms=8, color=ROLES["c1"], zorder=5)
        ax.plot(x, rmax, "s", ms=7, color=t["muted"], zorder=4)

    ax.plot([0.5, 7.6], [1.0, 1.0], color=accent(theme), lw=2.0, ls="--", zorder=2)
    ax.plot(1.2, 1.0, "o", ms=12, color=accent(theme), zorder=6)

    x_cols = np.array([5.8, 7.0])
    col_maxs = np.array([4.0, 1.0])
    col_mins = np.array([0.0, -3.0])
    for x, cmin, cmax in zip(x_cols, col_mins, col_maxs):
        ax.plot([x, x], [cmin, cmax], color=ROLES["c2"], lw=2.8, zorder=3)
        ax.plot(x, cmax, "o", ms=8, color=ROLES["c2"], zorder=5)
        ax.plot(x, cmin, "s", ms=7, color=t["muted"], zorder=4)

    ax.plot(7.0, 1.0, "o", ms=12, color=accent(theme), zorder=6)

    ax.plot([4.8, 4.8], [-3.8, 1.0], color=t["grid"], lw=1.2, ls=":", zorder=1)
    ax.plot([4.8, 4.8], [3.10, 4.4], color=t["grid"], lw=1.2, ls=":", zorder=1)

    label(ax, 2.5, 5.15, "Jugador 1: Maximin v1 = 1", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, 6.4, 5.15, "Jugador 2: Minimax v2 = 1", ROLES["c2"], theme, ha="center", fontsize=10.5)
    label(ax, 4.8, 2.15, "Punto de Silla\nv* = 1", accent(theme), theme, ha="center", fontsize=10.5)

    label(ax, 1.2, 2.48, "D: 2", t["muted"], theme, ha="center", fontsize=9.5)
    label(ax, 1.2, 0.35, "E: 1 (min)", accent(theme), theme, ha="center", fontsize=9.5)
    label(ax, 2.5, -3.55, "E: -3 (min)", ROLES["c1"], theme, ha="center", fontsize=9.5)
    label(ax, 3.8, -0.55, "E: 0 (min)", ROLES["c1"], theme, ha="center", fontsize=9.5)

    label(ax, 5.8, 4.45, "C: 4 (max)", ROLES["c2"], theme, ha="center", fontsize=9.5)
    label(ax, 7.0, 1.48, "A: 1 (max)", accent(theme), theme, ha="center", fontsize=9.5)

    ax.set_xlim(0.3, 7.9)
    ax.set_ylim(-4.2, 5.7)
    pure_axes(
        ax,
        [1.2, 2.5, 3.8, 5.8, 7.0], ["Fila A", "Fila B", "Fila C", "Col D", "Col E"],
        [-3.0, 0.0, 1.0, 4.0], ["-3", "0", "1", "4"],
        xlabel="Estrategias de cada jugador",
        ylabel="Pago de 1 (a_jk)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/punto-silla-suma-cero", theme=th, outdir="public/assets/figures")
