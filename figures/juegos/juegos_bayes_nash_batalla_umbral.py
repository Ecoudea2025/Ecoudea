"""Batalla de los Sexos Bayesiana: pagos esperados del Jugador 2 segun p y umbral p* = 3/4."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label, end_label, span


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.6))
    t = THEMES[theme]

    # Pagos esperados de El (Jugador 2) cuando Ella juega s1* = (F si t11, C si t12):
    # Si El juega F: E[pi2(F)] = 2*p + 0*(1-p) = 2*p
    # Si El juega C: E[pi2(C)] = 1*p + 3*(1-p) = 3 - 2*p
    # Cruce exacto: 2*p = 3 - 2*p => 4*p = 3 => p* = 3/4 = 0.75, con pago = 1.5.

    p = np.linspace(0.0, 1.0, 200)
    pay_F = 2.0 * p
    pay_C = 3.0 - 2.0 * p

    # Sombreado suave de las dos regiones de mejor respuesta
    span(ax, 0.0, 0.75, theme, "debt")
    span(ax, 0.75, 1.0, theme, "save")

    ax.plot(p, pay_F, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(p, pay_C, color=ROLES["c2"], lw=2.6, zorder=3)

    # Umbral p* = 3/4
    ax.plot([0.75, 0.75], [0.0, 1.5], color=accent(theme), lw=1.8, ls="--", zorder=4)
    ax.plot(0.75, 1.5, "o", ms=10, color=accent(theme), zorder=6)

    # Etiquetas protegidas
    label(ax, 0.16, 1.05, "E[pi2(F)] = 2p", ROLES["c1"], theme, ha="left", fontsize=10.2)
    label(ax, 0.22, 2.75, "E[pi2(C)] = 3 - 2p", ROLES["c2"], theme, ha="left", fontsize=10.2)
    label(ax, 0.75, 2.35, "Umbral p* = 3/4", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 0.375, 0.28, "Elige C (p < 3/4)", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax, 0.875, 0.28, "Elige F", ROLES["c1"], theme, ha="center", fontsize=9.8)

    ax.set_xlim(0.0, 1.05)
    ax.set_ylim(0.0, 3.35)
    pure_axes(
        ax,
        [0.0, 0.75, 1.0], ["0", "3/4", "1"],
        [0.0, 1.5, 2.0, 3.0], ["0", "1.5", "2", "3"],
        xlabel="Creencia p = P(Ella es fan del futbol)",
        ylabel="Pago esperado de El"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/bayes-nash-batalla-umbral", theme=th, outdir="public/assets/figures")
