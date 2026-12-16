"""Estabilidad dinámica de la telaraña: convergente vs divergente"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from style import setup_eco, setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-i/telarana-convergente-vs-divergente"

def draw(theme="light"):
    t = THEMES[theme]
    fig, (ax1, ax2) = setup_grid(theme, 1, 2, figsize=(10.2, 4.4))
    Q = np.linspace(0, 7.2, 200)
    ax1.plot(Q, 12 - 1.0*Q, color=ROLES["c1"], lw=2.3, label="$D$: $P=12-Q$")
    ax1.plot(Q, 2 + 1.5*Q, color=ROLES["c2"], lw=2.3, label="$S$: $P=2+1.5Q$")
    q_curr = 1.5
    for _ in range(4):
        pd = 12 - q_curr; qn = (pd - 2)/1.5
        ax1.plot([q_curr, q_curr, qn], [2+1.5*q_curr, pd, pd], color=accent(theme), lw=1.5, ls="--")
        q_curr = qn
    ax1.set_title("Convergente ($|D'| < S'$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax1.set_xlabel("$Q_t$"); ax1.set_ylabel("$P_t$"); ax1.set_xlim(0, 9.6); ax1.set_ylim(0, 13.5)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax2.plot(Q, 11 - 1.5*Q, color=ROLES["c1"], lw=2.3, label="$D$: $P=11-1.5Q$")
    ax2.plot(Q, 3 + 0.8*Q, color=ROLES["c2"], lw=2.3, label="$S$: $P=3+0.8Q$")
    q_curr = 2.6
    for _ in range(3):
        pd = 11 - 1.5*q_curr; qn = (pd - 3)/0.8
        ax2.plot([q_curr, q_curr, qn], [3+0.8*q_curr, pd, pd], color=ROLES["c2"], lw=1.5, ls="--")
        q_curr = qn
    ax2.set_title("Divergente ($|D'| > S'$)", fontsize=11, fontweight="bold", color=t["fg"])
    ax2.set_xlabel("$Q_t$"); ax2.set_xlim(0, 9.6); ax2.set_ylim(0, 13.5)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.5)
    fig.suptitle("Condición de estabilidad en el modelo de la telaraña", fontsize=13, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        fig = draw(th)
        save(fig, SLUG, th, outdir=OUTDIR_MD)
