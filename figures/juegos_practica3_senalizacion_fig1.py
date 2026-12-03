"""Arbol del Juego de Senalizacion (Figura 1 del Taller 4, Practica 03)."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.8, 5.0))
    t = THEMES[theme]

    n0 = (4.5, 4.5)
    t1 = (4.5, 7.0)
    t2 = (4.5, 2.0)

    xI1 = (2.1, 7.0)
    xI2 = (2.1, 2.0)
    xD1 = (6.9, 7.0)
    xD2 = (6.9, 2.0)

    zI1a, zI1b = (0.7, 7.8), (0.7, 6.2)
    zI2a, zI2b = (0.7, 2.8), (0.7, 1.2)
    zD1a, zD1b = (8.3, 7.8), (8.3, 6.2)
    zD2a, zD2b = (8.3, 2.8), (8.3, 1.2)

    edges = [
        (n0, t1), (n0, t2),
        (t1, xI1), (t1, xD1),
        (t2, xI2), (t2, xD2),
        (xI1, zI1a), (xI1, zI1b),
        (xI2, zI2a), (xI2, zI2b),
        (xD1, zD1a), (xD1, zD1b),
        (xD2, zD2a), (xD2, zD2b),
    ]
    for p1, p2 in edges:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=t["fg"], lw=2.0, zorder=2)

    ax.plot([xI1[0], xI2[0]], [xI1[1], xI2[1]], color=ROLES["c2"], lw=2.0, ls="--", zorder=3)
    ax.plot([xD1[0], xD2[0]], [xD1[1], xD2[1]], color=ROLES["c2"], lw=2.0, ls="--", zorder=3)

    ax.plot(*n0, "o", ms=8, color=t["muted"], zorder=5)
    ax.plot(*t1, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*t2, "o", ms=9, color=ROLES["c1"], zorder=5)
    for x2 in [xI1, xI2, xD1, xD2]:
        ax.plot(*x2, "o", ms=9, color=ROLES["c2"], zorder=5)

    label(ax, n0[0] + 0.24, n0[1], "0 (Nat.)", t["muted"], theme, ha="left", fontsize=9.8)
    label(ax, n0[0] + 0.24, 5.75, "0.5", t["muted"], theme, ha="left", fontsize=9.5)
    label(ax, n0[0] + 0.24, 3.25, "0.5", t["muted"], theme, ha="left", fontsize=9.5)

    label(ax, t1[0], t1[1] + 0.78, "1: Tipo t1", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, t2[0], t2[1] - 0.82, "1: Tipo t2", ROLES["c1"], theme, ha="center", fontsize=10.5)

    label(ax, 3.3, 7.35, "I", ROLES["c1"], theme, ha="center", fontsize=10.2)
    label(ax, 5.7, 7.35, "D", ROLES["c1"], theme, ha="center", fontsize=10.2)
    label(ax, 3.3, 1.65, "I", ROLES["c1"], theme, ha="center", fontsize=10.2)
    label(ax, 5.7, 1.65, "D", ROLES["c1"], theme, ha="center", fontsize=10.2)

    label(ax, xI1[0] + 0.24, 6.45, "mu", ROLES["c2"], theme, ha="left", fontsize=10)
    label(ax, xI2[0] + 0.24, 2.55, "1-mu", ROLES["c2"], theme, ha="left", fontsize=10)
    label(ax, xD1[0] - 0.24, 6.45, "mu'", ROLES["c2"], theme, ha="right", fontsize=10)
    label(ax, xD2[0] - 0.24, 2.55, "1-mu'", ROLES["c2"], theme, ha="right", fontsize=10)

    for (xx, yy, txt) in [
        (1.45, 7.65, "a"), (1.45, 6.35, "b"),
        (1.45, 2.65, "a"), (1.45, 1.35, "b"),
        (7.55, 7.65, "a"), (7.55, 6.35, "b"),
        (7.55, 2.65, "a"), (7.55, 1.35, "b"),
    ]:
        label(ax, xx, yy, txt, ROLES["c2"], theme, ha="center", fontsize=9.8)

    label(ax, zI1a[0] - 0.12, zI1a[1], "(1, 3)", accent(theme), theme, ha="right", fontsize=10)
    label(ax, zI1b[0] - 0.12, zI1b[1], "(0, 0)", t["muted"], theme, ha="right", fontsize=10)
    label(ax, zI2a[0] - 0.12, zI2a[1], "(2, 4)", accent(theme), theme, ha="right", fontsize=10)
    label(ax, zI2b[0] - 0.12, zI2b[1], "(0, 1)", t["muted"], theme, ha="right", fontsize=10)

    label(ax, zD1a[0] + 0.12, zD1a[1], "(2, 1)", ROLES["budget"], theme, ha="left", fontsize=10)
    label(ax, zD1b[0] + 0.12, zD1b[1], "(0, 0)", t["muted"], theme, ha="left", fontsize=10)
    label(ax, zD2a[0] + 0.12, zD2a[1], "(0, 0)", t["muted"], theme, ha="left", fontsize=10)
    label(ax, zD2b[0] + 0.12, zD2b[1], "(1, 2)", ROLES["budget"], theme, ha="left", fontsize=10)

    ax.set_xlim(-0.3, 9.3)
    ax.set_ylim(0.4, 8.5)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/practica3-senalizacion-fig1", theme=th, outdir="public/assets/figures")
