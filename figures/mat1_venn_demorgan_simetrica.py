"""Leyes de De Morgan (A U B)^c = A^c n B^c y diferencia simetrica A Delta B (Matematicas I, Clase 01C)."""
import sys
sys.path.insert(0, "figures")
from matplotlib.patches import Circle, Rectangle
from style import setup_grid, save, THEMES, TINTS, ROLES, label


def draw(theme):
    t = THEMES[theme]
    tints = TINTS[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(9.4, 4.3))
    fig.subplots_adjust(wspace=0.18)

    titles = ["(a) Ley de De Morgan: (A U B)^c = A^c n B^c", "(b) Diferencia simetrica: A Delta B"]
    for idx, ax in enumerate((ax1, ax2)):
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 7.2)
        ax.axis("off")
        label(ax, 5.0, 6.65, titles[idx], t["fg"], theme, ha="center", fontsize=10.2)

        cA, cB, r = (3.9, 3.2), (6.1, 3.2), 1.85
        bg = "#faf8f1" if theme == "light" else "#0a0f1a"

        if idx == 0:
            # Sombreado exterior (A U B)^c
            ax.add_patch(Rectangle((0.4, 0.4), 9.2, 5.6, facecolor=tints["save"], edgecolor=t["muted"], lw=1.6, zorder=1))
            ax.add_patch(Circle(cA, r, facecolor=bg, edgecolor=ROLES["c1"], lw=2.0, zorder=2))
            ax.add_patch(Circle(cB, r, facecolor=bg, edgecolor=ROLES["c2"], lw=2.0, zorder=2))
            ax.add_patch(Circle(cA, r, facecolor="none", edgecolor=ROLES["c1"], lw=2.0, zorder=4))
            label(ax, 8.85, 5.55, "U", t["muted"], theme, ha="right", fontsize=9.8)
        else:
            # A Delta B = (A U B) \ (A n B)
            ax.add_patch(Rectangle((0.4, 0.4), 9.2, 5.6, facecolor="none", edgecolor=t["muted"], lw=1.6, zorder=1))
            pA = Circle(cA, r, facecolor=tints["debt"], edgecolor=ROLES["c1"], lw=2.0, zorder=2)
            pB = Circle(cB, r, facecolor=tints["debt"], edgecolor=ROLES["c2"], lw=2.0, zorder=2)
            ax.add_patch(pA)
            ax.add_patch(pB)
            inter = Circle(cB, r, facecolor=bg, edgecolor="none", zorder=3)
            ax.add_patch(inter)
            inter.set_clip_path(pA)
            ax.add_patch(Circle(cA, r, facecolor="none", edgecolor=ROLES["c1"], lw=2.0, zorder=4))
            ax.add_patch(Circle(cB, r, facecolor="none", edgecolor=ROLES["c2"], lw=2.0, zorder=4))
            label(ax, 8.85, 5.55, "U", t["muted"], theme, ha="right", fontsize=9.8)

        label(ax, 2.75, 3.2, "A", ROLES["c1"], theme, ha="center", fontsize=10.5)
        label(ax, 7.25, 3.2, "B", ROLES["c2"], theme, ha="center", fontsize=10.5)

    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/venn-demorgan-simetrica", theme=th, outdir="public/assets/figures")
