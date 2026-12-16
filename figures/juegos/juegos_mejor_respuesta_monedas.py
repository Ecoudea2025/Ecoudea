"""Correspondencias de mejor respuesta y Equilibrio de Nash mixto en Matching Pennies."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(6.8, 4.8))
    t = THEMES[theme]

    # Juego de las monedas:
    # pi_1(sigma1, sigma2) = (1 - 2*sigma_1H)(1 - 2*sigma_2H)
    # -> rho_1(sigma_2H): 0 si sigma_2H < 0.5; [0, 1] si sigma_2H = 0.5; 1 si sigma_2H > 0.5
    # pi_2(sigma1, sigma2) = -(1 - 2*sigma_1H)(1 - 2*sigma_2H)
    # -> rho_2(sigma_1H): 1 si sigma_1H < 0.5; [0, 1] si sigma_1H = 0.5; 0 si sigma_1H > 0.5
    # Cruce unico: (0.5, 0.5)

    # Caja [0,1]x[0,1] de referencia tenue
    ax.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=t["grid"], lw=1.2, ls=":", zorder=1)

    # rho_1(sigma_2H) en ROLES["c1"]
    ax.plot([0.0, 0.0], [0.0, 0.5], color=ROLES["c1"], lw=3.0, zorder=3)
    ax.plot([0.0, 1.0], [0.5, 0.5], color=ROLES["c1"], lw=3.0, zorder=3)
    ax.plot([1.0, 1.0], [0.5, 1.0], color=ROLES["c1"], lw=3.0, zorder=3)

    # rho_2(sigma_1H) en ROLES["c2"]
    ax.plot([0.0, 0.5], [1.0, 1.0], color=ROLES["c2"], lw=2.8, ls="--", zorder=4)
    ax.plot([0.5, 0.5], [1.0, 0.0], color=ROLES["c2"], lw=2.8, ls="--", zorder=4)
    ax.plot([0.5, 1.0], [0.0, 0.0], color=ROLES["c2"], lw=2.8, ls="--", zorder=4)

    # Equilibrio de Nash mixto (1/2, 1/2)
    ax.plot(0.5, 0.5, "o", ms=11, color=accent(theme), zorder=6)

    # Etiquetas protegidas con halo
    label(ax, 0.24, 0.36, "rho_1(sigma_2H)", ROLES["c1"], theme, ha="center", va="center", fontsize=11)
    label(ax, 0.56, 0.82, "rho_2(sigma_1H)", ROLES["c2"], theme, ha="left", va="center", fontsize=11)
    label(ax, 0.56, 0.56, "EN* = (1/2, 1/2)", accent(theme), theme, ha="left", va="bottom", fontsize=11)

    ax.set_xlim(-0.08, 1.15)
    ax.set_ylim(-0.08, 1.15)
    pure_axes(
        ax,
        [0.0, 0.5, 1.0], ["0", "1/2", "1"],
        [0.0, 0.5, 1.0], ["0", "1/2", "1"],
        xlabel="Prob. de Jugador 1 elegir H (sigma_1H)",
        ylabel="Prob. de Jugador 2 elegir H (sigma_2H)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/mejor-respuesta-monedas", theme=th, outdir="public/assets/figures")
