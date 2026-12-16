"""Equilibrio competitivo, bienestar y telaraña convergente"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/equilibrio-parcial-y-telarana"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    Q = np.linspace(0, 10, 200)
    ax1.fill_between(Q[Q <= 5], 6, 11 - Q[Q <= 5], facecolor=TINTS[theme]["excl"], edgecolor="none", zorder=1, label="$EC$")
    ax1.fill_between(Q[Q <= 5], 1 + Q[Q <= 5], 6, facecolor=TINTS[theme]["save"], edgecolor="none", zorder=1, label="$EP$")
    ax1.plot(Q, 11 - Q, color=ROLES["c1"], lw=2.5, label="Demanda $D$")
    ax1.plot(Q, 1 + Q, color=ROLES["c2"], lw=2.5, label="Oferta $S$")
    ax1.scatter([5], [6], color=t["fg"], s=70, zorder=5)
    ax1.text(2.0, 7.2, "$EC$", fontweight="bold", color=ROLES["c1"], fontsize=11, bbox=halo(theme))
    ax1.text(2.0, 4.4, "$EP$", fontweight="bold", color=accent(theme), fontsize=11, bbox=halo(theme))
    ax1.set_title("Excedentes del mercado ($EC + EP$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$Q$"); ax1.set_ylabel("$P$"); ax1.set_xlim(0, 10.5); ax1.set_ylim(0, 12)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax2.plot(Q, 12 - 1.2*Q, color=ROLES["c1"], lw=2.4, label="Demanda ($|D'|$ menor)")
    ax2.plot(Q, 2 + 1.6*Q, color=ROLES["c2"], lw=2.4, label="Oferta ($S'$ mayor)")
    q_curr = 1.2
    for _ in range(4):
        p_d = 12 - 1.2 * q_curr
        q_next = (p_d - 2) / 1.6
        ax2.plot([q_curr, q_curr], [2 + 1.6*q_curr, p_d], color=ROLES["endow"], lw=1.5, ls="--")
        ax2.plot([q_curr, q_next], [p_d, p_d], color=ROLES["endow"], lw=1.5, ls="--")
        q_curr = q_next
    ax2.set_title("Telaraña convergente", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$Q_t$"); ax2.set_ylabel("$P_t$"); ax2.set_xlim(0, 8); ax2.set_ylim(0, 13)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.suptitle("Equilibrio parcial estático y ajuste dinámico", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
