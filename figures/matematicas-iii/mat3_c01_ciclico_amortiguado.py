"""Clase 01 Fig 2: Flujo cíclico amortiguado y = e^{-0.2t} cos(2t) con envolvente."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t_dom = np.linspace(0, 12, 500)
    env = np.exp(-0.2 * t_dom)
    y = env * np.cos(2.0 * t_dom)

    shade(ax, t_dom, 0.0, y, theme, "save", where=(y >= 0))
    shade(ax, t_dom, 0.0, y, theme, "debt", where=(y <= 0))

    ax.axhline(0, color=THEMES[theme]["edge"], lw=1.0)
    ax.plot(t_dom, env, color=ROLES["c2"], lw=1.7, ls="--")
    ax.plot(t_dom, -env, color=ROLES["c2"], lw=1.7, ls="--")
    ax.plot(t_dom, y, color=ROLES["c1"], lw=2.5)

    end_label(ax, 12.15, env[-1] + 0.12, "+e^(−0.2t)", ROLES["c2"], ha="left", fontsize=11)
    end_label(ax, 12.15, -env[-1] - 0.14, "−e^(−0.2t)", ROLES["c2"], ha="left", fontsize=11)
    label(ax, 2.2, 0.92, "y(t) = e^(−0.2t) cos(2t)", ROLES["c1"], theme, ha="left", fontsize=11)
    label(ax, 3.14, 0.18, "+", ROLES["budget"], theme, ha="center", fontsize=12)
    label(ax, 1.57, -0.35, "−", ROLES["c2"], theme, ha="center", fontsize=12)

    ax.set_xlim(0, 14.8)
    ax.set_ylim(-1.18, 1.22)
    pure_axes(ax, [0, 4, 8, 12], ["0", "4", "8", "12"], [-1, 0, 1], ["-1", "0", "1"], xlabel="t", ylabel="y(t)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c01-ciclico-amortiguado", theme=th, outdir=OUTDIR_MD)
