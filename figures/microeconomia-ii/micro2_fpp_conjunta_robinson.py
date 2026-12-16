"""FPP conjunta quebrada de Robinson y Viernes (ventaja comparativa)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_eco, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/fpp-conjunta-robinson"

def draw(theme="light"):
    t = THEMES[theme]
    fig, ax = setup_eco(theme, figsize=(7.5, 4.9))
    # Robinson: max X=10, max Y=20 (TMT_R = 2)
    # Viernes: max X=20, max Y=10 (TMT_V = 0.5)
    # FPP conjunta: (0,30) -> (20,20) -> (30,0)
    ax.fill_between([0, 20, 30], [0, 0, 0], [30, 20, 0], color=TINTS[theme]["save"], label="Frontera conjunta eficiente")
    ax.plot([0, 20, 30], [30, 20, 0], color=accent(theme), lw=2.8, label="FPP conjunta (quebrada)")
    ax.plot([0, 10], [20, 0], color=ROLES["c1"], lw=1.8, ls="--", label="Robinson ($TMT_R = 2$)")
    ax.plot([0, 20], [10, 0], color=ROLES["c2"], lw=1.8, ls=":", label="Viernes ($TMT_V = 0.5$)")

    ax.scatter([20], [20], color=accent(theme), s=80, zorder=7)
    ax.annotate(r"Vértice de especialización $(20, 20)$" + "\n" + r"Viernes hace todo $X$; Robinson todo $Y$",
                xy=(20, 20), xytext=(8.5, 25.5), fontsize=9, fontweight="bold", color=accent(theme),
                arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))

    ax.set_xlim(0, 33); ax.set_ylim(0, 33)
    ax.set_xlabel("Peces ($X$)"); ax.set_ylabel("Cocos ($Y$)")
    ax.legend(loc="upper right", frameon=False, fontsize=8.3)
    fig.suptitle("FPP conjunta y ventaja comparativa en Robinson y Viernes", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.97)
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
