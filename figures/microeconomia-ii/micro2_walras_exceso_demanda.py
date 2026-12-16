"""Equilibrio walrasiano, exceso de demanda y mecanismo de tâtonnement"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/walras-exceso-demanda"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.4, 4.7))
    p = np.linspace(0.35, 3.2, 300)
    # Zx(p) = 4/p - 2 (Cobb-Douglas con dotacion agregada)
    Zx = 4.0 / p - 2.0
    ax.axhline(0, color=t["edge"], lw=1.4)
    ax.fill_between(p, 0, Zx, where=(Zx > 0), color=TINTS[theme]["loss"], label=r"Exceso de demanda ($Z_x > 0 \Rightarrow P_x \uparrow$)")
    ax.fill_between(p, 0, Zx, where=(Zx < 0), color=TINTS[theme]["excl"], label=r"Exceso de oferta ($Z_x < 0 \Rightarrow P_x \downarrow$)")
    ax.plot(p, Zx, color=ROLES["c1"], lw=2.6, label=r"$Z_x(P_x/P_y) = \frac{4}{P_x/P_y} - 2$")

    ax.scatter([2.0], [0.0], color=accent(theme), s=80, zorder=6)
    ax.annotate(r"Equilibrio Walrasiano" + "\n" + r"$(P_x/P_y)^*=2, Z_x=0$", xy=(2.0, 0.0), xytext=(2.05, 3.8),
                fontsize=9.5, fontweight="bold", color=accent(theme),
                arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.annotate("", xy=(1.85, -0.5), xytext=(1.1, -0.5), arrowprops=dict(arrowstyle="->", lw=2.0, color="#e11d48"))
    ax.annotate("", xy=(2.15, 0.5), xytext=(2.85, 0.5), arrowprops=dict(arrowstyle="->", lw=2.0, color=ROLES["c1"]))
    ax.text(0.55, 6.8, r"Por Ley de Walras:" + "\n" + r"$P_x Z_x + P_y Z_y = 0$", fontsize=9, color=t["fg"], bbox=halo(theme))

    ax.set_xlim(0.3, 3.3); ax.set_ylim(-2.2, 8.5)
    ax.set_xlabel("Precio relativo ($P_x / P_y$)"); ax.set_ylabel("Exceso de demanda agregada $Z_x$")
    ax.legend(loc="upper right", frameon=False, fontsize=8.3)
    fig.suptitle("Estabilidad walrasiana y Ley de Walras en el mercado de X", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
