"""Clase 09 Fig 2: Utilidad logarítmica U(c) = ln(1+c) vs P1(c) y P2(c) (prima por riesgo)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, label, end_label, shade, gap_caps
)


def draw(theme):
    fig, ax = setup_eco(theme)
    c = np.linspace(-0.6, 0.8, 260)
    u = np.log(1.0 + c)
    p1 = c
    p2 = c - 0.5 * (c ** 2)

    shade(ax, c, u, p1, theme, "debt")
    ax.axhline(0, color=THEMES[theme]["edge"], lw=1.0)
    ax.axvline(0, color=THEMES[theme]["edge"], lw=1.0)
    ax.plot(c, u, color=ROLES["c1"], lw=2.7, zorder=4)
    ax.plot(c, p1, color=ROLES["c2"], lw=2.0, ls="--", zorder=3)
    ax.plot(c, p2, color=ROLES["budget"], lw=2.2, ls="-.", zorder=4)
    ax.plot(0, 0, "o", ms=7, color=accent(theme), zorder=5)

    c_gap = 0.6
    gap_caps(ax, c_gap, np.log(1.0 + c_gap), c_gap, accent(theme), cap=0.04, lw=2.0)
    label(ax, 0.36, 0.72, "|R₁(0.6)|", accent(theme), theme, ha="center", fontsize=10.5)

    end_label(ax, 0.82, p1[-1], "P₁(c) = c", ROLES["c2"], ha="left", fontsize=10.5)
    end_label(ax, 0.82, u[-1] + 0.05, "ln(1 + c)", ROLES["c1"], ha="left", fontsize=10.5)
    end_label(ax, 0.82, p2[-1] - 0.06, "P₂(c)", ROLES["budget"], ha="left", fontsize=10.5)

    ax.set_xlim(-0.65, 1.15)
    ax.set_ylim(-0.98, 0.96)
    pure_axes(ax, [-0.5, 0, 0.5], ["-0.5", "0", "0.5"], [-0.5, 0, 0.5], ["-0.5", "0", "0.5"], xlabel="c", ylabel="U(c)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c09-taylor-utilidad", theme=th, outdir=OUTDIR_MD)
