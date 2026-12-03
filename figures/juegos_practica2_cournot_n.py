"""Convergencia del Oligopolio de Cournot con N firmas hacia competencia perfecta (Practica 02)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label, end_label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # Parametros: a = 10, c = 2, b = 1 => a - c = 8.
    # P*(N) = (a + N*c)/(N + 1) = 2 + 8/(N + 1)
    # Q*(N) = (N/(N + 1))*(a - c)/b = 8*N/(N + 1)
    N = np.arange(1, 21)
    P_N = 2.0 + 8.0 / (N + 1.0)
    Q_N = 8.0 * N / (N + 1.0)

    ax.plot(N, P_N, "o-", ms=5.5, color=ROLES["c1"], lw=2.4, zorder=4)
    ax.plot(N, Q_N, "s-", ms=5.0, color=ROLES["c2"], lw=2.4, zorder=4)

    # Asintotas en competencia perfecta (N -> inf)
    ax.plot([1, 20.5], [2.0, 2.0], color=ROLES["budget"], lw=1.8, ls="--", zorder=2)
    ax.plot([1, 20.5], [8.0, 8.0], color=ROLES["c2"], lw=1.6, ls=":", zorder=2)

    # Puntos destacados: Monopolio (N=1) y Duopolio (N=2)
    ax.plot(1, 6.0, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot(2, 2.0 + 8.0 / 3.0, "o", ms=9, color=accent(theme), zorder=6)

    label(ax, 1.1, 8.55, "Monopolio (N=1): P = (a+c)/2", accent(theme), theme, ha="left", fontsize=9.8)
    label(ax, 2.35, 5.15, "Cournot (N=2): P = (a+2c)/3", accent(theme), theme, ha="left", fontsize=9.8)
    end_label(ax, 20.3, 2.45, "Precio P*(N) -> c", ROLES["c1"], ha="left", fontsize=10.0)
    end_label(ax, 20.3, 7.62, "Cantidad Q*(N) -> (a-c)/b", ROLES["c2"], ha="left", fontsize=10.0)
    label(ax, 12.0, 1.45, "Costo marginal c (Competencia Perfecta)", ROLES["budget"], theme, ha="center", fontsize=9.6)

    ax.set_xlim(0.4, 25.8)
    ax.set_ylim(0.8, 9.2)
    pure_axes(
        ax,
        [1, 2, 5, 10, 15, 20], ["1", "2", "5", "10", "15", "20"],
        [2.0, 4.0, 6.0, 8.0], ["c", "4", "6", "(a-c)/b"],
        xlabel="Numero de empresas (N)",
        ylabel="Precio P*(N) y Cantidad Q*(N)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica2-cournot-n", theme=th, outdir="public/assets/figures")
