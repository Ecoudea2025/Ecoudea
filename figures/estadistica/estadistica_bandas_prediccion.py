"""Respuesta media vs predicción de nueva observación en RLS:
Intervalo de Predicción (más ancho) envuelve al Intervalo de Confianza de E(Y|x0),
con incertidumbre mínima en x0 = X̄. Clase 20."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, pure_axes, label, end_label, shade
)


def draw(theme):
    fig, ax = setup_eco(theme)
    t = THEMES[theme]

    # Muestra determinista para calcular bandas analíticas exactas
    x = np.array([1.5, 2.2, 3.0, 3.8, 4.5, 5.2, 6.0, 6.8, 7.5, 8.5])
    y = np.array([2.5, 3.4, 3.1, 4.3, 4.0, 5.1, 4.8, 6.0, 5.7, 6.7])

    n = len(x)
    xb = float(np.mean(x))
    sxx = float(np.sum((x - xb) ** 2))
    b1 = float(np.sum((x - xb) * (y - np.mean(y))) / sxx)
    b0 = float(np.mean(y)) - b1 * xb
    sse = float(np.sum((y - (b0 + b1 * x)) ** 2))
    sigma_hat = np.sqrt(sse / (n - 2))
    t_crit = 2.306  # t_{0.025, n-2=8}

    xg = np.linspace(1.0, 9.0, 250)
    yg = b0 + b1 * xg
    ci_hw = t_crit * sigma_hat * np.sqrt(1.0 / n + ((xg - xb) ** 2) / sxx)
    pi_hw = t_crit * sigma_hat * np.sqrt(1.0 + 1.0 / n + ((xg - xb) ** 2) / sxx)

    # Bandas sólidas premezcladas: IP exterior ("debt"), IC interior ("excl")
    shade(ax, xg, yg - pi_hw, yg + pi_hw, theme, "debt")
    shade(ax, xg, yg - ci_hw, yg + ci_hw, theme, "excl")

    # Fronteras de las bandas y recta ajustada
    ax.plot(xg, yg + pi_hw, color=ROLES["c2"], lw=1.6, ls="--", zorder=2)
    ax.plot(xg, yg - pi_hw, color=ROLES["c2"], lw=1.6, ls="--", zorder=2)
    ax.plot(xg, yg + ci_hw, color=ROLES["c1"], lw=1.8, ls="-.", zorder=3)
    ax.plot(xg, yg - ci_hw, color=ROLES["c1"], lw=1.8, ls="-.", zorder=3)
    ax.plot(xg, yg, color=accent(theme), lw=2.6, zorder=4)

    # Puntos muestrales y centroide X̄ (cintura mínima de incertidumbre)
    ax.plot(x, y, "o", ms=6.0, color=t["fg"], zorder=5)
    ax.axvline(xb, color=t["muted"], lw=1.2, ls=":", zorder=1)

    end_label(ax, 9.15, float(yg[-1] + pi_hw[-1] + 0.15), "IP (nueva obs. Y₀)", ROLES["c2"], ha="left", fontsize=10.5)
    end_label(ax, 9.15, float(yg[-1]), "ŷ(x₀)", accent(theme), ha="left", fontsize=11)
    end_label(ax, 9.15, float(yg[-1] - ci_hw[-1] - 0.25), "IC de E(Y|x₀)", ROLES["c1"], ha="left", fontsize=10.5)

    label(ax, xb + 0.25, 1.35, "Mínima amplitud en X̄", t["muted"], theme, ha="left", fontsize=9.8, italic=True, pad=1.2)

    ax.set_xlim(0.6, 12.2)
    ax.set_ylim(0.8, 8.6)
    pure_axes(ax, [xb], ["X̄"], [], [], xlabel="X", ylabel="Y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "estadistica/bandas-confianza-prediccion", theme=th, outdir=OUTDIR_MD)
