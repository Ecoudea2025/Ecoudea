"""Externalidades de red, masa crítica y equilibrios múltiples"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/redes-masa-critica"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    n = np.linspace(0, 1, 300)
    # p(n) = 4 * n * (1 - n), costo c = 0.64 -> n1 = 0.2, n2 = 0.8
    p = 4.0 * n * (1.0 - n)
    c = 0.64

    ax.fill_between(n, c, p, where=(p >= c), color=TINTS[theme]["save"], label=r"Zona de expansión ($p(n) > c \Rightarrow n \uparrow$)")
    ax.plot(n, p, color=ROLES["c1"], lw=2.6, label="Disposición a pagar $p(n) = 4n(1-n)$")
    ax.axhline(c, color=ROLES["c2"], lw=2.0, ls="--", label="Costo marginal $c = 0.64$")

    ax.scatter([0.0, 0.2, 0.8], [0.0, c, c], color=[ROLES["c1"], "#e11d48", accent(theme)], s=75, zorder=7)
    ax.annotate(r"Masa crítica $n_1=0.2$" + "\n" + r"(inestable)", xy=(0.2, c), xytext=(0.06, 0.92), fontsize=9,
                fontweight="bold", color="#e11d48", arrowprops=dict(arrowstyle="->", color="#e11d48"), bbox=halo(theme))
    ax.annotate(r"Equilibrio estable" + "\n" + r"$n_2=0.8$", xy=(0.8, c), xytext=(0.66, 0.92), fontsize=9,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.annotate("", xy=(0.05, 0.54), xytext=(0.17, 0.54), arrowprops=dict(arrowstyle="->", lw=2.0, color="#e11d48"))
    ax.annotate("", xy=(0.68, 0.54), xytext=(0.32, 0.54), arrowprops=dict(arrowstyle="->", lw=2.0, color=accent(theme)))
    ax.annotate("", xy=(0.82, 0.54), xytext=(0.95, 0.54), arrowprops=dict(arrowstyle="->", lw=2.0, color=ROLES["c1"]))

    ax.set_xlim(-0.02, 1.03); ax.set_ylim(-0.05, 1.18)
    ax.set_xlabel("Fracción de usuarios conectados ($n$)"); ax.set_ylabel("Precio y Costo ($)")
    ax.legend(loc="lower center", frameon=False, fontsize=8.2)
    fig.suptitle("Economía de redes: masa crítica y equilibrios múltiples", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
