"""Economía Clásica M2 Fig 1: Diagrama de flujo del método científico (Bolaños, Anexo 2)."""
import sys
sys.path.insert(0, "figures")
import matplotlib.patches as patches
from style import (
    setup_eco, save, ROLES, THEMES, OUTDIR_MD,
    accent, label, flow
)


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(9.2, 4.0))
    t = THEMES[theme]
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.2)

    bg_box = "#faf8f1" if theme == "light" else "#0f172a"
    nodes = [
        (0.4, 2.3, 2.3, 1.2, "Realidad\nCompleja", ROLES["c2"]),
        (3.4, 2.3, 2.3, 1.2, "Teoría\nGeneral", ROLES["c1"]),
        (6.4, 2.3, 2.3, 1.2, "Modelos de\nla Teoría", ROLES["budget"]),
        (9.4, 2.3, 2.3, 1.2, "Validación\nEmpírica", accent(theme)),
    ]
    for x, y, w, h, txt, col in nodes:
        rect = patches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.12,rounding_size=0.18",
            facecolor=bg_box, edgecolor=col, linewidth=2.2, zorder=3
        )
        ax.add_patch(rect)
        label(ax, x + w / 2, y + h / 2, txt, col, theme, ha="center", fontsize=10.5)

    # Flechas hacia adelante
    flow(ax, (3.32, 2.9), (2.78, 2.9), ROLES["c1"], lw=2.0)
    label(ax, 3.05, 3.85, "Abstracción\nprogresiva", t["fg"], theme, ha="center", fontsize=9.5)

    flow(ax, (6.32, 2.9), (5.78, 2.9), ROLES["budget"], lw=2.0)
    label(ax, 6.05, 3.85, "Concretización\nprogresiva", t["fg"], theme, ha="center", fontsize=9.5)

    flow(ax, (9.32, 2.9), (8.78, 2.9), accent(theme), lw=2.0)
    label(ax, 9.05, 3.85, "Contrastación", t["fg"], theme, ha="center", fontsize=9.5)

    # Retorno crítico por debajo (carril + flecha)
    ax.plot([10.55, 10.55, 1.55], [2.2, 0.95, 0.95], color=ROLES["c2"], lw=1.9, ls="--", zorder=2)
    flow(ax, (1.55, 2.2), (1.55, 0.95), ROLES["c2"], lw=1.9, dashed=True)
    label(ax, 6.0, 0.55, "Retorno crítico y revisión de supuestos", ROLES["c2"], theme, ha="center", fontsize=10)
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "clasica/m2-metodo-cientifico", theme=th, outdir=OUTDIR_MD)
