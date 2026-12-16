"""Economía Clásica M2 Fig 2: Descomposición física (yA, yls, E) y B = A + ls."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from style import (
    THEMES, ROLES, OUTDIR_MD, save, accent, pure_axes, label
)


def draw(theme):
    t = THEMES[theme]
    plt.rcParams["svg.hashsalt"] = "ecoudea"
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "DejaVu Sans"],
        "font.size": 11,
        "axes.edgecolor": t["edge"],
        "axes.labelcolor": t["fg"],
        "text.color": t["fg"],
        "xtick.color": t["fg"],
        "ytick.color": t["fg"],
        "grid.color": t["grid"],
        "grid.alpha": 0.65,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 1.3,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3))
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.28, top=0.86)

    # Panel izquierdo: Barras apiladas Trigo (y1=500: yA=280, yls=100, E=120) y Hierro (y2=50: yA=25, yls=0, E=25) normalizadas en %
    ax1.set_facecolor("none")
    ax1.grid(True, axis="y", linestyle="--", linewidth=0.75)
    sectors = ["Trigo (y₁)", "Hierro (y₂)"]
    x = np.array([0, 1])
    ya = np.array([56.0, 50.0])
    yls = np.array([20.0, 0.0])
    exc = np.array([24.0, 50.0])

    ax1.bar(x, ya, width=0.45, color=ROLES["c1"], zorder=3)
    ax1.bar(x, yls, bottom=ya, width=0.45, color=ROLES["c2"], zorder=3)
    ax1.bar(x, exc, bottom=ya + yls, width=0.45, color=ROLES["budget"], zorder=3)

    label(ax1, 0, 28.0, "yA (56%)", "#ffffff", theme, ha="center", fontsize=9.5)
    label(ax1, 0, 66.0, "yls (20%)", "#ffffff", theme, ha="center", fontsize=9.5)
    label(ax1, 0, 88.0, "E (24%)", "#ffffff", theme, ha="center", fontsize=9.5)
    label(ax1, 1, 25.0, "yA (50%)", "#ffffff", theme, ha="center", fontsize=9.5)
    label(ax1, 1, 75.0, "E (50%)", "#ffffff", theme, ha="center", fontsize=9.5)

    ax1.set_xlim(-0.55, 1.55)
    ax1.set_ylim(0, 112)
    ax1.set_title("Descomposición del producto", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [0, 1], sectors, [0, 50, 100], ["0%", "50%", "100%"], xlabel="", ylabel="Participación")

    # Panel derecho: Estructura B = A + ls y condición Perron-Frobenius
    ax2.set_facecolor("none")
    ax2.axis("off")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.set_title("Viabilidad de Perron–Frobenius", fontsize=12, fontweight="bold", pad=8)

    bg_box = "#faf8f1" if theme == "light" else "#0f172a"
    boxes = [
        (0.6, 6.4, 8.8, 2.2, "Matriz Sociotécnica:  B = A + l·s\n(Insumos materiales + Subsistencias)", ROLES["c1"]),
        (0.6, 3.4, 8.8, 2.0, "Autovalor dominante:  λ*(B) < 1\n⇔  (I − B)⁻¹ ≥ 0  (Leontief)", accent(theme)),
        (0.6, 0.6, 8.8, 1.8, "Excedente positivo:  E = y(I − B) > 0\nTasa máxima de ganancia: R = (1 − λ*)/λ*", ROLES["budget"]),
    ]
    for bx, by, bw, bh, txt, col in boxes:
        r = patches.FancyBboxPatch((bx, by), bw, bh, boxstyle="round,pad=0.1,rounding_size=0.18", facecolor=bg_box, edgecolor=col, lw=2.0)
        ax2.add_patch(r)
        label(ax2, bx + bw / 2, by + bh / 2, txt, col, theme, ha="center", fontsize=10)
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-flujo-matrices", theme=th, outdir=OUTDIR_MD)
