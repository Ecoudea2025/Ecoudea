# -*- coding: utf-8 -*-
"""Solow ineficiencia dinamica

Figura de macroeconomia (Solow-Swan). Genera light + dark.
"""
import sys

sys.path.insert(0, "figures")
import numpy as np
from style import (
    setup_eco, setup_grid, save, ROLES, THEMES, accent,
    pure_axes, end_label, project, label, gap_caps, shade, span, flow,
    smart_label,
)

OUTDIR = "public/assets/figures"

def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))
    t = THEMES[theme]
    A, alpha, nd = 2.4, 0.40, 0.24
    s2 = 0.22   # s2 < alpha
    s3 = alpha  # s3 = alpha (Regla de Oro)
    s1 = 0.62   # s1 > alpha (Ineficiencia dinámica)

    k2 = (s2 * A / nd) ** (1.0 / (1.0 - alpha))
    kor = (s3 * A / nd) ** (1.0 / (1.0 - alpha))
    k1 = (s1 * A / nd) ** (1.0 / (1.0 - alpha))

    k = np.linspace(0.0, 13.5, 420)
    y = A * (k ** alpha)
    dep = nd * k
    sy2, sy3, sy1 = s2 * y, s3 * y, s1 * y

    ax.plot(k, y, color=t["fg"], lw=2.6, zorder=4)
    ax.plot(k, dep, color=t["muted"], lw=2.3, zorder=3)
    ax.plot(k, sy1, color=ROLES["c2"], lw=2.3, zorder=4)
    ax.plot(k, sy3, color=ROLES["budget"], lw=2.7, zorder=4)
    ax.plot(k, sy2, color=ROLES["c1"], lw=2.3, zorder=4)

    # pure_axes mete k1* como tick y eso estira el eje hasta k1*, asi que el
    # aire real a la derecha de cada brecha se mide contra ese limite: en k1*
    # el rotulo cae a la izquierda para no salirse del marco.
    xmax = max(17.6, k1)
    for kx, col, lbl_c in [
        (k2, ROLES["c1"], "c₂*"),
        (kor, ROLES["budget"], "c_OR*"),
        (k1, ROLES["c2"], "c₁*"),
    ]:
        yx = A * (kx ** alpha)
        dx = nd * kx
        ax.plot([kx, kx], [0, dx], linestyle=":", lw=1.2, color=t["muted"], zorder=2)
        gap_caps(ax, kx, dx, yx, col, theme, cap=0.24, lw=2.3)
        ax.plot(kx, dx, "o", ms=7, color=col, zorder=6)
        ax.plot(kx, yx, "o", ms=6, color=t["fg"], zorder=6)
        # El rotulo de la brecha se centra en la banda libre entre s₁Ak^α y
        # s₃Ak^α (el tramo entero es consumo) y va por encima de las curvas
        # (z=6) con halo: smart_label comprueba que no toque un trazo.
        side = 1 if (xmax - kx) > 1.8 else -1
        ha_side = "left" if side > 0 else "right"
        ha_opp = "right" if side > 0 else "left"
        tx = smart_label(ax, kx + 0.25 * side, 0.5 * (s1 + s3) * yx, lbl_c, col,
                         theme, r=0.30, fontsize=10.5,
                         order=[("top", 0, 1, "center"),
                                ("right" if side > 0 else "left", side, 0, ha_side),
                                ("topright" if side > 0 else "topleft",
                                 0.7 * side, 0.7, ha_side),
                                ("bottom", 0, -1, "center"),
                                ("left" if side > 0 else "right", -side, 0, ha_opp)])
        tx.set_zorder(6)

    end_label(ax, 13.65, y[-1], "Ak^α", t["fg"], ha="left", fontsize=11)
    end_label(ax, 13.65, sy1[-1], "s₁Ak^α (s₁ > α)", ROLES["c2"], ha="left", fontsize=10.5)
    end_label(ax, 13.65, dep[-1], "(n + δ)k", t["muted"], ha="left", fontsize=10.5)
    end_label(ax, 13.65, sy3[-1], "s₃Ak^α (s₃ = α)", ROLES["budget"], ha="left", fontsize=10.5)
    end_label(ax, 13.65, sy2[-1], "s₂Ak^α (s₂ < α)", ROLES["c1"], ha="left", fontsize=10.5)

    ax.set_xlim(0, 17.6)
    ax.set_ylim(0, 7.2)
    pure_axes(ax, [k2, kor, k1], ["k₂*", "k_OR", "k₁*"], [], [],
              xlabel="k (capital por trabajador)", ylabel="")
    return fig

if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/solow-ineficiencia-dinamica", theme=th, outdir=OUTDIR)
