"""Práctica 01 Fig 1: Flujo nominal R(t)=200t vs descontado f(t)=200t e^{-0.06t} en [0,5]."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t_dom = np.linspace(0, 5, 220)
    nom = 200.0 * t_dom
    desc = 200.0 * t_dom * np.exp(-0.06 * t_dom)

    shade(ax, t_dom, 0.0, desc, theme, "excl")
    ax.plot(t_dom, nom, color=THEMES[theme]["muted"], lw=2.0, ls="--")
    ax.plot(t_dom, desc, color=ROLES["c1"], lw=2.6)

    label(ax, 3.25, 250.0, "VP = ∫₀⁵ 200t e^(−0.06t) dt", ROLES["c1"], theme, ha="center", fontsize=10.5)
    end_label(ax, 5.1, nom[-1], "R(t) = 200t", THEMES[theme]["muted"], ha="left", fontsize=10.5)
    end_label(ax, 5.1, desc[-1], "200t e^(−0.06t)", ROLES["c1"], ha="left", fontsize=10.5)

    ax.set_xlim(0, 6.7)
    ax.set_ylim(0, 1120)
    pure_axes(ax, [0, 1, 2, 3, 4, 5], ["0", "1", "2", "3", "4", "5"], [0, 500, 1000], ["0", "500", "1000"], xlabel="t (años)", ylabel="Flujo")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p01-flujo-descontado", theme=th, outdir=OUTDIR_MD)
