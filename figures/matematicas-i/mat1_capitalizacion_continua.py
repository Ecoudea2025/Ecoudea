"""Capitalizacion discreta (1 + r/n)^(nt) convergiendo a continua e^(rt) (Matematicas I, Clase 06A)."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, accent, pure_axes, label, end_label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.6, 4.8))

    # r = 0.25 (25% anual), t in [0, 8]
    t = np.linspace(0.0, 8.0, 200)
    r = 0.25
    y_cont = np.exp(r * t)
    y_m4 = (1.0 + r / 4.0) ** (4.0 * t)
    y_m1 = (1.0 + r) ** t

    ax.plot(t, y_cont, color=accent(theme), lw=2.8, zorder=4)
    ax.plot(t, y_m4, color=ROLES["c2"], lw=2.2, ls="--", zorder=3)
    ax.plot(t, y_m1, color=ROLES["c1"], lw=2.2, ls=":", zorder=3)

    end_label(ax, 8.22, y_cont[-1] + 0.15, "Continua: e^(rt)", accent(theme), ha="left", fontsize=9.8)
    end_label(ax, 8.22, y_m4[-1] - 0.18, "Trimestral (n=4)", ROLES["c2"], ha="left", fontsize=9.6)
    end_label(ax, 8.22, y_m1[-1], "Anual (n=1)", ROLES["c1"], ha="left", fontsize=9.6)

    label(ax, 2.5, 4.8, "Mayor frecuencia n -> limite e^(rt)", accent(theme), theme, ha="center", fontsize=10.0)

    ax.set_xlim(0.0, 10.6)
    ax.set_ylim(0.8, 8.2)
    pure_axes(ax, [0, 2, 4, 6, 8], ["0", "2", "4", "6", "8"], [1, 2, 4, 6], ["1", "2", "4", "6"],
              xlabel="Tiempo (t)", ylabel="Monto acumulado A(t)/P")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "matematicas-i/capitalizacion-continua", theme=th, outdir="public/assets/figures")
