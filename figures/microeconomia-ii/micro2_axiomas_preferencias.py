"""Axiomas de preferencias: monotonicidad local y convexidad estricta"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from matplotlib.patches import Circle, Polygon
from style import setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/axiomas-preferencias"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 2, figsize=(10.6, 4.5))

    ax = axes[0]
    x = np.linspace(1.2, 9.5, 200)
    y = 16 / x
    ax.fill_between(x, y, 10, color=TINTS[theme]["save"], label="Conjunto superior $U(z) > U(x)$")
    ax.plot(x, y, color=ROLES["c1"], lw=2.4, label="Indiferencia $U=16$")
    ax.scatter([4], [4], color=t["fg"], s=65, zorder=6)
    ax.add_patch(Circle((4, 4), 1.15, facecolor="none", edgecolor=accent(theme), lw=1.8, ls="--", zorder=5))
    ax.scatter([4.7], [4.7], color=accent(theme), s=65, zorder=7)
    ax.annotate("$x$", xy=(4, 4), xytext=(2.8, 3.0), fontsize=10, fontweight="bold", color=t["fg"],
                arrowprops=dict(arrowstyle="->", color=t["fg"]), bbox=halo(theme))
    ax.annotate(r"$z \in B_\varepsilon(x)$" + "\n" + r"$z \succ x$", xy=(4.7, 4.7), xytext=(6.0, 6.2), fontsize=9.5,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.set_title("(a) No saciabilidad local (LNS)", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); ax.set_xlim(0.5, 10.4); ax.set_ylim(0.5, 10.4); ax.set_xticks([2,4,6,8,10]); ax.set_yticks([2,4,6,8,10])
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)

    ax = axes[1]
    ax.fill_between(x, y, 10, color=TINTS[theme]["excl"], label="Conjunto estrictamente convexo")
    ax.plot(x, y, color=ROLES["c1"], lw=2.4)
    ax.plot([2, 8], [8, 2], color=ROLES["c2"], lw=2.0, ls="--", label=r"Combinación $\lambda A + (1-\lambda)B$")
    ax.scatter([2, 8, 5], [8, 2, 5], color=[ROLES["c1"], ROLES["c1"], accent(theme)], s=65, zorder=6)
    ax.text(2.25, 8.2, "$A$", fontsize=10, fontweight="bold", color=ROLES["c1"], bbox=halo(theme))
    ax.text(8.15, 2.2, "$B$", fontsize=10, fontweight="bold", color=ROLES["c1"], bbox=halo(theme))
    ax.annotate(r"Promedio $C$" + "\n" + r"$U(C) = 25 > 16$", xy=(5, 5), xytext=(5.6, 6.8), fontsize=9.5,
                fontweight="bold", color=accent(theme), arrowprops=dict(arrowstyle="->", color=accent(theme)), bbox=halo(theme))
    ax.set_title("(b) Convexidad estricta", fontsize=11, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x_1$"); ax.set_xlim(0.5, 10.4); ax.set_ylim(0.5, 10.4); ax.set_xticks([2,4,6,8,10]); ax.set_yticks([2,4,6,8,10])
    ax.legend(loc="upper right", frameon=False, fontsize=8.5)

    fig.suptitle("Axiomas que garantizan precios de equilibrio y eficiencia", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
