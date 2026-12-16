"""Supuesto de normalidad condicional y homocedasticidad en RLS:
y_i | x_i ~ N(β0 + β1 x_i, σ²) con varianza σ² constante en todo X. Clase 17."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, TINTS, OUTDIR_MD,
    accent, pure_axes, label, end_label
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    b0, b1 = 1.6, 0.62
    sigma = 0.62
    x_line = np.linspace(0.6, 9.6, 200)
    ax.plot(x_line, b0 + b1 * x_line, color=ROLES["budget"], lw=2.6, zorder=4)
    end_label(ax, 9.7, b0 + b1 * 9.7, "E(Y|X) = β₀ + β₁X", ROLES["budget"], ha="left", fontsize=11)

    # Tres campanas gaussianas verticales centradas en la recta con igual σ
    x_centers = [2.0, 5.0, 8.0]
    amp = 1.35
    for idx, x0 in enumerate(x_centers, start=1):
        mu = b0 + b1 * x0
        y_bell = np.linspace(mu - 2.6 * sigma, mu + 2.6 * sigma, 200)
        density = np.exp(-0.5 * ((y_bell - mu) / sigma) ** 2)
        x_bell = x0 + amp * density

        # Relleno sólido premezclado (regla 4: sin alpha en fills)
        ax.fill_betweenx(y_bell, x0, x_bell, facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1)
        ax.plot(x_bell, y_bell, color=ROLES["c1"], lw=2.0, zorder=3)
        ax.plot([x0, x0], [mu - 2.6 * sigma, mu + 2.6 * sigma], color=t["muted"], lw=1.1, ls=":", zorder=2)
        ax.plot(x0, mu, "o", ms=7.5, color=accent(theme), zorder=5)

    # Anotación de dispersión constante σ² en la campana central
    mu2 = b0 + b1 * 5.0
    label(ax, 6.45, mu2 - 0.95, "N(μᵢ, σ²)", ROLES["c1"], theme, ha="left", fontsize=10.5, pad=1.3)
    label(ax, 2.0, b0 + b1 * 2.0 + 1.95, "Varianza σ² constante", t["muted"], theme, ha="center", fontsize=10, italic=True, pad=1.3)

    ax.set_xlim(0.3, 12.6)
    ax.set_ylim(0.5, 9.5)
    pure_axes(ax, x_centers, ["x₁", "x₂", "x₃"], [], [], xlabel="Variable explicativa (X)", ylabel="Y | X")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "estadistica/rls-normalidad-condicional", theme=th, outdir=OUTDIR_MD)
