"""Flujo circular económico integrado en la biosfera"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from matplotlib.patches import FancyBboxPatch
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/flujo-circular-biosfera"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(8.2, 5.0))
    ax.axis("off")
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.2)

    # Marco de la biosfera
    ax.add_patch(FancyBboxPatch((0.3, 0.3), 9.4, 5.4, boxstyle="round,pad=0.15,rounding_size=0.3",
                                facecolor=TINTS[theme]["save"], edgecolor=ROLES["budget"], lw=2.0, ls="--"))
    ax.text(5.0, 5.42, "BIOSFERA (recursos finitos, energía solar y sumidero de residuos)",
            ha="center", va="center", fontsize=10, fontweight="bold", color=ROLES["budget"])

    def box(x, y, w, h, title, sub, col, tint):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.2",
                                    facecolor=tint, edgecolor=col, lw=2.0))
        ax.text(x + w/2, y + h*0.5, f"{title}\n{sub}", ha="center", va="center", fontsize=9.2, fontweight="bold", color=t["fg"])

    box(1.1, 2.3, 2.3, 1.3, "Hogares", "Consumo y dotaciones", ROLES["c1"], TINTS[theme]["excl"])
    box(6.6, 2.3, 2.3, 1.3, "Empresas", "Producción $Y=F(K,L,R)$", ROLES["c2"], TINTS[theme]["save"])
    box(3.85, 3.85, 2.3, 0.9, "Mercado de Bienes", "Precios $P_x, P_y$", accent(theme), ("#ffffff" if theme == "light" else "#0f172a"))
    box(3.85, 1.15, 2.3, 0.9, "Mercado de Factores", "Salarios $w$, rentas $r$", ROLES["alt"], ("#ffffff" if theme == "light" else "#0f172a"))

    # Flechas circuito económico
    kw1 = dict(arrowstyle="->", lw=2.0, color=ROLES["c1"], mutation_scale=13)
    kw2 = dict(arrowstyle="->", lw=2.0, color=ROLES["c2"], mutation_scale=13)
    ax.annotate("", xy=(3.8, 4.35), xytext=(2.25, 3.65), arrowprops=kw1)
    ax.annotate("", xy=(7.75, 3.65), xytext=(6.2, 4.35), arrowprops=kw1)
    ax.annotate("", xy=(6.2, 1.6), xytext=(7.75, 2.25), arrowprops=kw2)
    ax.annotate("", xy=(2.25, 2.25), xytext=(3.8, 1.6), arrowprops=kw2)

    ax.text(2.4, 4.35, "Gasto", fontsize=8.5, fontweight="bold", color=ROLES["c1"], bbox=halo(theme))
    ax.text(7.55, 4.35, "Ingresos", fontsize=8.5, fontweight="bold", color=ROLES["c1"], ha="right", bbox=halo(theme))
    ax.text(8.25, 1.55, "Trabajo y capital", fontsize=8.5, fontweight="bold", color=ROLES["c2"], ha="left", bbox=halo(theme))
    ax.text(1.75, 1.55, "Ingreso $M_i$", fontsize=8.5, fontweight="bold", color=ROLES["c2"], ha="right", bbox=halo(theme))

    # Flujos ecológicos
    ax.annotate("Insumos naturales ($R$)", xy=(7.8, 3.68), xytext=(7.8, 4.95),
                ha="center", fontsize=8.5, fontweight="bold", color=ROLES["budget"],
                arrowprops=dict(arrowstyle="->", lw=1.8, color=ROLES["budget"]), bbox=halo(theme))
    ax.annotate("Emisiones y residuos", xy=(5.0, 0.42), xytext=(5.0, 1.02),
                ha="center", fontsize=8.5, fontweight="bold", color="#e11d48",
                arrowprops=dict(arrowstyle="->", lw=1.8, color="#e11d48"), bbox=halo(theme))

    fig.suptitle("Economía de mercado incrustada en la biosfera", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
