"""Geometría comparada de RMS, TTS y TMT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from style import setup_grid, ROLES, THEMES, TINTS, accent, halo, save, OUTDIR_MD

SLUG = "microeconomia-ii/diferenciacion-rms-tts-tmt"

def draw(theme="light"):
    t = THEMES[theme]
    fig, axes = setup_grid(theme, 1, 2, figsize=(10.6, 4.5))

    ax = axes[0]
    x = np.linspace(1.3, 9.5, 200)
    ax.plot(x, 16 / x, color=ROLES["c1"], lw=2.5, label=r"Indiferencia ($U=\bar{U}$) / Isocuanta ($Q=\bar{Q}$)")
    xt = np.linspace(1.5, 7.2, 60)
    ax.plot(xt, 8 - xt, color=ROLES["c2"], lw=1.8, ls="--", label="Tangente: pendiente $= -RMS$ o $-TTS$")
    ax.scatter([4], [4], color=accent(theme), s=70, zorder=6)
    ax.annotate(r"Punto $(4,4)$" + "\n" + r"$RMS = Umg_x/Umg_y$", xy=(4, 4), xytext=(5.1, 6.2), fontsize=9.5,
                fontweight="bold", color=t["fg"], arrowprops=dict(arrowstyle="->", color=t["fg"]), bbox=halo(theme))
    ax.set_title("(a) Curvas convexas: Consumo ($RMS$) y Producción ($TTS$)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("$x$ (o factor $L$)"); ax.set_ylabel("$y$ (o factor $K$)")
    ax.set_xlim(0.5, 10); ax.set_ylim(0.5, 10.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)

    ax = axes[1]
    X = np.linspace(0, 10, 250)
    Y = np.sqrt(np.maximum(0, 100 - X**2))
    ax.fill_between(X, 0, Y, color=TINTS[theme]["save"], label="Conjunto factible de producción")
    ax.plot(X, Y, color=ROLES["budget"], lw=2.5, label=r"FPP cóncava ($\bar{L}$ constante)")
    x0, y0 = 6.0, 8.0
    slope = -x0 / y0
    Xt = np.linspace(2.2, 9.5, 60)
    ax.plot(Xt, y0 + slope*(Xt - x0), color=accent(theme), lw=1.8, ls="--", label="Tangente: $-TMT = -PMg_{Ly}/PMg_{Lx}$")
    ax.scatter([x0], [y0], color=accent(theme), s=70, zorder=6)
    ax.annotate(r"$(6, 8)$" + "\n" + r"$TMT = CMg_x/CMg_y = 0.75$", xy=(x0, y0), xytext=(1.5, 3.2), fontsize=9.5,
                fontweight="bold", color=t["fg"], arrowprops=dict(arrowstyle="->", color=t["fg"]), bbox=halo(theme))
    ax.set_title("(b) FPP cóncava: Transformación ($TMT$)", fontsize=10.5, fontweight="bold", color=t["fg"])
    ax.set_xlabel("Bien $X$"); ax.set_ylabel("Bien $Y$")
    ax.set_xlim(0, 11); ax.set_ylim(0, 11.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)

    fig.suptitle("Diferenciación geométrica: convexidad en elección vs. concavidad en FPP", fontsize=12.5, fontweight="bold", color=t["fg"], y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    return fig

if __name__ == "__main__":
    for th in ("light", "dark"):
        save(draw(th), SLUG, th, outdir=OUTDIR_MD)
