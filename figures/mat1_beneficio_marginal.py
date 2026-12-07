"""Optimizacion economica: Ingreso Marginal IMg = Costo Marginal CMg y beneficio maximo (Matematicas I, Clase 09)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_grid, save, ROLES, accent, pure_axes, project, label


def draw(theme):
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(9.4, 4.4))
    fig.subplots_adjust(wspace=0.28)

    # P(q) = 24 - 2q => IT = 24q - 2q^2 => IMg = 24 - 4q
    # CT(q) = 4q + 0.5q^2 + 10 => CMg = 4 + q
    # IMg = CMg => 24 - 4q = 4 + q => 5q = 20 => q* = 4, IMg* = CMg* = 8, Pi(4) = 24(4)-2(16) - (16+8+10) = 64 - 34 = 30.
    q = np.linspace(0.0, 7.5, 200)
    img = 24.0 - 4.0 * q
    cmg = 4.0 + q
    pi = (24.0 * q - 2.0 * q ** 2) - (4.0 * q + 0.5 * q ** 2 + 10.0)

    ax1.plot(q, img, color=ROLES["c1"], lw=2.6, zorder=3)
    ax1.plot(q, cmg, color=ROLES["c2"], lw=2.6, zorder=3)
    ax1.plot(4.0, 8.0, "o", ms=9, color=accent(theme), zorder=6)
    project(ax1, 4.0, 8.0, theme)
    label(ax1, 1.5, 20.5, "IMg(q)", ROLES["c1"], theme, ha="left", fontsize=9.8)
    label(ax1, 6.2, 12.0, "CMg(q)", ROLES["c2"], theme, ha="center", fontsize=9.8)
    label(ax1, 4.0, 17.5, "IMg = CMg (q*=4)", accent(theme), theme, ha="center", fontsize=9.6)
    ax1.set_xlim(0.0, 7.6)
    ax1.set_ylim(0.0, 26.0)
    pure_axes(ax1, [0, 4], ["0", "q*=4"], [4, 8, 24], ["4", "8", "24"], xlabel="Cantidad (q)", ylabel="Marginal")

    ax2.plot(q, pi, color=ROLES["budget"], lw=2.8, zorder=3)
    ax2.plot(4.0, 30.0, "o", ms=9, color=accent(theme), zorder=6)
    project(ax2, 4.0, 30.0, theme)
    label(ax2, 4.0, 34.0, "Maximo Pi(4) = 30", accent(theme), theme, ha="center", fontsize=9.8)
    ax2.set_xlim(0.0, 7.6)
    ax2.set_ylim(-12.0, 38.0)
    pure_axes(ax2, [0, 4], ["0", "q*=4"], [0, 30], ["0", "30"], xlabel="Cantidad (q)", ylabel="Beneficio Pi(q)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/beneficio-marginal", theme=th, outdir="public/assets/figures")
