"""Curvas de mejor respuesta en el Duopolio de Cournot (1838) vs. colusion."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, project, label, end_label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.2, 4.8))
    t = THEMES[theme]

    # Normalizacion analitica: sea A = a - c = 6.
    # R1(q2) = (A - q2)/2 = 3 - 0.5*q2
    # R2(q1) = (A - q1)/2 = 3 - 0.5*q1
    # Equilibrio de Cournot: q1* = q2* = A/3 = 2.0
    # Punto de monopolio simetrico (colusion): q1^m = q2^m = A/4 = 1.5
    A = 6.0
    q = np.linspace(0.0, A, 200)
    r1_q1 = 0.5 * (A - q)  # q1 = R1(q2) => q2 = A - 2*q1
    r2_q2 = 0.5 * (A - q)  # q2 = R2(q1)

    # Graficamos en el plano (q1, q2):
    # R1: q1 = 3 - 0.5*q2  <=> q2 = 6 - 2*q1 (para q1 in [0, 3])
    q1_r1 = np.linspace(0.0, 3.0, 200)
    q2_r1 = A - 2.0 * q1_r1

    # R2: q2 = 3 - 0.5*q1 (para q1 in [0, 6])
    q1_r2 = np.linspace(0.0, 6.0, 200)
    q2_r2 = 0.5 * (A - q1_r2)

    ax.plot(q1_r1, q2_r1, color=ROLES["c1"], lw=2.6, zorder=3)
    ax.plot(q1_r2, q2_r2, color=ROLES["c2"], lw=2.6, zorder=3)

    # Equilibrio de Cournot (2, 2)
    qc = A / 3.0
    ax.plot(qc, qc, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, qc, qc, theme)

    # Punto de colusion / monopolio (1.5, 1.5)
    qm = A / 4.0
    ax.plot(qm, qm, "s", ms=8, color=ROLES["alt"], zorder=5)

    # Etiquetas protegidas
    label(ax, 0.72, 4.95, "R1(q2) = (a-c-q2)/2", ROLES["c1"], theme, ha="left", fontsize=10.2)
    label(ax, 4.4, 1.35, "R2(q1) = (a-c-q1)/2", ROLES["c2"], theme, ha="left", fontsize=10.2)
    label(ax, qc + 0.28, qc + 0.35, "Cournot: (a-c)/3", accent(theme), theme, ha="left", fontsize=10.5)
    label(ax, qm - 0.22, qm - 0.52, "Colusion: (a-c)/4", ROLES["alt"], theme, ha="right", fontsize=10.0)

    ax.set_xlim(0.0, 6.8)
    ax.set_ylim(0.0, 6.5)
    pure_axes(
        ax,
        [qm, qc, 3.0, 6.0], ["(a-c)/4", "(a-c)/3", "(a-c)/2", "a-c"],
        [qm, qc, 3.0, 6.0], ["(a-c)/4", "(a-c)/3", "(a-c)/2", "a-c"],
        xlabel="Produccion firma i (q_i)",
        ylabel="Produccion firma j (q_j)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/cournot-mejores-respuestas", theme=th, outdir="public/assets/figures")
