"""Diagnóstico visual de supuestos sobre residuales (e_i vs ŷ_i):
Modelo válido vs Falta de linealidad vs Heterocedasticidad. Clase 19."""
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib.pyplot as plt
from style import save, ROLES, THEMES, accent


def draw(theme):
    t = THEMES[theme]
    plt.rcParams["svg.hashsalt"] = "ecoudea"
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "DejaVu Sans"],
        "font.size": 10.5,
        "axes.edgecolor": t["muted"],
        "axes.labelcolor": t["fg"],
        "text.color": t["fg"],
        "xtick.color": t["muted"],
        "ytick.color": t["muted"],
        "grid.color": t["grid"],
        "grid.alpha": 0.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 1.0,
    })

    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.4), sharey=True)
    fig.patch.set_alpha(0.0)
    fig.subplots_adjust(wspace=0.14, top=0.82)

    rng = np.random.default_rng(42)
    x = np.linspace(1.0, 9.0, 28)

    # Panel 1: Supuestos válidos (nube aleatoria alrededor de 0)
    e1 = rng.normal(0.0, 0.55, size=len(x))
    # Panel 2: No linealidad (patrón parabólico sistemático)
    e2 = -0.14 * (x - 5.0) ** 2 + 1.15 + rng.normal(0.0, 0.22, size=len(x))
    # Panel 3: Heterocedasticidad (dispersión creciente en abanico)
    e3 = rng.normal(0.0, 0.14 * x, size=len(x))

    panels = [
        ("A. Modelo válido", e1, accent(theme), None),
        ("B. No linealidad", e2, ROLES["c2"], -0.14 * (x - 5.0) ** 2 + 1.15),
        ("C. Heterocedasticidad", e3, ROLES["alt"], None),
    ]

    for idx, (ax, (title, err, col, trend)) in enumerate(zip(axes, panels)):
        ax.set_facecolor("none")
        ax.grid(True, linestyle="--", linewidth=0.6)
        ax.axhline(0.0, color=t["muted"], lw=1.3, ls="--", zorder=1)
        ax.plot(x, err, "o", ms=5.5, color=col, zorder=4)

        if trend is not None:
            ax.plot(x, trend, color=ROLES["c2"], lw=2.0, zorder=3)
        if idx == 2:
            # Envolvente de abanico mostrando varianza creciente
            ax.plot(x, 0.28 * x, color=ROLES["alt"], lw=1.4, ls=":", zorder=2)
            ax.plot(x, -0.28 * x, color=ROLES["alt"], lw=1.4, ls=":", zorder=2)

        ax.set_title(title, fontsize=11, fontweight="bold", color=t["fg"], pad=10)
        ax.set_xticks([])
        ax.set_yticks([0.0])
        if idx == 0:
            ax.set_yticklabels(["0"], fontsize=11, fontweight="bold")
            ax.set_ylabel("eᵢ", fontsize=11.5, fontweight="bold", labelpad=8)
        ax.set_xlabel("ŷᵢ", fontsize=11, fontweight="bold", labelpad=6)
        ax.set_xlim(0.4, 9.6)
        ax.set_ylim(-2.6, 2.6)

    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "estadistica/supuestos-residuales", theme=th, outdir="public/assets/figures")
