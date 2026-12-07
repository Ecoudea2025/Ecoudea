"""Economía Clásica M2 Práctica 1 Fig 1: Descomposición física de Maíz y Acero."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, OUTDIR_MD, pure_axes, label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    # Punto 1: Maíz y1=500 -> yA=280 (56%), yls=80 (16%), E=140 (28%)
    # Acero y2=50 -> yA=30 (60%), yls=0 (0%), E=20 (40%)
    x = np.array([0, 1])
    ya = np.array([56.0, 60.0])
    yls = np.array([16.0, 0.0])
    exc = np.array([28.0, 40.0])

    ax.bar(x, ya, width=0.45, color=ROLES["c1"], zorder=3)
    ax.bar(x, yls, bottom=ya, width=0.45, color=ROLES["c2"], zorder=3)
    ax.bar(x, exc, bottom=ya + yls, width=0.45, color=ROLES["budget"], zorder=3)

    label(ax, 0, 28.0, "yA (56%)", "#ffffff", theme, ha="center", fontsize=10)
    label(ax, 0, 64.0, "yls (16%)", "#ffffff", theme, ha="center", fontsize=10)
    label(ax, 0, 86.0, "E (28%)", "#ffffff", theme, ha="center", fontsize=10)
    label(ax, 1, 30.0, "yA (60%)", "#ffffff", theme, ha="center", fontsize=10)
    label(ax, 1, 80.0, "E (40%)", "#ffffff", theme, ha="center", fontsize=10)

    ax.set_xlim(-0.55, 1.55)
    ax.set_ylim(0, 112)
    pure_axes(ax, [0, 1], ["Maíz (y₁ = 500)", "Acero (y₂ = 50)"], [0, 50, 100], ["0%", "50%", "100%"], xlabel="", ylabel="Composición física")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-p1-descomposicion", theme=th, outdir=OUTDIR_MD)
