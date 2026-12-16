"""Economía Clásica M2 Fig 6: Regímenes Torrens-BBK y trayectoria oscilante y_t B^{-1}."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, OUTDIR_MD, save, accent, pure_axes, label, end_label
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

    # Panel izquierdo: tasas sectoriales r1 vs r2 en 4 regímenes
    ax1.set_facecolor("none")
    ax1.grid(True, axis="y", linestyle="--", linewidth=0.75)
    reg = ["Torr.\nDes.", "Torr.\nNat.", "BBK\nConc.", "BBK\nHom."]
    x = np.arange(4)
    r1 = [0.22, 0.36, 0.28, 0.36]
    r2 = [0.48, 0.36, 0.41, 0.36]
    ax1.bar(x - 0.18, [v * 100 for v in r1], width=0.34, color=ROLES["c1"], zorder=3)
    ax1.bar(x + 0.18, [v * 100 for v in r2], width=0.34, color=ROLES["c2"], zorder=3)
    ax1.axhline(36.0, color=accent(theme), lw=1.6, ls="--", zorder=4)
    label(ax1, 3.35, 39.5, "r* = 36%", accent(theme), theme, ha="right", fontsize=10)
    ax1.set_xlim(-0.55, 3.6)
    ax1.set_ylim(0, 56)
    ax1.set_title("Tasas r₁ (azul) vs r₂ (ámbar)", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [0, 1, 2, 3], reg, [0, 20, 36, 50], ["0%", "20%", "36%", "50%"], xlabel="", ylabel="Tasa (%)")

    # Panel derecho: trayectoria oscilante de y1/y2 bajo y_{t+1} = y_t B^{-1} frente a 8.31
    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    ts = np.arange(0, 9)
    # Oscilación divergente/inestable típica alrededor de la proporción homotética 8.31
    ratio = 8.31 + 0.8 * ((-1.25) ** ts)
    ax2.axhline(8.31, color=accent(theme), lw=1.9, ls="--", zorder=2)
    ax2.plot(ts, ratio, "o-", color=ROLES["c1"], lw=2.3, ms=5.5, zorder=4)
    end_label(ax2, 8.2, 8.31, "Eq. 8.31", accent(theme), ha="left", fontsize=10.5)
    ax2.set_xlim(-0.3, 9.8)
    ax2.set_ylim(2.5, 14.5)
    ax2.set_title("Trayectoria y₁ₜ / y₂ₜ (yₜ₊₁ = yₜ B⁻¹)", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [0, 2, 4, 6, 8], ["0", "2", "4", "6", "8"], [4, 8.31, 12], ["4", "8.31", "12"], xlabel="Período t", ylabel="y₁ₜ / y₂ₜ")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-torrens-bbk", theme=th, outdir=OUTDIR_MD)
