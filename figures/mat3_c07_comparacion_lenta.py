"""Clase 07 Fig 2: Comparación engañosa en términos finitos: 1/(x ln x) vs 1/x^1.0001."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    label, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.geomspace(3.0, 5000.0, 300)
    y_div = 1.0 / (x * np.log(x))
    y_conv = 1.0 / (x ** 1.0001)

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.plot(x, y_conv, color=ROLES["c2"], lw=2.4, ls="--")
    ax.plot(x, y_div, color=ROLES["c1"], lw=2.6)

    end_label(ax, 5800.0, y_conv[-1] * 1.4, "1/x^1.0001 (conv.)", ROLES["c2"], ha="left", fontsize=10)
    end_label(ax, 5800.0, y_div[-1] * 0.65, "1/(x ln x) (div.)", ROLES["c1"], ha="left", fontsize=10)
    label(ax, 12.0, 1.5e-4, "En [3, 5000]: 1/(x ln x) < 1/x^1.0001", THEMES[theme]["fg"], theme, ha="left", fontsize=10)

    ax.set_xlim(2.5, 50000)
    ax.set_ylim(1e-5, 0.5)
    ax.set_xlabel("x (escala log)")
    ax.set_ylabel("a(x) (escala log)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c07-comparacion-lenta", theme=th, outdir=OUTDIR_MD)
