"""Panorama completo del curso de Teoria de Juegos (4 unidades: Informacion x Tiempo)."""
import sys
sys.path.insert(0, "figures")
from matplotlib.patches import FancyBboxPatch
from style import setup_eco, save, ROLES, THEMES, TINTS, accent, label


def _draw_box(ax, x, y, w, h, title, body, fill_color, border_color, theme):
    t = THEMES[theme]
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.18,rounding_size=0.22",
        facecolor=fill_color, edgecolor=border_color, linewidth=1.8, zorder=2
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2, y + h - 0.38, title,
        ha="center", va="top", fontsize=11.5, fontweight="bold",
        color=border_color, zorder=4
    )
    ax.text(
        x + w / 2, y + h / 2 - 0.25, body,
        ha="center", va="center", fontsize=9.6, linespacing=1.35,
        color=t["fg"], zorder=4
    )


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(8.6, 5.2))
    t = THEMES[theme]
    tints = TINTS[theme]

    # Ejes centrales con espacio abierto para las etiquetas centrales
    ax.plot([0.2, 3.45], [5.0, 5.0], color=t["muted"], lw=1.4, ls="--", zorder=1)
    ax.plot([6.55, 9.8], [5.0, 5.0], color=t["muted"], lw=1.4, ls="--", zorder=1)
    ax.plot([5.0, 5.0], [0.5, 4.42], color=t["muted"], lw=1.4, ls="--", zorder=1)
    ax.plot([5.0, 5.0], [5.58, 9.25], color=t["muted"], lw=1.4, ls="--", zorder=1)

    _draw_box(
        ax, 0.45, 5.55, 4.15, 3.55,
        "Unidad 2: Forma Estrategica",
        "Juegos simultaneos\nE.I.E.E.D. y Racionalizabilidad\nEquilibrio de Nash (Puras y Mixtas)\nSuma Cero (Maximin / Minimax)\nCournot y Bertrand",
        tints["save"], ROLES["budget"], theme
    )

    _draw_box(
        ax, 5.40, 5.55, 4.15, 3.55,
        "Unidades 1 y 3: Forma Extensiva",
        "Arboles (K, Z, R, P, H_i)\nAmenazas no creibles\nInduccion hacia atras y ENPS\nStackelberg y Rubinstein\nEquilibrio Perfecto",
        tints["excl"], ROLES["c1"], theme
    )

    _draw_box(
        ax, 0.45, 0.75, 4.15, 3.55,
        "Unidad 4 (I): Juegos Bayesianos",
        "Tipos privados y Naturaleza (N=0)\nCreencias comunes a priori\nEquilibrio de Bayes-Nash (BNE)\nCournot con costos privados\nSubastas",
        tints["debt"], ROLES["c2"], theme
    )

    _draw_box(
        ax, 5.40, 0.75, 4.15, 3.55,
        "Unidad 4 (II): Senalizacion y PBE",
        "Actualizacion de creencias (Bayes)\nEquilibrio Bayesiano Perfecto (PBE)\nSenalizacion en mercado laboral\nSeguros y seleccion adversa",
        tints["loss"], ROLES["alt"], theme
    )

    label(ax, 2.52, 9.68, "ESTATICO (Simultaneo)", t["fg"], theme, ha="center", va="center", fontsize=10.5)
    label(ax, 7.48, 9.68, "DINAMICO (Secuencial)", t["fg"], theme, ha="center", va="center", fontsize=10.5)
    label(ax, 5.0, 9.68, "Tiempo", accent(theme), theme, ha="center", va="center", fontsize=10.5)

    label(ax, 5.0, 5.0, "Informacion\nCompleta vs. Incompleta", accent(theme), theme, ha="center", va="center", fontsize=9.8)

    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.2, 10.1)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/panorama-curso", theme=th, outdir="public/assets/figures")
