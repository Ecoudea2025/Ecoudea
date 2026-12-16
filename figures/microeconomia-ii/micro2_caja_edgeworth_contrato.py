"""Caja de Edgeworth, lente de mejoras paretianas, curva de contrato y equilibrio"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/caja-edgeworth-contrato"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.6, 5.2))
    X, Y = 10.0, 10.0
    # Curva de contrato: alpha=0.5, beta=0.5 -> yA = xA
    x = np.linspace(0.01, 9.99, 300)
    # Lente desde dotacion W=(8, 2): U_A(8,2)=16, U_B(2,8)=16
    x_l = np.linspace(2.0, 8.0, 200)
    yA_ic = 16.0 / x_l
    yB_ic = 10.0 - 16.0 / (10.0 - x_l)
    ax.fill_between(x_l, yA_ic, yB_ic, where=(yB_ic >= yA_ic), color=TINTS[theme]["save"],
                    label="Núcleo / lente de mejoras paretianas")

    ax.plot([0, X], [0, Y], color=accent(theme), lw=2.5, label="Curva de contrato ($RMS_A = RMS_B$)")
    # Indiferencias en equilibrio E*=(5, 5)
    x_eq = np.linspace(2.6, 9.5, 200)
    ax.plot(x_eq, 25.0 / x_eq, color=ROLES["c1"], lw=2.0, label="Indiferencias en $E^*=(5,5)$")
    ax.plot(10 - x_eq, 10 - 25.0 / x_eq, color=ROLES["c2"], lw=2.0)

    # Indiferencias en dotacion W=(8, 2)
    ax.plot(x_l, yA_ic, color=ROLES["c1"], lw=1.4, ls=":")
    ax.plot(x_l, yB_ic, color=ROLES["c2"], lw=1.4, ls=":")

    # Recta presupuestaria de equilibrio (Px/Py = 1 pasando por (8,2) y (5,5))
    xb = np.linspace(0.5, 9.5, 100)
    ax.plot(xb, 10.0 - xb, color=t["muted"], lw=1.7, ls="--", label="Recta presupuestaria $P_x/P_y = 1$")

    ax.scatter([8, 5], [2, 5], color=["#e11d48", accent(theme)], s=75, zorder=7)
    ax.annotate(r"Dotación $\omega=(8,2)$", xy=(8, 2), xytext=(5.6, 1.0), fontsize=9.5, fontweight="bold",
                color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.annotate("Equilibrio $E^*=(5,5)$", xy=(5, 5), xytext=(5.8, 7.6), fontsize=9.5, fontweight="bold",
                color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    # Marco completo de caja
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(True)
        ax.spines[sp].set_color(t["edge"])
    ax.text(0.75, 0.25, "$O_A$", fontsize=10, fontweight="bold", color=ROLES["c1"], bbox=halo(theme))
    ax.text(8.85, 9.55, "$O_B$", fontsize=10, fontweight="bold", color=ROLES["c2"], bbox=halo(theme))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.set_xlabel("Bien $X$ para A ($x_A$)"); ax.set_ylabel("Bien $Y$ para A ($y_A$)")
    ax.legend(loc="upper left", frameon=False, fontsize=8.3)
    fig.suptitle("Caja de Edgeworth: mejoras de Pareto, curva de contrato y equilibrio", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
