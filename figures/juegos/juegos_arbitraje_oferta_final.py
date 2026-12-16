"""Arbitraje de Oferta Final (Farber, 1980): ofertas de equilibrio y distribucion del arbitro."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, label, gap_caps, shade


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.6))
    t = THEMES[theme]

    # Distribucion Normal del acuerdo ideal del arbitro: m = 5.0, sigma = 1.0
    # Ofertas de equilibrio:
    # wf* = m - sqrt(pi * sigma^2 / 2) = 5.0 - 1.2533 = 3.7467
    # wg* = m + sqrt(pi * sigma^2 / 2) = 5.0 + 1.2533 = 6.2533
    m = 5.0
    sigma = 1.0
    half_gap = np.sqrt(np.pi * sigma**2 / 2.0)
    wf = m - half_gap
    wg = m + half_gap

    x = np.linspace(1.5, 8.5, 400)
    fx = (1.0 / np.sqrt(2.0 * np.pi * sigma**2)) * np.exp(-0.5 * ((x - m) / sigma) ** 2)

    # Sombreado de probabilidad 1/2 a la izquierda (gana wf*) y 1/2 a la derecha (gana wg*)
    shade(ax, x, 0.0, fx, theme, "save", where=(x <= m))
    shade(ax, x, 0.0, fx, theme, "debt", where=(x >= m))

    ax.plot(x, fx, color=ROLES["c1"], lw=2.6, zorder=3)

    # Lineas verticales en wf*, m, wg*
    f_m = 1.0 / np.sqrt(2.0 * np.pi * sigma**2)
    f_wf = (1.0 / np.sqrt(2.0 * np.pi * sigma**2)) * np.exp(-0.5 * ((wf - m) / sigma) ** 2)
    ax.plot([m, m], [0.0, f_m], color=accent(theme), lw=2.0, ls="--", zorder=4)
    ax.plot([wf, wf], [0.0, f_wf], color=ROLES["budget"], lw=2.2, ls=":", zorder=4)
    ax.plot([wg, wg], [0.0, f_wf], color=ROLES["c2"], lw=2.2, ls=":", zorder=4)

    ax.plot(wf, 0.0, "o", ms=9, color=ROLES["budget"], zorder=6)
    ax.plot(m, 0.0, "o", ms=9, color=accent(theme), zorder=6)
    ax.plot(wg, 0.0, "o", ms=9, color=ROLES["c2"], zorder=6)

    # Etiquetas protegidas
    label(ax, m, f_m + 0.045, "Mediana = m (F(m) = 1/2)", accent(theme), theme, ha="center", fontsize=10.5)
    label(ax, 2.70, 0.23, "Gana w_f*\n(Prob = 1/2)", ROLES["budget"], theme, ha="center", fontsize=9.8)
    label(ax, 7.30, 0.23, "Gana w_g*\n(Prob = 1/2)", ROLES["c2"], theme, ha="center", fontsize=9.8)

    ax.set_xlim(1.5, 8.5)
    ax.set_ylim(0.0, 0.49)
    pure_axes(
        ax,
        [wf, m, wg], ["w_f* = m - sqrt(pi*sigma^2/2)", "m", "w_g* = m + sqrt(pi*sigma^2/2)"],
        [], [],
        xlabel="Acuerdo ideal del arbitro (x) y ofertas salariales",
        ylabel=""
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/arbitraje-oferta-final", theme=th, outdir="public/assets/figures")
