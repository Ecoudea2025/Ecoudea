"""Recta real graduada e inclusion de conjuntos N c Z c Q c R (Matematicas I, Clase 02)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from matplotlib.patches import FancyBboxPatch
from style import setup_eco, save, ROLES, THEMES, TINTS, accent, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.4, 4.4))
    t = THEMES[theme]
    tints = TINTS[theme]

    # Parte superior: diagrama de inclusion N c Z c Q c R
    boxes = [
        (0.6, 4.1, 8.8, 3.2, "R (Reales)", tints["save"], ROLES["budget"], 9.1),
        (0.9, 4.4, 6.6, 2.5, "Q (Racionales)", tints["debt"], ROLES["c2"], 7.2),
        (1.2, 4.7, 4.3, 1.9, "Z (Enteros)", tints["excl"], ROLES["c1"], 5.2),
        (1.5, 5.0, 2.1, 1.3, "N", tints["loss"], ROLES["alt"], 2.55),
    ]
    for x, y, w, h, txt, fc, ec, tx in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.18",
                                    facecolor=fc, edgecolor=ec, lw=1.8, zorder=2))
        label(ax, tx, y + h - 0.35, txt, ec, theme, ha="right" if txt != "N" else "center", fontsize=9.8)

    label(ax, 8.35, 5.3, "Irracionales\nsqrt(2), e, pi", ROLES["budget"], theme, ha="center", fontsize=9.2)

    # Parte inferior: recta real de -3 a 4 mapeada a x in [0.8, 9.2]
    def mx(val):
        return 0.8 + (val + 3.0) * (8.4 / 7.0)

    y_line = 2.0
    ax.plot([0.5, 9.5], [y_line, y_line], color=t["fg"], lw=2.2, zorder=3)
    for k in range(-3, 5):
        xk = mx(k)
        ax.plot([xk, xk], [y_line - 0.18, y_line + 0.18], color=t["fg"], lw=1.6, zorder=3)
        label(ax, xk, y_line - 0.55, str(k), t["fg"], theme, ha="center", fontsize=9.8)

    pts = [
        (-1.5, "-3/2", ROLES["c2"], 0.85),
        (0.25, "0.25", ROLES["c2"], 0.85),
        (np.sqrt(2), "sqrt(2)", accent(theme), 1.35),
        (np.e, "e", accent(theme), 0.85),
        (np.pi, "pi", accent(theme), 1.35),
    ]
    for val, txt, col, dy in pts:
        xv = mx(val)
        ax.plot([xv, xv], [y_line, y_line + dy - 0.22], color=col, lw=1.4, ls=":", zorder=2)
        ax.plot(xv, y_line, "o", ms=8, color=col, zorder=5)
        label(ax, xv, y_line + dy, txt, col, theme, ha="center", fontsize=9.8)

    ax.set_xlim(0.2, 9.8)
    ax.set_ylim(0.8, 7.8)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/recta-real", theme=th, outdir="public/assets/figures")
