"""Paradoja de Condorcet y ciclo mayoritario"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/condorcet-ciclo-arrow"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.8))
    ax.axis("off")
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.2)

    pts = {"A": (5.0, 5.0), "B": (2.2, 1.5), "C": (7.8, 1.5)}
    labels = {"A": r"Opción A" + "\n" + r"(Parque)", "B": r"Opción B" + "\n" + r"(Biblioteca)", "C": r"Opción C" + "\n" + r"(Metro)"}
    cols = {"A": ROLES["c1"], "B": ROLES["c2"], "C": ROLES["budget"]}

    for k, (x, y) in pts.items():
        ax.scatter([x], [y], s=1400, color=cols[k], zorder=5)
        ax.text(x, y, k, ha="center", va="center", fontsize=14, fontweight="bold", color=("#ffffff" if theme == "light" else "#0f172a"), zorder=6)
        dy = 0.65 if k == "A" else -0.75
        ax.text(x, y + dy, labels[k], ha="center", va="center", fontsize=9.5, fontweight="bold", color=t["fg"], bbox=halo(theme))

    kw = dict(arrowstyle="->", lw=2.4, color="#e11d48", mutation_scale=16, connectionstyle="arc3,rad=0.14")
    ax.annotate("", xy=(2.5, 2.05), xytext=(4.55, 4.55), arrowprops=kw)
    ax.annotate("", xy=(7.15, 1.45), xytext=(2.85, 1.45), arrowprops=kw)
    ax.annotate("", xy=(5.45, 4.55), xytext=(7.5, 2.05), arrowprops=kw)

    ax.text(1.85, 3.6, "A vence a B (2 a 1)", ha="center", fontsize=9, fontweight="bold", color="#e11d48", bbox=halo(theme))
    ax.text(5.0, 0.95, "B vence a C (2 a 1)", fontsize=9, fontweight="bold", color="#e11d48", ha="center", bbox=halo(theme))
    ax.text(8.15, 3.6, "C vence a A (2 a 1)", ha="center", fontsize=9, fontweight="bold", color="#e11d48", bbox=halo(theme))

    ax.text(5.0, 2.65, r"Ciclo intransitivo:" + "\n" + r"$A \succ B \succ C \succ A$", ha="center", va="center",
            fontsize=10, fontweight="bold", color=accent(theme), bbox=halo(theme))
    fig.suptitle("Paradoja de Condorcet: preferencias individuales racionales, mayoría cíclica", fontsize=12, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
