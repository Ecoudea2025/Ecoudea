"""Práctica 02 Fig 1: Integral impropia convergente de f(t) = (t+2)e^{-0.5t} con I = 8."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t_dom = np.linspace(0, 16, 300)
    y = (t_dom + 2.0) * np.exp(-0.5 * t_dom)

    shade(ax, t_dom, 0.0, y, theme, "excl")
    ax.axhline(0, color=THEMES[theme]["edge"], lw=1.0)
    ax.plot(t_dom, y, color=ROLES["c1"], lw=2.6)
    ax.plot(0.0, 2.0, "o", ms=7.5, color=accent(theme), zorder=5)

    label(ax, 3.8, 1.25, "I = ∫₀^∞ (t+2)e^(−0.5t) dt = 8", ROLES["c1"], theme, ha="left", fontsize=11)
    label(ax, 0.35, 2.12, "Máx (0, 2)", accent(theme), theme, ha="left", fontsize=10.5)
    end_label(ax, 16.25, y[-1] + 0.14, "f(t)", ROLES["c1"], ha="left", fontsize=11)

    ax.set_xlim(-0.4, 17.8)
    ax.set_ylim(-0.12, 2.48)
    pure_axes(ax, [0, 4, 8, 12, 16], ["0", "4", "8", "12", "16"], [0, 1, 2], ["0", "1", "2"], xlabel="t", ylabel="f(t)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/p02-impropia-lhopital", theme=th, outdir=OUTDIR_MD)
