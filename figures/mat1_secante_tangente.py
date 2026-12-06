"""Recta secante convergiendo a recta tangente cuando h -> 0 (Matematicas I, Clase 08)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, project, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # f(x) = 0.25*x^2 + 0.8; a = 1.5 => f(1.5) = 1.3625, f'(1.5) = 0.75
    # Secante con h = 2.0 => a+h = 3.5 => f(3.5) = 3.8625, m_sec = 1.25
    x = np.linspace(0.2, 4.4, 200)
    f = lambda u: 0.25 * u ** 2 + 0.8
    a, h = 1.5, 2.0
    fa, fah = f(a), f(a + h)
    m_tan = 0.5 * a
    m_sec = (fah - fa) / h

    xt = np.linspace(0.3, 3.8, 80)
    xs = np.linspace(0.6, 4.1, 80)

    ax.plot(x, f(x), color=ROLES["c1"], lw=2.8, zorder=3)
    ax.plot(xt, fa + m_tan * (xt - a), color=accent(theme), lw=2.4, zorder=4)
    ax.plot(xs, fa + m_sec * (xs - a), color=ROLES["alt"], lw=2.0, ls="--", zorder=4)

    ax.plot(a, fa, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot(a + h, fah, "o", ms=8, color=ROLES["alt"], zorder=6)
    project(ax, a, fa, theme)
    project(ax, a + h, fah, theme)

    label(ax, 1.35, 1.85, "(a, f(a))", accent(theme), theme, ha="right", fontsize=9.8)
    label(ax, 3.35, 4.35, "(a+h, f(a+h))", ROLES["alt"], theme, ha="right", fontsize=9.8)
    label(ax, 3.65, 1.45, "Tangente (h -> 0)", accent(theme), theme, ha="left", fontsize=9.8)
    label(ax, 2.35, 3.05, "Secante", ROLES["alt"], theme, ha="right", fontsize=9.8)

    ax.set_xlim(0.0, 4.6)
    ax.set_ylim(0.0, 5.4)
    pure_axes(ax, [a, a + h], ["a", "a + h"], [fa, fah], ["f(a)", "f(a+h)"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/secante-tangente", theme=th, outdir="public/assets/figures")
