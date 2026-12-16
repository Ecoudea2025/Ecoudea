"""Clase 05A Fig 1: Curva logística de Verhulst P(t) con punto de inflexión en K/2."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, project, label, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    # P(t) = K / (1 + A e^{-rt}) con K=10, r=1, P(0)=1 => A=9, inflexión en t* = ln(9) ≈ 2.197, P=5
    t_dom = np.linspace(0, 6.0, 260)
    K = 10.0
    P = K / (1.0 + 9.0 * np.exp(-t_dom))
    t_inf = np.log(9.0)

    ax.axhline(K, color=ROLES["c2"], lw=1.9, ls="--", zorder=2)
    ax.axhline(K / 2.0, color=THEMES[theme]["muted"], lw=1.2, ls=":", zorder=2)
    ax.plot(t_dom, P, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot(t_inf, K / 2.0, "o", ms=8, color=accent(theme), zorder=5)

    project(ax, t_inf, K / 2.0, theme)
    label(ax, t_inf + 0.2, K / 2.0 - 0.85, "Inflexión (t*, K/2)", accent(theme), theme, ha="left", fontsize=10.5)
    end_label(ax, 6.08, K, "Capacidad K", ROLES["c2"], ha="left", fontsize=10.5)
    end_label(ax, 6.08, P[-1] - 0.85, "P(t)", ROLES["c1"], ha="left", fontsize=10.5)

    ax.set_xlim(-0.1, 7.6)
    ax.set_ylim(-0.3, 11.4)
    pure_axes(ax, [0, t_inf, 4, 6], ["0", "t*", "4", "6"], [0, 5, 10], ["0", "K/2", "K"], xlabel="t", ylabel="P(t)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c05a-logistica-verhulst", theme=th, outdir=OUTDIR_MD)
