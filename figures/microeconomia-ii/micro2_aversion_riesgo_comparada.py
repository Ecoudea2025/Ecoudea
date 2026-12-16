"""Comparación de aversión absoluta al riesgo (Arrow-Pratt)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/aversion-riesgo-comparada"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.8))
    w = np.linspace(0.5, 10, 300)
    # Normalizamos u(1)=0 y u(9)=1 para comparar concavidad pura
    u_lin = (w - 1.0) / 8.0
    u_mod = (np.sqrt(w) - 1.0) / 2.0
    u_alta = (1.0 - np.exp(-0.55*(w - 1.0))) / (1.0 - np.exp(-0.55*8.0))

    ax.plot(w, u_lin, color=t["muted"], lw=1.8, ls=":", label="Neutral al riesgo ($r_A = 0$)")
    ax.plot(w, u_mod, color=ROLES["c1"], lw=2.4, label="Aversión moderada ($r_A$ menor)")
    ax.plot(w, u_alta, color=accent(theme), lw=2.6, label="Aversión fuerte ($r_A$ mayor)")

    # Para loteria 50% en w=1 (u=0) y 50% en w=9 (u=1) -> E[u]=0.5
    ce_mod = 4.0
    ce_alta = 1.0 - np.log(1.0 - 0.5*(1.0 - np.exp(-4.4))) / 0.55
    ax.axhline(0.5, color=ROLES["c2"], lw=1.4, ls="--")
    ax.scatter([5.0, ce_mod, ce_alta], [0.5, 0.5, 0.5], color=[t["fg"], ROLES["c1"], accent(theme)], s=70, zorder=7)
    ax.annotate("$CE_{fuerte} < CE_{mod} < E[w]$", xy=(ce_alta, 0.5), xytext=(1.2, 0.22), fontsize=9,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0.5, 10); ax.set_ylim(-0.05, 1.15)
    ax.set_xlabel("Riqueza ($w$)"); ax.set_ylabel("Utilidad normalizada $u(w)$")
    ax.legend(loc="lower right", frameon=False, fontsize=8.3)
    fig.suptitle("Mayor concavidad ($r_A = -u''/u'$) implica menor equivalente cierto y mayor prima", fontsize=11.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
