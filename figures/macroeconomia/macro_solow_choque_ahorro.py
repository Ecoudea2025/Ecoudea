# -*- coding: utf-8 -*-
"""Solow choque ahorro

Figura de macroeconomia (Solow-Swan). Genera light + dark.
"""
import sys

sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, setup_grid, save, ROLES, THEMES, accent,
    pure_axes, end_label, project, label, gap_caps, shade, span, flow,
)

OUTDIR = "public/assets/figures"

def draw(theme):
    fig, (ax1, ax2) = setup_grid(theme, nrows=1, ncols=2, figsize=(9.6, 4.4))
    fig.subplots_adjust(top=0.84, wspace=0.28, bottom=0.18)
    t = THEMES[theme]
    A, alpha, nd = 2.2, 0.40, 0.18
    s0, s1 = 0.24, 0.38
    k0 = (s0 * A / nd) ** (1.0 / (1.0 - alpha))
    k1 = (s1 * A / nd) ** (1.0 / (1.0 - alpha))

    k = np.linspace(0.0, 13.4, 380)
    sy0 = s0 * A * (k ** alpha)
    sy1 = s1 * A * (k ** alpha)
    dep = nd * k

    ax1.plot(k, sy0, color=t["muted"], lw=2.2, linestyle="--")
    ax1.plot(k, sy1, color=ROLES["c1"], lw=2.8)
    ax1.plot(k, dep, color=ROLES["c2"], lw=2.3)

    ax1.plot(k0, nd * k0, "o", ms=7.5, color=t["muted"], zorder=6)
    ax1.plot(k1, nd * k1, "o", ms=8.5, color=accent(theme), zorder=6)
    ax1.plot([k0, k0], [0, nd * k0], linestyle=":", lw=1.2, color=t["muted"])
    ax1.plot([k1, k1], [0, nd * k1], linestyle=":", lw=1.2, color=t["muted"])

    flow(ax1, (k1 - 0.3, 0.14), (k0 + 0.3, 0.14), accent(theme), lw=2.0)
    flow(ax1, (5.8, s1 * A * (5.8 ** alpha) - 0.08),
         (5.8, s0 * A * (5.8 ** alpha) + 0.08), ROLES["c1"], lw=1.9)

    # Etiquetas al borde solo donde queda aire: a la derecha depreciación y
    # s₀ (s₁ casi coincide con (n+δ)k allí y la etiqueta pisaría el marcador).
    end_label(ax1, 13.55, dep[-1], "(n+δ)k", ROLES["c2"], ha="left",
              fontsize=10.5).set_zorder(6)
    end_label(ax1, 13.55, sy0[-1], "s₀Ak^α", t["muted"], ha="left",
              fontsize=10.5).set_zorder(6)
    k_mid = 8.4
    label(ax1, k_mid, s1 * A * (k_mid ** alpha) + 0.26, "s₁Ak^α", ROLES["c1"],
          theme, ha="center", va="bottom", fontsize=10.5)
    ax1.texts[-1].set_zorder(6)

    ax1.set_xlim(0, 15.7)
    ax1.set_ylim(0, 2.75)
    ax1.set_title("Nuevo estado estacionario (s₁ > s₀)", fontsize=11.5, fontweight="bold", pad=10)
    pure_axes(ax1, [k0, k1], ["k₀*", "k₁*"], [], [], xlabel="k")

    # Panel 2: Trayectoria temporal de gamma_y
    tt = np.linspace(0, 16, 400)
    t_shock = 3.5
    gamma_y = np.where(tt < t_shock, 0.0, 0.042 * np.exp(-0.38 * (tt - t_shock)))

    ax2.axhline(0.0, color=t["muted"], lw=1.2, linestyle=":")
    ax2.plot(tt[tt < t_shock], gamma_y[tt < t_shock], color=ROLES["c1"], lw=2.8)
    ax2.plot(tt[tt >= t_shock], gamma_y[tt >= t_shock], color=ROLES["c1"], lw=2.8)
    ax2.plot([t_shock, t_shock], [0.0, 0.042], color=ROLES["c1"], lw=1.8, linestyle="--")
    ax2.plot(t_shock, 0.042, "o", ms=8, color=accent(theme), zorder=6)

    label(ax2, t_shock + 0.6, 0.041, "Salto transitorio\nen γ_y", accent(theme), theme,
          ha="left", va="center", fontsize=10.5)
    label(ax2, 10.5, 0.0062, "Vuelve a γ_y = 0\n(y₁* > y₀*)\npermanente", t["muted"], theme,
          ha="left", va="bottom", fontsize=10)
    ax2.texts[-1].set_zorder(6)

    ax2.set_xlim(0, 16.2)
    ax2.set_ylim(-0.008, 0.056)
    ax2.set_title("Tasa de crecimiento per cápita (γ_y)", fontsize=11.5, fontweight="bold", pad=10)
    pure_axes(ax2, [t_shock], ["t₀"], [0.0], ["0"], xlabel="Tiempo (t)", ylabel="γ_y")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-choque-ahorro", theme=th, outdir=OUTDIR)
