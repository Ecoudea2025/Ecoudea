"""Externalidad negativa en producción, impuesto pigouviano y PIE"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from matplotlib.patches import Polygon
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/externalidad-cmgp-cmgs-pie"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    q = np.linspace(0, 10, 250)
    dem = 12.0 - 0.8 * q
    cmgp = 2.0 + 0.7 * q
    cmgs = 2.0 + 1.45 * q
    # Equilibrio privado: 12 - 0.8q = 2 + 0.7q -> 1.5q = 10 -> Qp = 6.67, Pp = 6.67
    # Optimo social: 12 - 0.8q = 2 + 1.45q -> 2.25q = 10 -> Q* = 4.44, P* = 8.44, CMgP(Q*) = 5.11
    qp, pp = 6.67, 6.67
    qs, ps = 4.44, 8.44
    cmgs_qp = 2.0 + 1.45 * qp

    ax.add_patch(Polygon([[qs, ps], [qp, pp], [qp, cmgs_qp]], closed=True, facecolor=TINTS[theme]["loss"],
                         edgecolor="none", zorder=1, label="Pérdida irrecuperable (PIE)"))
    ax.plot(q, dem, color=ROLES["c1"], lw=2.5, label="Beneficio marginal ($BMgS = Dem$)")
    ax.plot(q, cmgp, color=ROLES["c2"], lw=2.5, label="Costo marginal privado ($CMgP$)")
    ax.plot(q, cmgs, color="#e11d48", lw=2.5, label="Costo marginal social ($CMgS = CMgP + DMg$)")

    ax.plot([qs, qs], [5.11, ps], color=accent(theme), lw=2.6, ls="--", label="Impuesto Pigou $t^* = DMg(Q^*)$")
    ax.scatter([qp, qs], [pp, ps], color=[ROLES["c2"], accent(theme)], s=75, zorder=7)
    ax.annotate("Mercado privado $Q_p$", xy=(qp, pp), xytext=(7.2, 4.2), fontsize=9, fontweight="bold",
                color=ROLES["c2"], arrowprops=dict(arrowstyle="->", color=ROLES["c2"]), bbox=halo(theme))
    ax.annotate("Óptimo social $Q^*$", xy=(qs, ps), xytext=(2.0, 10.6), fontsize=9, fontweight="bold",
                color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 10.5); ax.set_ylim(0, 14.5)
    ax.set_xlabel("Cantidad producida ($Q$)"); ax.set_ylabel("Precio y Costos ($)")
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)
    fig.suptitle("Externalidad negativa: brecha privado-social, impuesto de Pigou y PIE", fontsize=12, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
