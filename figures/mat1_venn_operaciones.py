"""Operaciones con conjuntos en diagramas de Venn 2x2 (Matematicas I, Clase 01)."""
import sys
sys.path.insert(0, "figures")
from matplotlib.patches import Circle, Rectangle
import matplotlib.pyplot as plt
from style import THEMES, TINTS, ROLES, PALETTE, save, label


def draw(theme):
    t = THEMES[theme]
    tints = TINTS[theme]
    fig, axes = plt.subplots(2, 2, figsize=(8.2, 5.4), facecolor="none")
    fig.subplots_adjust(hspace=0.22, wspace=0.14)

    titles = ["(a) Union A U B", "(b) Interseccion A n B", "(c) Diferencia A - B", "(d) Tres conjuntos (A n B) - C"]
    for idx, ax in enumerate(axes.flat):
        ax.set_facecolor("none")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 7)
        ax.axis("off")

        # Rectangulo universal U
        rect = Rectangle((0.4, 0.4), 9.2, 5.6, facecolor="none", edgecolor=t["muted"], lw=1.6, zorder=1)
        ax.add_patch(rect)
        label(ax, 9.2, 5.6, "U", t["muted"], theme, ha="right", fontsize=9.5)
        label(ax, 5.0, 6.45, titles[idx], t["fg"], theme, ha="center", fontsize=10.2)

        if idx < 3:
            cA = (3.9, 3.2)
            cB = (6.1, 3.2)
            r = 1.85
            if idx == 0:  # Union
                ax.add_patch(Circle(cA, r, facecolor=tints["save"], edgecolor=ROLES["c1"], lw=2.0, zorder=2))
                ax.add_patch(Circle(cB, r, facecolor=tints["save"], edgecolor=ROLES["c2"], lw=2.0, zorder=2))
                ax.add_patch(Circle(cA, r, facecolor="none", edgecolor=ROLES["c1"], lw=2.0, zorder=4))
            elif idx == 1:  # Interseccion (usamos clip_path para interseccion exacta)
                pA = Circle(cA, r, facecolor="none", edgecolor=ROLES["c1"], lw=2.0, zorder=4)
                pB = Circle(cB, r, facecolor="none", edgecolor=ROLES["c2"], lw=2.0, zorder=4)
                ax.add_patch(pA)
                ax.add_patch(pB)
                inter = Circle(cB, r, facecolor=tints["debt"], edgecolor="none", zorder=2)
                ax.add_patch(inter)
                inter.set_clip_path(pA)
            else:  # Diferencia A - B
                ax.add_patch(Circle(cA, r, facecolor=tints["excl"], edgecolor=ROLES["c1"], lw=2.0, zorder=2))
                ax.add_patch(Circle(cB, r, facecolor="none", edgecolor=ROLES["c2"], lw=2.0, zorder=3))
                ax.add_patch(Circle(cA, r, facecolor="none", edgecolor=ROLES["c1"], lw=2.0, zorder=4))
            label(ax, 2.7, 3.2, "A", ROLES["c1"], theme, ha="center", fontsize=10.5)
            label(ax, 7.3, 3.2, "B", ROLES["c2"], theme, ha="center", fontsize=10.5)
        else:
            cA = (3.8, 3.7)
            cB = (6.2, 3.7)
            cC = (5.0, 2.15)
            r = 1.55
            pA = Circle(cA, r, facecolor="none", edgecolor=ROLES["c1"], lw=1.9, zorder=4)
            pB = Circle(cB, r, facecolor="none", edgecolor=ROLES["c2"], lw=1.9, zorder=4)
            pC = Circle(cC, r, facecolor="none", edgecolor=ROLES["alt"], lw=1.9, zorder=3)
            ax.add_patch(pA)
            ax.add_patch(pB)
            inter = Circle(cB, r, facecolor=tints["save"], edgecolor="none", zorder=2)
            ax.add_patch(inter)
            inter.set_clip_path(pA)
            ax.add_patch(pC)
            ax.add_patch(Circle(cA, r, facecolor="none", edgecolor=ROLES["c1"], lw=1.9, zorder=4))
            ax.add_patch(Circle(cB, r, facecolor="none", edgecolor=ROLES["c2"], lw=1.9, zorder=4))
            label(ax, 2.7, 4.3, "A", ROLES["c1"], theme, ha="center", fontsize=10.0)
            label(ax, 7.3, 4.3, "B", ROLES["c2"], theme, ha="center", fontsize=10.0)
            label(ax, 5.0, 1.25, "C", ROLES["alt"], theme, ha="center", fontsize=10.0)

    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/venn-operaciones", theme=th, outdir="public/assets/figures")
