"""Modelo de Stackelberg (1934) vs. Cournot: reaccion de la seguidora e isobeneficio de la lider."""
import sys
sys.path.insert(0, "figures")
import numpy as np
from style import setup_eco, save, ROLES, THEMES, accent, pure_axes, project, label, end_label


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(7.4, 4.8))
    t = THEMES[theme]

    # Normalizacion analitica: sea (M - c)/d = 12.
    # Reaccion seguidora: s2(q1) = 6 - 0.5*q1
    # Stackelberg: q1~ = 6, q2~ = 3. Beneficio lider pi1* = d * q1~ * (12 - q1~ - q2~) = d * 6 * 3 = 18*d.
    # Isobeneficio de la lider para nivel pi1 = 18*d:
    # q1 * (12 - q1 - q2) = 18  =>  q2 = 12 - q1 - 18/q1
    # Verificacion de tangencia en q1 = 6:
    # q2(6) = 12 - 6 - 3 = 3 (coincide con s2(6) = 3).
    # Pendiente isobeneficio en q1=6: dq2/dq1 = -1 + 18/36 = -0.5 (coincide con s2'(6) = -0.5).
    # Cournot: q1C = q2C = 4. Beneficio lider en Cournot = 4 * 4 = 16*d (curva superior).

    A = 12.0
    q1_s2 = np.linspace(0.0, 12.0, 200)
    q2_s2 = 6.0 - 0.5 * q1_s2

    q1_r1 = np.linspace(0.0, 6.0, 200)
    q2_r1 = 12.0 - 2.0 * q1_r1

    # Isobeneficio tangente de Stackelberg (pi1 = 18)
    q1_iso = np.linspace(1.85, 10.15, 250)
    q2_iso = 12.0 - q1_iso - 18.0 / q1_iso

    ax.plot(q1_s2, q2_s2, color=ROLES["c2"], lw=2.8, zorder=3)
    ax.plot(q1_r1, q2_r1, color=t["muted"], lw=1.6, ls="--", zorder=2)
    ax.plot(q1_iso[q2_iso >= 0], q2_iso[q2_iso >= 0], color=ROLES["c1"], lw=2.4, zorder=3)

    # Puntos exactos: Stackelberg (6, 3) y Cournot (4, 4)
    ax.plot(6.0, 3.0, "o", ms=10, color=accent(theme), zorder=6)
    project(ax, 6.0, 3.0, theme)
    ax.plot(4.0, 4.0, "s", ms=8, color=ROLES["alt"], zorder=5)

    # Etiquetas en zonas abiertas
    label(ax, 9.6, 1.85, "s2(q1)", ROLES["c2"], theme, ha="left", fontsize=10.5)
    label(ax, 1.75, 9.9, "R1(q2) Cournot", t["muted"], theme, ha="left", fontsize=9.8)
    label(ax, 6.5, 6.2, "Isobeneficio pi1*", ROLES["c1"], theme, ha="left", fontsize=10.0)
    label(ax, 6.25, 3.45, "Stackelberg (q1~, q2~)", accent(theme), theme, ha="left", fontsize=10.2)
    label(ax, 4.2, 4.55, "Cournot (q1*C, q2*C)", ROLES["alt"], theme, ha="left", fontsize=10.0)

    ax.set_xlim(0.0, 13.6)
    ax.set_ylim(0.0, 11.2)
    pure_axes(
        ax,
        [4.0, 6.0, 12.0], ["(M-c)/3d", "(M-c)/2d", "(M-c)/d"],
        [3.0, 4.0, 6.0], ["(M-c)/4d", "(M-c)/3d", "(M-c)/2d"],
        xlabel="Produccion lider (q1)",
        ylabel="Produccion seguidora (q2)"
    )
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/stackelberg-vs-cournot", theme=th, outdir="public/assets/figures")
