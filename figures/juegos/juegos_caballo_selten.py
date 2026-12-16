"""El Caballo de Selten (1975): juego de 3 jugadores con informacion imperfecta."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.6))
    t = THEMES[theme]

    x1 = (1.6, 6.2)
    x2 = (5.0, 6.2)
    zC2 = (8.2, 6.2)

    x3a = (1.6, 3.2)
    x3b = (5.0, 3.2)

    z3a_I = (0.7, 1.3)
    z3a_D = (2.5, 1.3)
    z3b_I = (4.1, 1.3)
    z3b_D = (5.9, 1.3)

    # Aristas
    for p1, p2 in [(x1, x2), (x2, zC2), (x1, x3a), (x2, x3b),
                   (x3a, z3a_I), (x3a, z3a_D), (x3b, z3b_I), (x3b, z3b_D)]:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=t["fg"], lw=2.0, zorder=2)

    # Conjunto de informacion de jugador 3
    ax.plot([x3a[0], x3b[0]], [x3a[1], x3b[1]], color=ROLES["alt"], lw=2.0, ls="--", zorder=3)

    # Nodos de decision
    ax.plot(*x1, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*x2, "o", ms=9, color=ROLES["c2"], zorder=5)
    ax.plot(*x3a, "o", ms=9, color=ROLES["alt"], zorder=5)
    ax.plot(*x3b, "o", ms=9, color=ROLES["alt"], zorder=5)

    # Etiquetas de jugadores
    label(ax, x1[0] - 0.35, x1[1] + 0.40, "1", ROLES["c1"], theme, ha="center", fontsize=11)
    label(ax, x2[0], x2[1] + 0.45, "2", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, x3a[0] - 0.38, x3a[1], "3", ROLES["alt"], theme, ha="right", fontsize=11)
    label(ax, x3b[0] + 0.38, x3b[1], "3", ROLES["alt"], theme, ha="left", fontsize=11)
    label(ax, 3.3, 3.55, "h in H3", ROLES["alt"], theme, ha="center", fontsize=10)

    # Acciones
    label(ax, 3.3, 6.55, "C", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, 1.25, 4.7, "B", ROLES["c1"], theme, ha="right", fontsize=10.5)
    label(ax, 6.6, 6.55, "C'", ROLES["c2"], theme, ha="center", fontsize=10.5)
    label(ax, 5.35, 4.7, "B'", ROLES["c2"], theme, ha="left", fontsize=10.5)

    label(ax, 0.92, 2.25, "I", ROLES["alt"], theme, ha="right", fontsize=10.5)
    label(ax, 2.28, 2.25, "D", ROLES["alt"], theme, ha="left", fontsize=10.5)
    label(ax, 4.32, 2.25, "I", ROLES["alt"], theme, ha="right", fontsize=10.5)
    label(ax, 5.68, 2.25, "D", ROLES["alt"], theme, ha="left", fontsize=10.5)

    # Pagos terminales
    label(ax, zC2[0] + 0.2, zC2[1], "(1, 1, 1)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, z3a_I[0], z3a_I[1] - 0.45, "(3, 2, 2)", accent(theme), theme, ha="center", fontsize=10)
    label(ax, z3a_D[0], z3a_D[1] - 0.45, "(0, 0, 0)", t["muted"], theme, ha="center", fontsize=10)
    label(ax, z3b_I[0], z3b_I[1] - 0.45, "(4, 4, 0)", accent(theme), theme, ha="center", fontsize=10)
    label(ax, z3b_D[0], z3b_D[1] - 0.45, "(0, 0, 1)", t["muted"], theme, ha="center", fontsize=10)

    ax.set_xlim(-0.2, 9.8)
    ax.set_ylim(0.4, 7.2)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/caballo-selten", theme=th, outdir="public/assets/figures")
