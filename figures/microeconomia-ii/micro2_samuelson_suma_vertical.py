"""Bien privado (suma horizontal) vs. bien público (suma vertical de Samuelson)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/samuelson-suma-vertical"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 2, figsize=(10.6, 4.5))

    # Panel (a): Bien privado (rival -> suma horizontal de cantidades)
    ax = axes[0]
    p = np.linspace(0, 10, 200)
    x1 = np.maximum(0, 5 - 0.5*p)
    x2 = np.maximum(0, 5 - 0.5*p)
    xt = x1 + x2
    ax.plot(x1, p, color=ROLES["c1"], lw=2.0, ls="--", label="$RMS_1 = P$")
    ax.plot(x2 + 0.08, p, color=ROLES["c2"], lw=2.0, ls=":", label="$RMS_2 = P$")
    ax.plot(xt, p, color=accent(theme), lw=2.6, label="Demanda agregada $X = x_1 + x_2$")
    ax.axhline(5.0, color=t["muted"], lw=1.4, ls="-.")
    ax.scatter([2.5, 5.0], [5.0, 5.0], color=[ROLES["c1"], accent(theme)], s=65, zorder=6)
    ax.annotate(r"Mismo precio $P^*=5$," + "\n" + r"cantidades sumadas", xy=(5.0, 5.0), xytext=(4.8, 7.2), fontsize=8.8,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.set_title("(a) Bien privado: suma horizontal", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Cantidad ($X$)"); ax.set_ylabel("Precio / Disposición marginal ($)")
    ax.set_xlim(0, 11); ax.set_ylim(0, 11.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)

    # Panel (b): Bien publico (no rival -> suma vertical de RMS)
    ax = axes[1]
    G = np.linspace(0, 10, 200)
    rms1 = np.maximum(0, 6.0 - 0.6*G)
    rms2 = np.maximum(0, 4.0 - 0.4*G)
    rms_sum = rms1 + rms2
    ax.plot(G, rms1, color=ROLES["c1"], lw=2.0, ls="--", label="$RMS_1(G)$")
    ax.plot(G, rms2, color=ROLES["c2"], lw=2.0, ls=":", label="$RMS_2(G)$")
    ax.plot(G, rms_sum, color=accent(theme), lw=2.7, label=r"$\sum RMS_i(G)$ (suma vertical)")
    ax.axhline(4.0, color=ROLES["budget"], lw=2.2, label="$CMg_G = TMT = 4$")
    ax.scatter([6.0], [4.0], color=accent(theme), s=75, zorder=6)
    ax.annotate(r"Óptimo Samuelson $G^*=6$" + "\n" + r"$\sum RMS_i = TMT$", xy=(6.0, 4.0), xytext=(5.6, 6.8), fontsize=8.8,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.set_title("(b) Bien público: suma vertical", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Cantidad de bien público ($G$)")
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 11.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)

    fig.suptitle("Regla de Samuelson: suma horizontal (privados) frente a suma vertical (públicos)", fontsize=12, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
