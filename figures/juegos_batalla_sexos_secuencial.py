"""Batalla de los Sexos Secuencial: como mover primero rompe el empate de equilibrios."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.6))
    t = THEMES[theme]

    x0 = (1.0, 4.5)
    xF = (4.2, 6.8)
    xC = (4.2, 2.2)
    zFF = (7.6, 8.0)
    zFC = (7.6, 5.6)
    zCF = (7.6, 3.4)
    zCC = (7.6, 1.0)

    ax.plot([x0[0], xF[0]], [x0[1], xF[1]], color=accent(theme), lw=2.8, zorder=2)
    ax.plot([x0[0], xC[0]], [x0[1], xC[1]], color=t["muted"], lw=1.8, zorder=2)

    ax.plot([xF[0], zFF[0]], [xF[1], zFF[1]], color=accent(theme), lw=2.8, zorder=2)
    ax.plot([xF[0], zFC[0]], [xF[1], zFC[1]], color=t["muted"], lw=1.8, zorder=2)

    ax.plot([xC[0], zCF[0]], [xC[1], zCF[1]], color=t["muted"], lw=1.8, zorder=2)
    ax.plot([xC[0], zCC[0]], [xC[1], zCC[1]], color=ROLES["c2"], lw=2.2, ls="--", zorder=2)

    ax.plot(*x0, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*xF, "o", ms=9, color=ROLES["c2"], zorder=5)
    ax.plot(*xC, "o", ms=9, color=ROLES["c2"], zorder=5)

    label(ax, x0[0] - 0.15, x0[1] + 0.65, "Ella (1)", ROLES["c1"], theme, ha="center")
    label(ax, xF[0], xF[1] + 0.65, "El (2)", ROLES["c2"], theme, ha="center")
    label(ax, xC[0], xC[1] - 0.65, "El (2)", ROLES["c2"], theme, ha="center")

    # Etiquetas bien separadas de las aristas
    label(ax, 2.25, 6.45, "F (Estadio)", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 2.25, 2.55, "C (Compras)", t["muted"], theme, ha="center", fontsize=10.5)

    label(ax, 5.85, 8.15, "F (2 > 1)", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 5.85, 5.45, "C", t["muted"], theme, ha="center", fontsize=10.5)

    label(ax, 5.85, 3.55, "F", t["muted"], theme, ha="center", fontsize=10.5)
    label(ax, 5.85, 0.85, "C (3 > 0)", ROLES["c2"], theme, ha="center", fontsize=10.5)

    label(ax, zFF[0] + 0.22, zFF[1], "(3, 2)  ENPS", accent(theme), theme, ha="left", fontsize=11)
    label(ax, zFC[0] + 0.22, zFC[1], "(1, 1)", t["muted"], theme, ha="left", fontsize=11)
    label(ax, zCF[0] + 0.22, zCF[1], "(0, 0)", t["muted"], theme, ha="left", fontsize=11)
    label(ax, zCC[0] + 0.22, zCC[1], "(2, 3)", ROLES["c2"], theme, ha="left", fontsize=11)

    ax.set_xlim(0.0, 10.2)
    ax.set_ylim(0.1, 9.0)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/batalla-sexos-secuencial", theme=th, outdir="public/assets/figures")
