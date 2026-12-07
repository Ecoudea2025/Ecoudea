"""Clase 04A Fig 1: Jerarquía asintótica ln(x) << x << e^{0.5x} en L'Hôpital."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, end_label, label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(1.0, 6.0, 260)
    y_exp = np.exp(0.5 * x)
    y_lin = x
    y_ln = np.log(x)

    ax.plot(x, y_exp, color=ROLES["c1"], lw=2.7, zorder=4)
    ax.plot(x, y_lin, color=ROLES["c2"], lw=2.3, ls="--", zorder=3)
    ax.plot(x, y_ln, color=ROLES["budget"], lw=2.3, zorder=3)

    end_label(ax, 6.08, y_exp[-1], "e^(0.5x)", ROLES["c1"], ha="left", fontsize=11)
    end_label(ax, 6.08, y_lin[-1], "x", ROLES["c2"], ha="left", fontsize=11)
    end_label(ax, 6.08, y_ln[-1], "ln x", ROLES["budget"], ha="left", fontsize=11)
    label(ax, 3.2, 11.5, "ln x ≪ x ≪ e^(0.5x)", THEMES[theme]["fg"], theme, ha="center", fontsize=11)

    ax.set_xlim(0.8, 7.2)
    ax.set_ylim(-0.5, 21.5)
    pure_axes(ax, [1, 2, 4, 6], ["1", "2", "4", "6"], [0, 5, 10, 15, 20], ["0", "5", "10", "15", "20"], xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c04a-tasas-lhopital", theme=th, outdir=OUTDIR_MD)
