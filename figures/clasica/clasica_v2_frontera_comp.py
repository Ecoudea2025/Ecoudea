"""Economía Clásica M2 Fig 3: Frontera salario-beneficio (gamma <0, =0, >0) y Ejemplo 11."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import (
    THEMES, ROLES, OUTDIR_MD, save, accent, pure_axes, label, end_label, project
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

    # Panel izquierdo: tres curvaturas según signo de gamma
    ax1.set_facecolor("none")
    ax1.grid(True, linestyle="--", linewidth=0.75)
    r = np.linspace(0, 1.0, 200)
    ax1.plot(r, 1.0 - r, color=ROLES["budget"], lw=2.2, ls="--")
    ax1.plot(r, np.sqrt(np.maximum(0, 1.0 - r)), color=ROLES["c1"], lw=2.5)
    ax1.plot(r, (1.0 - r) ** 1.8, color=ROLES["c2"], lw=2.5)

    label(ax1, 0.56, 0.74, "γ < 0 (cóncava)", ROLES["c1"], theme, ha="left", fontsize=10)
    label(ax1, 0.35, 0.68, "γ = 0", ROLES["budget"], theme, ha="right", fontsize=10)
    label(ax1, 0.38, 0.25, "γ > 0 (convexa)", ROLES["c2"], theme, ha="left", fontsize=10)
    ax1.set_xlim(0, 1.08)
    ax1.set_ylim(0, 1.12)
    ax1.set_title("Curvatura de la frontera w − r", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax1, [0, 1], ["0", "R"], [0, 1], ["0", "Ŵ"], xlabel="r", ylabel="w")

    # Panel derecho: Ejemplo 11 con W_hat = 17.88, R = 1.565, subsistencia w_min = 13.23 -> r_ef = 0.555
    ax2.set_facecolor("none")
    ax2.grid(True, linestyle="--", linewidth=0.75)
    r2 = np.linspace(0, 1.565, 200)
    # Curva suave que pasa por (0, 17.88), (0.555, 13.23), (1.565, 0)
    w2 = 17.88 * (1.0 - r2 / 1.565) ** 0.72
    w_sub = 13.23
    r_ef = 1.565 * (1.0 - (w_sub / 17.88) ** (1.0 / 0.72))

    ax2.axhline(w_sub, color="#e11d48", lw=1.8, ls="--")
    ax2.plot(r2, w2, color=ROLES["c1"], lw=2.7)
    ax2.plot(r_ef, w_sub, "o", ms=7.5, color=accent(theme), zorder=5)
    project(ax2, r_ef, w_sub, theme)
    label(ax2, r_ef + 0.06, w_sub + 1.2, f"r*ef = {r_ef*100:.1f}%", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax2, 1.52, w_sub - 1.3, "w_min = 13.23", "#e11d48", theme, ha="right", fontsize=10)

    ax2.set_xlim(0, 1.72)
    ax2.set_ylim(0, 20.0)
    ax2.set_title("Ejemplo 11: Límite de subsistencia", fontsize=12, fontweight="bold", pad=8)
    pure_axes(ax2, [0, r_ef, 1.565], ["0", "r*ef", "R=1.565"], [0, w_sub, 17.88], ["0", "13.23", "17.88"], xlabel="r", ylabel="w")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-frontera-composiciones", theme=th, outdir=OUTDIR_MD)
