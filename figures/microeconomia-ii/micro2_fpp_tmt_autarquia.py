"""FPP cóncava: autarquía vs. apertura comercial"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/fpp-tmt-autarquia"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.6, 5.0))
    X = np.linspace(0, 10, 300)
    Y = np.sqrt(np.maximum(0, 100 - X**2))
    ax.fill_between(X, 0, Y, color=TINTS[theme]["save"], label="Conjunto factible de producción")
    ax.plot(X, Y, color=ROLES["budget"], lw=2.6, label="FPP ($X^2 + Y^2 = 100$)")

    # Autarquia E_A = (6, 8) -> pendiente = -0.75
    # Apertura mundial con precio pw = 1.5 -> P* = (8.32, 5.55), pendiente -1.5
    p_x, p_y = 8.32, 5.55
    xp = np.linspace(3.5, 11.8, 100)
    yp = p_y - 1.5 * (xp - p_x)
    ax.plot(xp, yp, color=ROLES["c2"], lw=2.0, ls="--", label="Precios mundiales $(P_x/P_y)^M = 1.5$")

    # Consumo C* fuera de FPP: p*X + Y = 18.03, si U = X*Y -> Xc = 6.01, Yc = 9.01
    xc_plot = np.linspace(3.5, 10.5, 200)
    ax.plot(xc_plot, 54.15 / xc_plot, color=ROLES["c1"], lw=1.8, label="Indiferencia superior $U_C > U_A$")

    ax.scatter([6.0, p_x, 6.01], [8.0, p_y, 9.01], color=[t["fg"], ROLES["budget"], accent(theme)], s=70, zorder=7)
    ax.annotate("Autarquía $E_A(6,8)$", xy=(6, 8), xytext=(2.2, 6.0), fontsize=9, fontweight="bold",
                color=t["fg"], arrowprops=dict(arrowstyle="->", color=t["fg"]), bbox=halo(theme))
    ax.annotate("Producción $P^*$", xy=(p_x, p_y), xytext=(8.8, 7.0), fontsize=9, fontweight="bold",
                color=ROLES["budget"], arrowprops=dict(arrowstyle="->", color=ROLES["budget"]), bbox=halo(theme))
    ax.annotate("Consumo $C^*$ (ganancia)", xy=(6.01, 9.01), xytext=(6.6, 10.7), fontsize=9, fontweight="bold",
                color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 12.5); ax.set_ylim(0, 12.5)
    ax.set_xlabel("Bien $X$ (exportable)"); ax.set_ylabel("Bien $Y$ (importable)")
    ax.legend(loc="lower left", frameon=False, fontsize=8.2)
    fig.suptitle("Equilibrio general con producción: autarquía frente a apertura", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
