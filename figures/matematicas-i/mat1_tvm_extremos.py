"""Teorema del Valor Medio (TVM) y extremos en [a, b] (Matematicas I, Clase 09)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # f(x) = 0.25*x^3 - 1.5*x^2 + 2.2*x + 2.0 en [0.4, 4.4]
    # f'(x) = 0.75*x^2 - 3*x + 2.2
    f = lambda x: 0.25 * x ** 3 - 1.5 * x ** 2 + 2.2 * x + 2.0
    a, b = 0.4, 4.4
    fa, fb = f(a), f(b)
    m_sec = (fb - fa) / (b - a)
    # 0.75*c^2 - 3*c + (2.2 - m_sec) = 0
    disc = 9.0 - 4.0 * 0.75 * (2.2 - m_sec)
    c1 = (3.0 - np.sqrt(disc)) / 1.5
    c2 = (3.0 + np.sqrt(disc)) / 1.5

    x = np.linspace(0.2, 4.6, 200)
    ax.plot(x, f(x), color=ROLES["c1"], lw=2.8, zorder=3)
    ax.plot([a, b], [fa, fb], color=ROLES["alt"], lw=2.0, ls="--", zorder=4)

    for c in (c1, c2):
        fc = f(c)
        xc = np.linspace(c - 0.75, c + 0.75, 40)
        ax.plot(xc, fc + m_sec * (xc - c), color=accent(theme), lw=2.2, zorder=5)
        ax.plot(c, fc, "o", ms=9, color=accent(theme), zorder=6)
        project(ax, c, fc, theme)

    ax.plot(a, fa, "o", ms=8, color=ROLES["alt"], zorder=6)
    ax.plot(b, fb, "o", ms=8, color=ROLES["alt"], zorder=6)

    label(ax, c1, f(c1) + 0.58, "Tangente en c1", accent(theme), theme, ha="center", fontsize=9.8)
    label(ax, c2 + 0.35, f(c2) - 0.55, "Tangente en c2", accent(theme), theme, ha="left", fontsize=9.8)
    label(ax, 3.6, 4.15, "Secante (a, b)", ROLES["alt"], theme, ha="center", fontsize=9.8)

    ax.set_xlim(0.0, 5.4)
    ax.set_ylim(0.2, 4.8)
    pure_axes(ax, [a, b], ["a", "b"], [], [], xlabel="x", ylabel="f(x)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/tvm-extremos", theme=th, outdir="public/assets/figures")
