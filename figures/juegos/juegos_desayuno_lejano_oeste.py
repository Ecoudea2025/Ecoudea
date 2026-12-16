"""Desayuno en el Lejano Oeste (Beer-Quiche Game): tipos D (0.1) y F (0.9), senales C y L."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.8, 5.0))
    t = THEMES[theme]

    # Basado en diapositiva 26 de Juegos de Senalizacion.pdf:
    # Arriba: t1 = Debil (D/W) prob 0.1; Abajo: t2 = Fuerte (F/S) prob 0.9
    # Izquierda: Cerveza (C); Derecha: Leche (L)
    # Jugador 2 elige Duelo (D) o No duelo (N)

    n0 = (4.5, 4.5)
    t1 = (4.5, 7.0)
    t2 = (4.5, 2.0)

    xC1 = (2.1, 7.0)
    xC2 = (2.1, 2.0)
    xL1 = (6.9, 7.0)
    xL2 = (6.9, 2.0)

    zC1D = (0.7, 7.8)
    zC1N = (0.7, 6.2)
    zC2D = (0.7, 2.8)
    zC2N = (0.7, 1.2)

    zL1D = (8.3, 7.8)
    zL1N = (8.3, 6.2)
    zL2D = (8.3, 2.8)
    zL2N = (8.3, 1.2)

    edges = [
        (n0, t1), (n0, t2),
        (t1, xC1), (t1, xL1),
        (t2, xC2), (t2, xL2),
        (xC1, zC1D), (xC1, zC1N),
        (xC2, zC2D), (xC2, zC2N),
        (xL1, zL1D), (xL1, zL1N),
        (xL2, zL2D), (xL2, zL2N),
    ]
    for p1, p2 in edges:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=t["fg"], lw=2.0, zorder=2)

    ax.plot([xC1[0], xC2[0]], [xC1[1], xC2[1]], color=ROLES["c2"], lw=2.0, ls="--", zorder=3)
    ax.plot([xL1[0], xL2[0]], [xL1[1], xL2[1]], color=ROLES["c2"], lw=2.0, ls="--", zorder=3)

    ax.plot(*n0, "o", ms=8, color=t["muted"], zorder=5)
    ax.plot(*t1, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*t2, "o", ms=9, color=ROLES["c1"], zorder=5)
    for x2 in [xC1, xC2, xL1, xL2]:
        ax.plot(*x2, "o", ms=9, color=ROLES["c2"], zorder=5)

    label(ax, n0[0] + 0.25, n0[1], "0 (Nat.)", t["muted"], theme, ha="left", fontsize=9.8)
    label(ax, n0[0] + 0.25, 5.75, "0.1", t["muted"], theme, ha="left", fontsize=9.5)
    label(ax, n0[0] + 0.25, 3.25, "0.9", t["muted"], theme, ha="left", fontsize=9.5)

    label(ax, t1[0], t1[1] + 0.85, "1: Debil (D)", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, t2[0], t2[1] - 0.85, "1: Fuerte (F)", ROLES["c1"], theme, ha="center", fontsize=10.5)

    label(ax, 3.25, 7.35, "C (Cerveza)", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax, 5.75, 7.35, "L (Leche)", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax, 3.3, 1.62, "C (Cerveza)", ROLES["c1"], theme, ha="center", fontsize=9.8)
    label(ax, 5.7, 1.62, "L (Leche)", ROLES["c1"], theme, ha="center", fontsize=9.8)

    label(ax, xC1[0] + 0.25, 6.45, "mu", ROLES["c2"], theme, ha="left", fontsize=10)
    label(ax, xC2[0] + 0.25, 2.55, "1-mu", ROLES["c2"], theme, ha="left", fontsize=10)
    label(ax, xL1[0] - 0.25, 6.45, "mu'", ROLES["c2"], theme, ha="right", fontsize=10)
    label(ax, xL2[0] - 0.25, 2.55, "1-mu'", ROLES["c2"], theme, ha="right", fontsize=10)

    for (xx, yy, txt) in [
        (1.45, 7.65, "P"), (1.45, 6.35, "N"),
        (1.45, 2.65, "P"), (1.45, 1.35, "N"),
        (7.55, 7.65, "P"), (7.55, 6.35, "N"),
        (7.55, 2.65, "P"), (7.55, 1.35, "N"),
    ]:
        label(ax, xx, yy, txt, ROLES["c2"], theme, ha="center", fontsize=9.8)

    label(ax, zC1D[0] - 0.12, zC1D[1], "(0, 1)", t["muted"], theme, ha="right", fontsize=10)
    label(ax, zC1N[0] - 0.12, zC1N[1], "(2, 0)", accent(theme), theme, ha="right", fontsize=10)
    label(ax, zC2D[0] - 0.12, zC2D[1], "(1, -1)", t["muted"], theme, ha="right", fontsize=10)
    label(ax, zC2N[0] - 0.12, zC2N[1], "(3, 0)", accent(theme), theme, ha="right", fontsize=10)

    label(ax, zL1D[0] + 0.12, zL1D[1], "(1, 1)", t["muted"], theme, ha="left", fontsize=10)
    label(ax, zL1N[0] + 0.12, zL1N[1], "(3, 0)", ROLES["budget"], theme, ha="left", fontsize=10)
    label(ax, zL2D[0] + 0.12, zL2D[1], "(0, -1)", t["muted"], theme, ha="left", fontsize=10)
    label(ax, zL2N[0] + 0.12, zL2N[1], "(2, 0)", ROLES["budget"], theme, ha="left", fontsize=10)

    ax.set_xlim(-0.4, 9.4)
    ax.set_ylim(0.3, 8.4)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/desayuno-lejano-oeste", theme=th, outdir="public/assets/figures")
