"""Diagrama de Venn aplicado al Problema 2 del Parcial 1 (Matematicas I, Practica 01)."""
import sys
sys.path.insert(0, "figures")
from matplotlib.patches import Circle, Rectangle
from style import setup_eco, save, THEMES, TINTS, ROLES, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.6))
    t = THEMES[theme]
    tints = TINTS[theme]

    ax.add_patch(Rectangle((0.5, 0.5), 9.0, 5.5, facecolor="none", edgecolor=t["muted"], lw=1.8, zorder=1))
    ax.add_patch(Circle((3.8, 3.2), 1.9, facecolor=tints["save"], edgecolor=ROLES["c1"], lw=2.2, zorder=2))
    ax.add_patch(Circle((6.0, 3.2), 1.9, facecolor=tints["debt"], edgecolor=ROLES["c2"], lw=2.2, zorder=2))
    ax.add_patch(Circle((3.8, 3.2), 1.9, facecolor="none", edgecolor=ROLES["c1"], lw=2.2, zorder=4))

    label(ax, 0.8, 5.75, "n(U) = 120", t["fg"], theme, ha="left", fontsize=10.2)
    label(ax, 3.6, 5.42, "Estadistica (E)", ROLES["c1"], theme, ha="center", fontsize=10.2)
    label(ax, 6.4, 5.42, "Matematicas (M)", ROLES["c2"], theme, ha="center", fontsize=10.2)

    label(ax, 3.0, 3.2, "50", ROLES["c1"], theme, ha="center", fontsize=13.0)
    label(ax, 4.9, 3.2, "25", accent(theme), theme, ha="center", fontsize=13.0)
    label(ax, 6.8, 3.2, "30", ROLES["c2"], theme, ha="center", fontsize=13.0)
    label(ax, 8.6, 1.05, "15", t["muted"], theme, ha="center", fontsize=11.5)

    ax.set_xlim(0.2, 9.8)
    ax.set_ylim(0.2, 6.3)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/practica1-venn", theme=th, outdir="public/assets/figures")
