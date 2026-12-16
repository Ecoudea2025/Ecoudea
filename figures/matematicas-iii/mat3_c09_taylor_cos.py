"""Clase 09 Fig 1: f(x) = cos(x) y polinomios de Maclaurin P0, P2, P4, P10."""
import sys
sys.path.insert(0, "figures")
import math
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    pure_axes, label, end_label
)


def taylor_cos(x, deg):
    s = np.zeros_like(x)
    for k in range(0, deg // 2 + 1):
        s = s + ((-1) ** k) * (x ** (2 * k)) / math.factorial(2 * k)
    return s


def draw(theme):
    fig, ax = setup_eco(theme)
    x = np.linspace(-6.6, 6.6, 400)
    ax.axhline(0, color=THEMES[theme]["edge"], lw=1.0)
    ax.plot(x, np.cos(x), color=ROLES["c1"], lw=2.8, zorder=5)
    ax.plot(x, taylor_cos(x, 0), color=THEMES[theme]["muted"], lw=1.5, ls=":", zorder=2)

    # Recortar cada polinomio donde se mantiene dentro del rango visible para evitar etiquetas fuera
    x2 = np.linspace(-2.6, 2.6, 160)
    x4 = np.linspace(-3.6, 3.6, 200)
    x10 = np.linspace(-5.6, 5.6, 260)
    ax.plot(x2, taylor_cos(x2, 2), color=ROLES["c2"], lw=1.9, ls="--", zorder=3)
    ax.plot(x4, taylor_cos(x4, 4), color=ROLES["alt"], lw=1.9, ls="-.", zorder=3)
    ax.plot(x10, taylor_cos(x10, 10), color=ROLES["budget"], lw=2.2, zorder=4)

    end_label(ax, 6.7, np.cos(6.6) - 0.12, "cos x", ROLES["c1"], ha="left", fontsize=11)
    end_label(ax, 6.7, 1.15, "P₀ = 1", THEMES[theme]["muted"], ha="left", fontsize=10.5)
    label(ax, 2.75, -1.9, "P₂", ROLES["c2"], theme, ha="left", fontsize=10.5)
    label(ax, 3.75, 1.9, "P₄", ROLES["alt"], theme, ha="left", fontsize=10.5)
    label(ax, 5.75, -1.65, "P₁₀", ROLES["budget"], theme, ha="left", fontsize=10.5)

    ax.set_xlim(-6.8, 8.2)
    ax.set_ylim(-2.5, 2.5)
    pure_axes(ax, [-np.pi, 0, np.pi], ["−π", "0", "π"], [-2, 0, 2], ["-2", "0", "2"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-iii/c09-taylor-cos", theme=th, outdir=OUTDIR_MD)
