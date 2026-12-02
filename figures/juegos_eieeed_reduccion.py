"""Reduccion iterativa (E.I.E.E.D.) paso a paso para el Ejemplo 1 (Tablas 1 a 4)."""
import sys
sys.path.insert(0, "figures")
from matplotlib.patches import Rectangle
from style import setup_eco, save, ROLES, THEMES, TINTS, accent, label, flow


def _draw_matrix(ax, ox, oy, rows, cols, cells, elim_rows, elim_cols, title, theme, highlight=None):
    t = THEMES[theme]
    tints = TINTS[theme]
    cw, ch = 1.05, 0.72

    # Titulo del paso
    ax.text(ox + (len(cols) * cw) / 2 + 0.35, oy + len(rows) * ch + 0.52,
            title, ha="center", va="bottom", fontsize=9.8, fontweight="bold", color=t["fg"], zorder=4)

    # Encabezados de columnas
    for j, c in enumerate(cols):
        cx = ox + 0.55 + j * cw + cw / 2
        cy = oy + len(rows) * ch + 0.12
        col_color = ROLES["c2"] if j not in elim_cols else t["muted"]
        ax.text(cx, cy, c, ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=col_color, zorder=4)

    # Encabezados de filas y celdas
    for i, r in enumerate(rows):
        ry = oy + (len(rows) - 1 - i) * ch
        row_color = ROLES["c1"] if i not in elim_rows else t["muted"]
        ax.text(ox + 0.38, ry + ch / 2, r, ha="right", va="center", fontsize=9.5, fontweight="bold", color=row_color, zorder=4)
        for j, val in enumerate(cells[i]):
            rx = ox + 0.55 + j * cw
            is_elim = (i in elim_rows) or (j in elim_cols)
            is_hi = highlight == (i, j)
            if is_hi:
                fc = tints["save"]
                ec = accent(theme)
                lw = 2.0
                tc = accent(theme)
            elif is_elim:
                fc = tints["loss"]
                ec = t["muted"]
                lw = 1.0
                tc = t["muted"]
            else:
                fc = "none"
                ec = t["muted"]
                lw = 1.2
                tc = t["fg"]
            rect = Rectangle((rx, ry), cw, ch, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2)
            ax.add_patch(rect)
            ax.text(rx + cw / 2, ry + ch / 2, val, ha="center", va="center",
                    fontsize=9.2, fontweight="bold" if is_hi else "normal", color=tc, zorder=4)


def draw(theme):
    fig, ax = setup_eco(theme, figsize=(9.2, 4.8))
    t = THEMES[theme]

    # Paso 1: Tabla 1 (3x3), X dominada por Y
    _draw_matrix(
        ax, 0.2, 3.8,
        ["X", "Y", "Z"], ["A", "B", "C"],
        [["2,2", "1,0", "0,3"], ["4,4", "7,2", "6,1"], ["3,5", "2,6", "8,3"]],
        elim_rows={0}, elim_cols=set(),
        title="1. Y domina a X", theme=theme
    )

    # Paso 2: Tabla 2 (2x3), C dominada por A y B
    _draw_matrix(
        ax, 5.1, 4.15,
        ["Y", "Z"], ["A", "B", "C"],
        [["4,4", "7,2", "6,1"], ["3,5", "2,6", "8,3"]],
        elim_rows=set(), elim_cols={2},
        title="2. A, B dominan a C", theme=theme
    )

    # Paso 3: Tabla 3 (2x2), Z dominada por Y
    _draw_matrix(
        ax, 0.6, 0.7,
        ["Y", "Z"], ["A", "B"],
        [["4,4", "7,2"], ["3,5", "2,6"]],
        elim_rows={1}, elim_cols=set(),
        title="3. Y domina a Z", theme=theme
    )

    # Paso 4: Tabla 4 (1x2), A domina a B -> (Y, A)
    _draw_matrix(
        ax, 5.5, 1.05,
        ["Y"], ["A", "B"],
        [["4,4", "7,2"]],
        elim_rows=set(), elim_cols={1},
        title="4. A domina a B -> (Y, A)", theme=theme,
        highlight=(0, 0)
    )

    # Flechas de flujo entre matrices
    flow(ax, (4.95, 5.1), (4.05, 5.1), accent(theme), lw=2.0)
    flow(ax, (3.2, 2.3), (5.5, 3.6), accent(theme), lw=1.8, dashed=True)
    flow(ax, (5.35, 1.4), (3.55, 1.4), accent(theme), lw=2.0)

    ax.set_xlim(0.0, 9.4)
    ax.set_ylim(0.2, 7.0)
    ax.axis("off")
    return fig


if __name__ == "__main__":
    which = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "both"
    for th in (["light", "dark"] if which == "both" else [which]):
        save(draw(th), "teoria-de-juegos/eieeed-ejemplo1-reduccion", theme=th, outdir="public/assets/figures")
