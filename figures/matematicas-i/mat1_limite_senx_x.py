"""Limite trigonometrico fundamental sen(x)/x -> 1 mediante encaje (Matematicas I, Clase 07A)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.6))
    bg = "#faf8f1" if theme == "light" else "#0a0f1a"

    x1 = np.linspace(-1.4, -0.02, 150)
    x2 = np.linspace(0.02, 1.4, 150)
    xc = np.linspace(-1.4, 1.4, 200)

    ax.plot(xc, np.ones_like(xc), color=ROLES["c2"], lw=1.8, ls="--", zorder=2)
    ax.plot(xc, np.cos(xc), color=ROLES["budget"], lw=1.8, ls="--", zorder=2)
    ax.plot(x1, np.sin(x1) / x1, color=ROLES["c1"], lw=2.8, zorder=4)
    ax.plot(x2, np.sin(x2) / x2, color=ROLES["c1"], lw=2.8, zorder=4)

    ax.plot(0.0, 1.0, "o", ms=9, mfc=bg, mec=accent(theme), mew=2.4, zorder=6)

    label(ax, 0.85, 1.08, "Cota superior: 1", ROLES["c2"], theme, ha="center", fontsize=9.6)
    label(ax, 0.72, 0.30, "Cota inferior: cos(x)", ROLES["budget"], theme, ha="center", fontsize=9.6)
    label(ax, -1.02, 0.94, "sen(x)/x", ROLES["c1"], theme, ha="center", fontsize=10.0)
    label(ax, 0.0, 1.15, "Hueco (0, 1) => lim = 1", accent(theme), theme, ha="center", fontsize=10.0)

    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(0.1, 1.25)
    pure_axes(ax, [-1.0, 0.0, 1.0], ["-1", "0", "1"], [0.5, 1.0], ["0.5", "1"], xlabel="x (radianes)", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/limite-senx-x", theme=th, outdir="public/assets/figures")
