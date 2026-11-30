"""Equilibrio laboral: desempleo voluntario vs. involuntario. Clase 20."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, OUTDIR_MD, label, end_label, pure_axes


def w_nd(N):
    return 3.2 * (np.maximum(N, 0.3) / 5.0) ** (-0.45)


def w_ns(N, h=10.0):
    return 1.55 * N / (h - N + 1.8)


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.8, 4.8))
    t = THEMES[theme]
    h = 10.0
    N = np.linspace(0.7, 9.3, 300)

    ax.plot(N, w_nd(N), color=ROLES["c1"], lw=2.6)
    end_label(ax, 9.45, w_nd(9.3), "Nd", ROLES["c1"], ha="left")

    ax.plot(N, w_ns(N, h), color=ROLES["budget"], lw=2.6)
    end_label(ax, 9.45, w_ns(9.3, h), "Ns", ROLES["budget"], ha="left")

    # Equilibrio competitivo
    idx = int(np.argmin(np.abs(w_nd(N) - w_ns(N, h))))
    Nstar, wstar = N[idx], w_nd(N[idx])
    ax.plot(Nstar, wstar, "o", ms=7, color=t["fg"], zorder=5)
    ax.plot([Nstar, Nstar], [0, wstar], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    ax.plot([0, Nstar], [wstar, wstar], color=t["muted"], lw=1.1, ls=(0, (3, 3)))
    label(ax, Nstar, -0.42, "N*", t["fg"], theme, fontsize=11)
    label(ax, -0.25, wstar, "w*", t["fg"], theme, fontsize=11, ha="right")

    # Salario minimo rigido wbar > w*
    wbar = 4.6
    Nbar = N[int(np.argmin(np.abs(w_nd(N) - wbar)))]
    Nsbar = N[int(np.argmin(np.abs(w_ns(N, h) - wbar)))]

    ax.axhline(wbar, color=ROLES["alt"], lw=1.8, ls=(0, (5, 4)))
    label(ax, 0.25, wbar + 0.32, "w̄ (rígido)", ROLES["alt"], theme, fontsize=10.5, ha="left")
    ax.plot([Nbar, Nbar], [0, wbar], color=ROLES["alt"], lw=1.2, ls=(0, (3, 3)))
    ax.plot([Nsbar, Nsbar], [0, wbar], color=ROLES["c2"], lw=1.2, ls=(0, (3, 3)))
    ax.plot(Nbar, wbar, "o", ms=7, color=ROLES["alt"], zorder=5)
    ax.plot(Nsbar, wbar, "o", ms=7, color=ROLES["c2"], zorder=5)
    label(ax, Nbar, -0.42, "N̄", ROLES["alt"], theme, fontsize=11)
    label(ax, Nsbar, -0.42, "Ns(w̄)", ROLES["c2"], theme, fontsize=11)

    # Asintota h
    ax.axvline(h, color=t["muted"], lw=1.4, ls=(0, (5, 4)))
    label(ax, h + 0.2, -0.42, "h", t["muted"], theme, fontsize=11, ha="left")

    # Llaves de desempleo
    ax.annotate("", xy=(Nsbar, 0.55), xytext=(Nbar, 0.55),
                arrowprops=dict(arrowstyle="<->", color=ROLES["alt"], lw=1.8))
    label(ax, 0.5 * (Nbar + Nsbar), 1.05, "Desemp. involuntario", ROLES["alt"], theme, fontsize=9.5)

    ax.annotate("", xy=(h, 0.55), xytext=(Nsbar, 0.55),
                arrowprops=dict(arrowstyle="<->", color=ROLES["c2"], lw=1.8))
    label(ax, 0.5 * (Nsbar + h), 1.55, "Voluntario", ROLES["c2"], theme, fontsize=9.5)

    ax.set_xlim(0, 11.4)
    ax.set_ylim(-0.75, 7.8)
    pure_axes(ax, [0], ["0"], [0], ["0"], xlabel="N", ylabel="w")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "macroeconomia/equilibrio-laboral-rigidez", theme=th, outdir=OUTDIR_MD)
