"""Dilema del Prisionero con informacion incompleta: umbral critico p* = 1/2 (Practica 03, Ejercicio 2)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label, span


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.6))

    # Pagos esperados del Jugador 1 cuando Jugador 2 juega (N si normal, C si cooperativo):
    # E[u1(C)] = 0*p + 4*(1 - p) = 4 - 4p
    # E[u1(N)] = 1*p + 3*(1 - p) = 3 - 2p
    # Cruce exacto: 4 - 4p = 3 - 2p => 2p = 1 => p* = 1/2 = 0.5, con pago esperado = 2.0.
    p = np.linspace(0.0, 1.0, 200)
    uC = 4.0 - 4.0 * p
    uN = 3.0 - 2.0 * p

    span(ax, 0.0, 0.5, theme, "save")
    span(ax, 0.5, 1.0, theme, "debt")

    ax.plot(p, uC, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(p, uN, color=ROLES["c2"], lw=2.6, zorder=3)

    ax.plot([0.5, 0.5], [0.0, 2.0], color=accent(theme), lw=1.8, ls="--", zorder=4)
    ax.plot(0.5, 2.0, "o", ms=10, color=accent(theme), zorder=6)

    label(ax, 0.14, 3.65, "E[u1(C)] = 4 - 4p", ROLES["c1"], theme, ha="left", fontsize=10.2)
    label(ax, 0.88, 1.95, "E[u1(N)] = 3 - 2p", ROLES["c2"], theme, ha="right", fontsize=10.2)
    label(ax, 0.5, 2.85, "Umbral p* = 1/2", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 0.25, 0.55, "Coopera (C)\np < 1/2", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax, 0.80, 2.65, "No coopera (N)\np > 1/2", ROLES["c2"], theme, ha="center", fontsize=9.8)

    ax.set_xlim(0.0, 1.04)
    ax.set_ylim(0.0, 4.35)
    pure_axes(
        ax,
        [0.0, 0.5, 1.0], ["0", "1/2", "1"],
        [0.0, 1.0, 2.0, 3.0, 4.0], ["0", "1", "2", "3", "4"],
        xlabel="Creencia p = P(Jugador 2 es Normal)",
        ylabel="Pago esperado del Jugador 1"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica3-dilema-umbral", theme=th, outdir="public/assets/figures")
