"""Equilibrio Bayesiano Perfecto (Ejemplo 1): creencias mu y dominancia secuencial de a sobre b."""
import sys
sys.path.insert(0, "figures")
from style import setup_eco, save, ROLES, THEMES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.0, 4.8))
    t = THEMES[theme]

    # Ejemplo 1 de Equilibrio Bayesiano Perfecto.pdf (diapositivas 2 y 9):
    # Jugador 1 elige A -> (0, 2), B o C.
    # Tras B o C, Jugador 2 en conjunto de informacion h con creencias (mu, 1-mu):
    # a da (2, 1) tras B y (1, 1) tras C  => E[pi2(a)|mu] = 1
    # b da (-1,-1) tras B y (-2, 0) tras C => E[pi2(b)|mu] = -mu
    # PBE unico: (B, a) con mu = 1.

    x1 = (1.0, 4.2)
    zA = (6.2, 7.8)
    x2B = (3.8, 5.2)
    x2C = (3.8, 2.2)

    zBa = (7.2, 6.0)
    zBb = (7.2, 4.4)
    zCa = (7.2, 3.0)
    zCb = (7.2, 1.4)

    # Aristas
    ax.plot([x1[0], zA[0]], [x1[1], zA[1]], color=t["muted"], lw=1.8, zorder=2)
    ax.plot([x1[0], x2B[0]], [x1[1], x2B[1]], color=accent(theme), lw=2.8, zorder=3)
    ax.plot([x1[0], x2C[0]], [x1[1], x2C[1]], color=t["muted"], lw=1.8, zorder=2)

    ax.plot([x2B[0], zBa[0]], [x2B[1], zBa[1]], color=accent(theme), lw=2.8, zorder=3)
    ax.plot([x2B[0], zBb[0]], [x2B[1], zBb[1]], color=t["muted"], lw=1.8, zorder=2)
    ax.plot([x2C[0], zCa[0]], [x2C[1], zCa[1]], color=ROLES["budget"], lw=2.2, ls="--", zorder=2)
    ax.plot([x2C[0], zCb[0]], [x2C[1], zCb[1]], color=t["muted"], lw=1.8, zorder=2)

    # Conjunto de informacion h de Jugador 2
    ax.plot([x2B[0], x2C[0]], [x2B[1], x2C[1]], color=ROLES["c2"], lw=2.2, ls="--", zorder=4)

    # Nodos de decision
    ax.plot(*x1, "o", ms=9, color=ROLES["c1"], zorder=5)
    ax.plot(*x2B, "o", ms=9, color=ROLES["c2"], zorder=5)
    ax.plot(*x2C, "o", ms=9, color=ROLES["c2"], zorder=5)

    # Etiquetas de nodos y creencias
    label(ax, x1[0] - 0.15, x1[1] + 0.55, "1", ROLES["c1"], theme, ha="center", fontsize=11)
    label(ax, 5.4, x2B[1], "2 (mu)", ROLES["c2"], theme, ha="left", fontsize=10)
    label(ax, x2C[0], x2C[1] - 0.55, "2 (prob. 1-mu)", ROLES["c2"], theme, ha="center", fontsize=10)
    label(ax, x2B[0] + 0.25, 3.7, "h in H2", ROLES["c2"], theme, ha="left", fontsize=10)

    # Acciones
    label(ax, 3.4, 6.45, "A", t["muted"], theme, ha="center", fontsize=10.5)
    label(ax, 2.50, 4.35, "B", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 2.35, 2.85, "C", t["muted"], theme, ha="center", fontsize=10.5)

    label(ax, 5.5, 6.05, "a", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 5.5, 4.55, "b", t["muted"], theme, ha="center", fontsize=10.5)
    label(ax, 5.5, 3.05, "a", ROLES["budget"], theme, ha="center", fontsize=10.5)
    label(ax, 5.5, 1.55, "b", t["muted"], theme, ha="center", fontsize=10.5)

    # Pagos terminales
    label(ax, zA[0] + 0.2, zA[1], "(0, 2)", t["muted"], theme, ha="left", fontsize=10.5)
    label(ax, zBa[0] + 0.2, zBa[1], "(2, 1)  PBE (mu=1)", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, zBb[0] + 0.2, zBb[1], "(-1, -1)", t["muted"], theme, ha="left", fontsize=10.5)
    label(ax, zCa[0] + 0.2, zCa[1], "(1, 1)", ROLES["budget"], theme, ha="left", fontsize=10.5)
    label(ax, zCb[0] + 0.2, zCb[1], "(-2, 0)", t["muted"], theme, ha="left", fontsize=10.5)

    ax.set_xlim(0.2, 9.8)
    ax.set_ylim(0.8, 8.5)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/pbe-ejemplo1-creencias", theme=th, outdir="public/assets/figures")
