"""Desigualdad de Jensen, equivalente cierto y prima de riesgo"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/jensen-equivalente-cierto"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    w = np.linspace(0.5, 16.5, 300)
    u = np.sqrt(w)
    w1, w2 = 1.0, 16.0
    ew = 0.5*w1 + 0.5*w2  # 8.5
    eu = 0.5*np.sqrt(w1) + 0.5*np.sqrt(w2)  # 2.5
    ce = eu**2  # 6.25
    u_ew = np.sqrt(ew)  # 2.915

    ax.plot(w, u, color=ROLES["c1"], lw=2.6, label=r"Utilidad cóncava $u(w) = \sqrt{w}$")
    ax.plot([w1, w2], [np.sqrt(w1), np.sqrt(w2)], color=ROLES["c2"], lw=1.9, ls="--", label="Cuerda de la lotería $L$")
    ax.plot([ce, ew], [eu, eu], color=accent(theme), lw=2.8, label=r"Prima de riesgo $\pi = E[w] - CE$")
    ax.plot([ew, ew], [eu, u_ew], color="#e11d48", lw=2.2, ls=":")
    ax.plot([ce, ce], [0, eu], color=t["muted"], lw=1.2, ls=":")
    ax.plot([ew, ew], [0, eu], color=t["muted"], lw=1.2, ls=":")

    ax.scatter([w1, w2, ce, ew, ew], [1.0, 4.0, eu, eu, u_ew],
               color=[ROLES["c1"], ROLES["c1"], accent(theme), ROLES["c2"], "#e11d48"], s=65, zorder=7)
    ax.annotate("$CE = 6.25$", xy=(ce, 0.1), xytext=(ce-1.2, 0.45), fontsize=9, fontweight="bold", color=accent(theme), bbox=halo(theme))
    ax.annotate("$E[w] = 8.5$", xy=(ew, 0.1), xytext=(ew+0.3, 0.45), fontsize=9, fontweight="bold", color=ROLES["c2"], bbox=halo(theme))
    ax.annotate(r"$u(E[w]) > E[u(w)]$" + "\n" + r"(Jensen)", xy=(ew, u_ew), xytext=(10.2, 3.35), fontsize=9,
                fontweight="bold", color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))

    ax.set_xlim(0, 17.2); ax.set_ylim(0, 4.4)
    ax.set_xlabel("Riqueza ($w$)"); ax.set_ylabel("Utilidad $u(w)$")
    ax.legend(loc="lower right", frameon=False, fontsize=8.2)
    fig.suptitle("Aversión al riesgo: desigualdad de Jensen, equivalente cierto y prima", fontsize=12, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
