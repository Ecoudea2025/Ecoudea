"""Equilibrio Perfecto en Subjuegos (ENPS) e Induccion hacia atras (Ejemplo 2)."""
import sys
sys.path.insert(0, "figures")
from matplotlib.patches import FancyBboxPatch
from style import setup_eco, save, ROLES, THEMES, TINTS, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.2, 4.8))
    t = THEMES[theme]
    tints = TINTS[theme]

    # Ejemplo 2 de Equilibrio Perfecto Subjuegos.pdf (diapositiva 9):
    # 1 elige A o D -> D da (2, 0)
    # Tras A, 2 elige B o E -> E da (1, 1)
    # Tras B, 1 elige C o F -> C da (0, 2), F da (3, 0)
    # Induccion hacia atras:
    # Subjuego 3 (1 tras B): F (3 > 0)
    # Subjuego 2 (2 tras A): E (1 > 0, pues tras B obtiene 0)
    # Subjuego 1 (raiz): D (2 > 1, pues tras A obtiene 1)
    # ENPS = ((D, F), E)

    x1 = (1.0, 3.0)
    x2 = (3.6, 4.8)
    x1b = (6.2, 6.6)

    zD = (3.4, 1.2)
    zE = (6.0, 3.0)
    zC = (8.6, 8.0)
    zF = (8.6, 5.2)

    # Cajas suaves para indicar los dos subjuegos propios internos
    sb2 = FancyBboxPatch((3.15, 2.3), 6.5, 6.3, boxstyle="round,pad=0.15,rounding_size=0.25",
                         facecolor=tints["excl"], edgecolor=ROLES["c2"], lw=1.2, ls="--", zorder=1)
    sb3 = FancyBboxPatch((5.75, 4.55), 3.7, 3.9, boxstyle="round,pad=0.12,rounding_size=0.2",
                         facecolor=tints["save"], edgecolor=ROLES["budget"], lw=1.2, ls=":", zorder=1)
    ax.add_patch(sb2)
    ax.add_patch(sb3)

    # Aristas
    ax.plot([x1[0], x2[0]], [x1[1], x2[1]], color=t["muted"], lw=1.8, zorder=2)
    ax.plot([x1[0], zD[0]], [x1[1], zD[1]], color=accent(theme), lw=3.0, zorder=3)

    ax.plot([x2[0], x1b[0]], [x2[1], x1b[1]], color=t["muted"], lw=1.8, zorder=2)
    ax.plot([x2[0], zE[0]], [x2[1], zE[1]], color=ROLES["c2"], lw=2.6, zorder=3)

    ax.plot([x1b[0], zC[0]], [x1b[1], zC[1]], color=t["muted"], lw=1.8, zorder=2)
    ax.plot([x1b[0], zF[0]], [x1b[1], zF[1]], color=ROLES["budget"], lw=2.6, zorder=3)

    # Nodos de decision
    ax.plot(*x1, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*x2, "o", ms=9, color=ROLES["c2"], zorder=5)
    ax.plot(*x1b, "o", ms=9, color=ROLES["c1"], zorder=5)

    # Etiquetas de jugadores
    label(ax, x1[0] - 0.15, x1[1] + 0.55, "1", ROLES["c1"], theme, ha="center", fontsize=11)
    label(ax, x2[0] - 0.15, x2[1] + 0.55, "2", ROLES["c2"], theme, ha="center", fontsize=11)
    label(ax, x1b[0] - 0.15, x1b[1] + 0.55, "1", ROLES["c1"], theme, ha="center", fontsize=11)

    # Etiquetas de acciones
    label(ax, 2.15, 4.25, "A", t["muted"], theme, ha="center", fontsize=10.5)
    label(ax, 1.80, 1.55, "D (2 > 1)", accent(theme), theme, ha="center", fontsize=10.5)

    label(ax, 4.75, 6.05, "B", t["muted"], theme, ha="center", fontsize=10.5)
    label(ax, 4.55, 3.25, "E (1 > 0)", ROLES["c2"], theme, ha="center", fontsize=10.5)

    label(ax, 7.4, 7.65, "C", t["muted"], theme, ha="center", fontsize=10.5)
    label(ax, 7.15, 5.25, "F (3 > 0)", ROLES["budget"], theme, ha="center", fontsize=10.5)

    # Pagos terminales
    label(ax, zD[0] + 0.2, zD[1], "(2, 0)  ENPS", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, zE[0] + 0.2, zE[1], "(1, 1)", ROLES["c2"], theme, ha="left", fontsize=10.5)
    label(ax, zC[0] + 0.2, zC[1], "(0, 2)", t["muted"], theme, ha="left", fontsize=10.5)
    label(ax, zF[0] + 0.2, zF[1], "(3, 0)", ROLES["budget"], theme, ha="left", fontsize=10.5)

    # Rotulos de subjuegos propios
    label(ax, 3.35, 8.2, "Subjuego propio 2", ROLES["c2"], theme, ha="left", fontsize=9.5)
    label(ax, 5.95, 8.2, "Subjuego propio 3", ROLES["budget"], theme, ha="left", fontsize=9.5)

    ax.set_xlim(0.2, 10.2)
    ax.set_ylim(0.5, 9.0)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/subjuegos-ejemplo2-enps", theme=th, outdir="public/assets/figures")
