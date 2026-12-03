"""Correspondencias de mejor respuesta y 3 Equilibrios de Nash en la Batalla de los Sexos (Practica 01)."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.0, 4.8))
    t = THEMES[theme]

    # Batalla de los Sexos:
    # G (eje X, prob q = P(B elige B)?):
    # Convencion: eje X = p = P(G elige B), eje Y = q = P(B elige B).
    # Mejor respuesta de G (x = p en funcion de y = q):
    #   si q < 1/4 => p = 0; si q = 1/4 => p in [0, 1]; si q > 1/4 => p = 1.
    # Mejor respuesta de B (y = q en funcion de x = p):
    #   si p < 3/4 => q = 0; si p = 3/4 => q in [0, 1]; si p > 3/4 => q = 1.
    # Tres equilibrios de Nash: (0, 0) = (S, S), (1, 1) = (B, B), y (3/4, 1/4).

    ax.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=t["grid"], lw=1.2, ls=":", zorder=1)

    # BR_G(q) en ROLES["c1"]
    ax.plot([0.0, 0.0], [0.0, 0.25], color=ROLES["c1"], lw=3.0, zorder=3)
    ax.plot([0.0, 1.0], [0.25, 0.25], color=ROLES["c1"], lw=3.0, zorder=3)
    ax.plot([1.0, 1.0], [0.25, 1.0], color=ROLES["c1"], lw=3.0, zorder=3)

    # BR_B(p) en ROLES["c2"]
    ax.plot([0.0, 0.75], [0.0, 0.0], color=ROLES["c2"], lw=2.8, ls="--", zorder=4)
    ax.plot([0.75, 0.75], [0.0, 1.0], color=ROLES["c2"], lw=2.8, ls="--", zorder=4)
    ax.plot([0.75, 1.0], [1.0, 1.0], color=ROLES["c2"], lw=2.8, ls="--", zorder=4)

    # Tres Equilibrios de Nash
    for ex, ey in [(0.0, 0.0), (1.0, 1.0), (0.75, 0.25)]:
        ax.plot(ex, ey, "o", ms=10, color=accent(theme), zorder=6)

    label(ax, 0.08, 0.08, "EN1: (S, S)", accent(theme), theme, ha="left", fontsize=10.0)
    label(ax, 0.98, 1.07, "EN2: (B, B)", accent(theme), theme, ha="right", fontsize=10.0)
    label(ax, 0.68, 0.46, "EN3 mixto: (3/4, 1/4)", accent(theme), theme, ha="right", fontsize=10.0)

    label(ax, 0.32, 0.31, "Mejor resp. de G", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax, 0.70, 0.68, "Mejor resp. de B", ROLES["c2"], theme, ha="right", fontsize=9.8)

    ax.set_xlim(-0.08, 1.15)
    ax.set_ylim(-0.08, 1.14)
    pure_axes(
        ax,
        [0.0, 0.75, 1.0], ["0", "3/4", "1"],
        [0.0, 0.25, 1.0], ["0", "1/4", "1"],
        xlabel="Prob. de G elegir B (p)",
        ylabel="Prob. de B elegir B (q)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica1-batalla-mixtas", theme=th, outdir="public/assets/figures")
