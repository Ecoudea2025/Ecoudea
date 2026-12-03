"""Arbol en forma extensiva de la Figura 1 del Taller 1 (Practica 01, Ejercicio 2)."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.8, 5.0))
    t = THEMES[theme]

    # Jugador 1 elige {Z, X, Y}.
    # Jugador 2 no distingue Z de X (conjunto de informacion h1), pero si ve Y (h2).
    # Tras (X, L), Jugador 1 elige {B, A}.
    x0 = (1.0, 4.5)
    x2Z = (3.4, 7.2)
    x2X = (3.4, 4.5)
    x2Y = (3.4, 1.8)

    zZR = (6.0, 8.0)
    zZL = (6.0, 6.4)
    zXR = (6.0, 5.2)
    x1XL = (6.0, 3.8)

    zXLB = (8.1, 4.5)
    zXLA = (8.1, 3.1)

    zYR = (6.0, 2.5)
    zYL = (6.0, 1.1)

    edges = [
        (x0, x2Z), (x0, x2X), (x0, x2Y),
        (x2Z, zZR), (x2Z, zZL),
        (x2X, zXR), (x2X, x1XL),
        (x1XL, zXLB), (x1XL, zXLA),
        (x2Y, zYR), (x2Y, zYL),
    ]
    for p1, p2 in edges:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=t["fg"], lw=2.0, zorder=2)

    # Conjunto de informacion h1 de Jugador 2 (une Z y X)
    ax.plot([x2Z[0], x2X[0]], [x2Z[1], x2X[1]], color=ROLES["c2"], lw=2.2, ls="--", zorder=3)

    # Nodos de decision
    ax.plot(*x0, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*x1XL, "o", ms=9, color=ROLES["c1"], zorder=5)
    for n2 in [x2Z, x2X, x2Y]:
        ax.plot(*n2, "o", ms=9, color=ROLES["c2"], zorder=5)

    # Etiquetas de nodos
    label(ax, x0[0] - 0.15, x0[1] + 0.55, "1", ROLES["c1"], theme, ha="center", fontsize=11)
    label(ax, x2Z[0], x2Z[1] + 0.52, "2", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, x2X[0] - 0.35, x2X[1] + 0.45, "2", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, x2Z[0] + 0.24, 5.85, "h1 (no distingue Z/X)", ROLES["c2"], theme, ha="left", fontsize=9.8)
    label(ax, x2Y[0], x2Y[1] - 0.55, "2 (ve Y)", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, x1XL[0], x1XL[1] + 0.48, "1", ROLES["c1"], theme, ha="center", fontsize=11)

    # Acciones de 1 y 2
    label(ax, 2.05, 6.25, "Z", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, 2.20, 4.78, "X", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, 2.05, 2.75, "Y", ROLES["c1"], theme, ha="center", fontsize=10.5)

    label(ax, 4.7, 7.90, "R", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, 4.7, 6.32, "L", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, 4.7, 5.15, "R", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, 4.7, 3.68, "L", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, 4.7, 2.45, "R", ROLES["c2"], theme, ha="center", fontsize=10.2)
    label(ax, 4.7, 1.05, "L", ROLES["c2"], theme, ha="center", fontsize=10.2)

    label(ax, 7.05, 4.42, "B", ROLES["c1"], theme, ha="center", fontsize=10.2)
    label(ax, 7.05, 3.18, "A", ROLES["c1"], theme, ha="center", fontsize=10.2)

    # Pagos terminales
    label(ax, zZR[0] + 0.18, zZR[1], "(1, 1)", accent(theme), theme, ha="left", fontsize=10.2)
    label(ax, zZL[0] + 0.18, zZL[1], "(0, 0)", t["muted"], theme, ha="left", fontsize=10.2)
    label(ax, zXR[0] + 0.18, zXR[1], "(0, 0)", t["muted"], theme, ha="left", fontsize=10.2)
    label(ax, zXLB[0] + 0.18, zXLB[1], "(3, 2)", accent(theme), theme, ha="left", fontsize=10.2)
    label(ax, zXLA[0] + 0.18, zXLA[1], "(1, 2)", t["muted"], theme, ha="left", fontsize=10.2)
    label(ax, zYR[0] + 0.18, zYR[1], "(2, 2)", t["muted"], theme, ha="left", fontsize=10.2)
    label(ax, zYL[0] + 0.18, zYL[1], "(2, 3)", accent(theme), theme, ha="left", fontsize=10.2)

    ax.set_xlim(0.2, 9.5)
    ax.set_ylim(0.4, 8.7)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica1-arbol-fig1", theme=th, outdir="public/assets/figures")
