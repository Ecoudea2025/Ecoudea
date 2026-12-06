"""Circunferencia (x-3)^2 + (y-4)^2 = 4 y recta tangente perpendicular en P(4, 4-sqrt(3)) (Matematicas I, Clase 04)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(6.8, 5.2))
    t = THEMES[theme]

    # Centro (3, 4), radio r = 2
    th = np.linspace(0, 2 * np.pi, 300)
    cx, cy, r = 3.0, 4.0, 2.0
    ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color=ROLES["c1"], lw=2.6, zorder=3)

    # Punto P = (4, 4 - sqrt(3))
    px, py = 4.0, 4.0 - np.sqrt(3.0)
    # Vector radial: (1, -sqrt(3)) => pendiente radio = -sqrt(3), pendiente tangente = 1/sqrt(3)
    m_tan = 1.0 / np.sqrt(3.0)
    xt = np.linspace(1.3, 6.2, 100)
    yt = py + m_tan * (xt - px)

    ax.plot([cx, px], [cy, py], color=ROLES["c2"], lw=2.0, ls="--", zorder=4)
    ax.plot(xt, yt, color=accent(theme), lw=2.4, zorder=4)

    ax.plot(cx, cy, "o", ms=9, color=ROLES["c1"], zorder=6)
    ax.plot(px, py, "o", ms=9, color=accent(theme), zorder=6)

    label(ax, cx - 0.15, cy + 0.45, "Centro (3, 4)", ROLES["c1"], theme, ha="center", fontsize=10.0)
    label(ax, 3.18, 3.15, "r = 2", ROLES["c2"], theme, ha="right", fontsize=9.8)
    label(ax, px + 0.35, py - 0.48, "P(4, 4 - sqrt(3))", accent(theme), theme, ha="left", fontsize=9.8)
    label(ax, 5.65, py + m_tan * (5.65 - px) - 0.92, "Tangente L (90 deg)", accent(theme), theme, ha="center", fontsize=9.8)

    ax.set_aspect("equal")
    ax.set_xlim(0.2, 6.8)
    ax.set_ylim(0.5, 6.6)
    pure_axes(ax, [1, 3, 4, 5], ["1", "3", "4", "5"], [2, 4, 6], ["2", "4", "6"], xlabel="x", ylabel="y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/circunferencia-tangente", theme=th, outdir="public/assets/figures")
