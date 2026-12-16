"""Regresión Lineal Simple (MCO): recta ajustada, centroide (X̄, Ȳ) y
residuales verticales e_i = y_i - ŷ_i que MCO minimiza al cuadrado. Clase 17."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, label, end_label, project
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    # Muestra determinista inspirada en Caso 2 (Publicidad X vs Donaciones Y, escalada)
    x = np.array([1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0])
    y = np.array([2.2, 3.5, 2.6, 4.2, 3.3, 5.2, 4.3, 6.1, 5.0, 6.4])

    # Cálculo analítico exacto MCO: β1 = Sxy / Sxx, β0 = Ȳ - β1*X̄
    xb = float(np.mean(x))
    yb = float(np.mean(y))
    b1 = float(np.sum((x - xb) * (y - yb)) / np.sum((x - xb) ** 2))
    b0 = yb - b1 * xb
    y_hat = b0 + b1 * x

    # Recta ajustada de eje a eje en el dominio visible
    x_line = np.linspace(0.5, 6.8, 100)
    ax.plot(x_line, b0 + b1 * x_line, color=ROLES["c1"], lw=2.6, zorder=3)
    end_label(ax, 6.9, b0 + b1 * 6.9, "ŷ = β̂₀ + β̂₁x", ROLES["c1"], ha="left", fontsize=11.5)

    # Residuales verticales e_i = y_i - ŷ_i
    for xi, yi, yhi in zip(x, y, y_hat):
        ax.plot([xi, xi], [yi, yhi], color=ROLES["c2"], lw=1.8, ls="--", zorder=2)

    # Puntos observados
    ax.plot(x, y, "o", ms=7.5, color=t["fg"], zorder=4)

    # Centroide (X̄, Ȳ): toda recta MCO pasa exactamente por él
    ax.plot(xb, yb, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, xb, yb, theme)
    label(ax, xb - 0.35, yb + 0.65, "(X̄, Ȳ)", accent(theme), theme, ha="right", fontsize=11, pad=1.4)

    # Etiquetas de residual positivo (idx=5: x=4.0, y=5.2) y negativo (idx=4: x=3.5, y=3.3)
    label(ax, 4.28, 0.5 * (y[5] + y_hat[5]) + 0.25, "eᵢ > 0", ROLES["c2"], theme, ha="left", fontsize=10.5, pad=1.2)
    label(ax, 3.22, 0.5 * (y[4] + y_hat[4]) - 0.25, "eⱼ < 0", ROLES["c2"], theme, ha="right", fontsize=10.5, pad=1.2)

    ax.set_xlim(0.2, 8.7)
    ax.set_ylim(0.8, 7.6)
    pure_axes(ax, [xb], ["X̄"], [yb], ["Ȳ"], xlabel="Variable explicativa (X)", ylabel="Respuesta (Y)")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "estadistica/rls-ajuste-residuales", theme=th, outdir=OUTDIR_MD)
