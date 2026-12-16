"""Anatomia de un juego en forma extensiva (arbol de 3 jugadores, Clase 02)."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.2, 5.0))
    t = THEMES[theme]

    x0 = (1.1, 4.4)
    x2a = (3.6, 5.8)
    x2b = (3.6, 3.0)
    x3 = (6.1, 7.0)

    zC = (1.1, 1.4)
    z_alpha = (8.5, 8.0)
    z_beta = (8.5, 6.0)
    z_2ab = (6.1, 4.7)
    z_2ba = (6.1, 3.6)
    z_2bb = (6.1, 1.8)

    edges = [
        (x0, x2a), (x0, x2b), (x0, zC),
        (x2a, x3), (x2a, z_2ab),
        (x2b, z_2ba), (x2b, z_2bb),
        (x3, z_alpha), (x3, z_beta),
    ]
    for p1, p2 in edges:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=t["fg"], lw=2.0, zorder=2)

    ax.plot([x2a[0], x2b[0]], [x2a[1], x2b[1]], color=ROLES["c2"], lw=2.0, ls="--", zorder=3)

    ax.plot(*x0, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*x2a, "o", ms=9, color=ROLES["c2"], zorder=5)
    ax.plot(*x2b, "o", ms=9, color=ROLES["c2"], zorder=5)
    ax.plot(*x3, "o", ms=9, color=ROLES["alt"], zorder=5)

    label(ax, x0[0] - 0.15, x0[1] + 0.55, "1  (x0)", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, x2a[0], x2a[1] + 0.50, "2", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, x2b[0], x2b[1] - 0.52, "2", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, x2a[0] + 0.25, 4.4, "h in H2", ROLES["c2"], theme, ha="left", fontsize=10.5)
    label(ax, x3[0], x3[1] + 0.50, "3", ROLES["alt"], theme, ha="center", fontsize=11)

    label(ax, 2.25, 5.55, "A", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, 2.25, 3.25, "B", ROLES["c1"], theme, ha="center", fontsize=10.5)
    label(ax, 0.72, 2.90, "C", ROLES["c1"], theme, ha="right", fontsize=10.5)

    label(ax, 4.85, 6.80, "a", ROLES["c2"], theme, ha="center", fontsize=10.5)
    label(ax, 4.72, 4.85, "b", ROLES["c2"], theme, ha="center", fontsize=10.5)
    label(ax, 4.85, 3.72, "a", ROLES["c2"], theme, ha="center", fontsize=10.5)
    label(ax, 4.72, 2.00, "b", ROLES["c2"], theme, ha="center", fontsize=10.5)

    label(ax, 7.25, 8.05, "alpha", ROLES["alt"], theme, ha="center", fontsize=10.5)
    label(ax, 7.25, 5.95, "beta", ROLES["alt"], theme, ha="center", fontsize=10.5)

    label(ax, zC[0], zC[1] - 0.45, "(5, 1, 0)", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, z_alpha[0] + 0.18, z_alpha[1], "(5, 0, 1)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, z_beta[0] + 0.18, z_beta[1], "(-5, 2, 3)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, z_2ab[0] + 0.18, z_2ab[1], "(0, 2, 0)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, z_2ba[0] + 0.18, z_2ba[1], "(0, 1, 1)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, z_2bb[0] + 0.18, z_2bb[1], "(1, 0, 0)", accent(theme), theme, ha="left", fontsize=10.5)

    ax.set_xlim(0.0, 10.3)
    ax.set_ylim(0.5, 8.7)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/anatomia-arbol-extensivo", theme=th, outdir="public/assets/figures")
