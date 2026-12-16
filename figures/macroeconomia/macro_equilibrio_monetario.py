"""Equilibrio en el mercado monetario Ms = Md y neutralidad. Clase 23."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, OUTDIR_MD, label, end_label, pure_axes


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.8))
    t = THEMES[theme]
    M = np.linspace(0, 9.5, 200)
    slope = 0.52
    ax.plot(M, slope * M, color=ROLES["c1"], lw=2.6)
    end_label(ax, 9.65, slope * 9.5, "Md(Y, R)", ROLES["c1"], ha="left")

    M0, M1 = 4.2, 7.2
    P0, P1 = slope * M0, slope * M1

    ax.axvline(M0, color=ROLES["budget"], lw=2.4)
    ax.axvline(M1, color=ROLES["alt"], lw=2.4, ls="--")
    label(ax, M0 + 0.18, 5.55, "M₀ˢ", ROLES["budget"], theme, fontsize=11, ha="left")
    label(ax, M1 + 0.18, 5.55, "M₁ˢ", ROLES["alt"], theme, fontsize=11, ha="left")

    ax.plot(M0, P0, "o", ms=7, color=ROLES["budget"], zorder=5)
    ax.plot(M1, P1, "o", ms=7, color=ROLES["alt"], zorder=5)
    ax.plot([0, M0], [P0, P0], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax.plot([0, M1], [P1, P1], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    label(ax, -0.25, P0, "P₀*", ROLES["budget"], theme, fontsize=11, ha="right")
    label(ax, -0.25, P1, "P₁*", ROLES["alt"], theme, fontsize=11, ha="right")

    ax.annotate("", xy=(M1 - 0.15, 0.8), xytext=(M0 + 0.15, 0.8),
                arrowprops=dict(arrowstyle="->", color=ROLES["alt"], lw=1.8))
    label(ax, 0.5 * (M0 + M1), 1.18, "ΔM > 0", ROLES["alt"], theme, fontsize=10)

    ax.set_xlim(0, 11.4)
    ax.set_ylim(0, 6.0)
    pure_axes(ax, [0], ["0"], [0], ["0"], xlabel="M", ylabel="P")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/equilibrio-monetario", theme=th, outdir=OUTDIR_MD)
