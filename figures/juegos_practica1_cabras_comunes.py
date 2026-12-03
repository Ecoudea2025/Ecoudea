"""Tragedia de los Comunes en el juego de las cabras: optimo social vs. Equilibrio de Nash (Practica 01)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, project, label, end_label, span


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # Parametrizacion analitica limpia: v(G) = 10 - G, costo c = 2, n = 2 campesinos.
    # Beneficio social total: W(G) = (v(G) - c) * G = (8 - G) * G
    # Optimo social: v(G) + G*v'(G) = c => 10 - 2*G_opt = 2 => G_opt = 4.
    # Equilibrio de Nash simetrico (n=2): n*v(G) + G*v'(G) = n*c
    #   => 2*(10 - G) - G = 4 => 20 - 3*G_N = 4 => G_N = 16/3 = 5.333.
    # Con n -> inf: v(G) = c => G_inf = 8.
    G = np.linspace(0.0, 8.8, 250)
    vG = 10.0 - G
    img_soc = 10.0 - 2.0 * G  # v(G) + G*v'(G)

    span(ax, 4.0, 16.0 / 3.0, theme, "loss")

    ax.plot(G, vG, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(G, img_soc, color=ROLES["c2"], lw=2.6, zorder=3)
    ax.plot([0.0, 8.8], [2.0, 2.0], color=ROLES["budget"], lw=2.0, ls="--", zorder=2)

    G_opt = 4.0
    G_nash = 16.0 / 3.0
    ax.plot(G_opt, 2.0, "o", ms=9, color=ROLES["c2"], zorder=6)
    ax.plot(G_nash, 10.0 - G_nash, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, G_opt, 2.0, theme)
    project(ax, G_nash, 10.0 - G_nash, theme)

    label(ax, 7.0, 1.35, "Costo marginal c", ROLES["budget"], theme, ha="center", fontsize=9.8)
    label(ax, 1.4, 9.35, "Valor medio v(G)", ROLES["c1"], theme, ha="left", fontsize=10.0)
    label(ax, 0.4, 3.1, "Ingreso marginal\nsocial", ROLES["c2"], theme, ha="left", fontsize=9.8)
    label(ax, G_opt - 0.15, 1.05, "Optimo social (G*)", ROLES["c2"], theme, ha="right", fontsize=10.0)
    label(ax, G_nash + 0.18, 10.0 - G_nash + 0.55, "Equilibrio de Nash (G_N)", accent(theme), theme, ha="left", fontsize=10.0)
    label(ax, 4.67, 9.7, "Sobreexplotacion", ROLES["alt"], theme, ha="center", fontsize=9.8)

    ax.set_xlim(0.0, 9.2)
    ax.set_ylim(0.0, 10.6)
    pure_axes(
        ax,
        [G_opt, 8.0], ["G*", "G_max"],
        [2.0], ["c"],
        xlabel="Total de cabras en el campo (G)",
        ylabel="Valor y costo por cabra"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica1-cabras-comunes", theme=th, outdir="public/assets/figures")
