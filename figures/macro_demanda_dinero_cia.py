"""Demanda de dinero Md(P, y, R) en el modelo CIA. Clase 23."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, OUTDIR_MD, label, end_label, pure_axes


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.8))
    t = THEMES[theme]
    M = np.linspace(0, 9.5, 200)

    # P = M / L -> mayor L (mayor y) => menor pendiente; mayor R (menor L) => mayor pendiente
    p_base = 0.55 * M
    p_high_R = 0.85 * M
    p_high_y = 0.36 * M

    ax.plot(M, p_base, color=ROLES["c1"], lw=2.6)
    ax.plot(M, p_high_R, color=ROLES["alt"], lw=2.2, ls="--")
    ax.plot(M, p_high_y, color=ROLES["budget"], lw=2.2, ls="--")

    end_label(ax, 6.6, 0.85 * 6.6 + 0.25, "Md(P, y, R')  [R' > R]", ROLES["alt"], ha="left")
    end_label(ax, 9.5, 0.55 * 9.5 + 0.20, "Md(P, y, R)", ROLES["c1"], ha="left")
    end_label(ax, 9.5, 0.36 * 9.5 - 0.35, "Md(P, y', R)  [y' > y]", ROLES["budget"], ha="left")

    # Comparacion a P fijo = 3.5
    P0 = 3.5
    ax.axhline(P0, color=t["muted"], lw=1.2, ls=(0, (3, 3)))
    label(ax, 0.2, P0 + 0.22, "P₀", t["muted"], theme, fontsize=10.5, ha="left")

    m_r = P0 / 0.85
    m_b = P0 / 0.55
    m_y = P0 / 0.36
    for mx, col in [(m_r, ROLES["alt"]), (m_b, ROLES["c1"]), (m_y, ROLES["budget"])]:
        ax.plot(mx, P0, "o", ms=6.5, color=col, zorder=5)

    ax.annotate("", xy=(m_r + 0.15, P0 - 0.35), xytext=(m_b - 0.15, P0 - 0.35),
                arrowprops=dict(arrowstyle="->", color=ROLES["alt"], lw=1.7))
    label(ax, 0.5 * (m_r + m_b), P0 - 0.72, "↑ R", ROLES["alt"], theme, fontsize=10)

    ax.annotate("", xy=(m_y - 0.15, P0 - 0.35), xytext=(m_b + 0.15, P0 - 0.35),
                arrowprops=dict(arrowstyle="->", color=ROLES["budget"], lw=1.7))
    label(ax, 0.5 * (m_b + m_y), P0 - 0.72, "↑ y", ROLES["budget"], theme, fontsize=10)

    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 6.4)
    pure_axes(ax, [0], ["0"], [0], ["0"], xlabel="M", ylabel="P")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/demanda-dinero-cia", theme=th, outdir=OUTDIR_MD)
