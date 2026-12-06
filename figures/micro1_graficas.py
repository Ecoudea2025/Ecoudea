#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generador de 28 gráficas SVG duales (light/dark) en estilo Ecoudea para Principios de Microeconomía."""
import os
import sys
sys.path.insert(0, "figures")
import numpy as np
import matplotlib
matplotlib.use("SVG")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.patches import Polygon
from style import THEMES, TINTS, BG, ROLES, save, OUTDIR_MD
from overlap import check_figure

CURRENT_THEME = "light"
BG_CUR = BG["light"]
C_BLUE = "#0284c7"
C_RED = "#dc2626"
C_GREEN = "#059669"
C_AMBER = "#d97706"
C_PURPLE = "#7c3aed"
C_GRAY = "#4b5548"
C_DARK = "#1d241a"
TINT_BLUE = TINTS["light"]["debt"]
TINT_GREEN = TINTS["light"]["save"]
TINT_RED = TINTS["light"]["loss"]
TINT_AMBER = TINTS["light"]["excl"]
TINT_PURPLE = "#EDE9FE"
HALO = [pe.withStroke(linewidth=3.2, foreground=BG["light"])]


def apply_theme(theme):
    global CURRENT_THEME, BG_CUR, C_BLUE, C_RED, C_GREEN, C_AMBER, C_PURPLE, C_GRAY, C_DARK
    global TINT_BLUE, TINT_GREEN, TINT_RED, TINT_AMBER, TINT_PURPLE, HALO
    CURRENT_THEME = theme
    t = THEMES[theme]
    tints = TINTS[theme]
    BG_CUR = BG[theme]
    C_DARK = t["fg"]
    C_GRAY = t["muted"]
    if theme == "light":
        C_BLUE = "#0284c7"
        C_RED = "#dc2626"
        C_GREEN = "#059669"
        C_AMBER = "#d97706"
        C_PURPLE = "#7c3aed"
        TINT_PURPLE = "#EDE9FE"
    else:
        C_BLUE = "#38bdf8"
        C_RED = "#f87171"
        C_GREEN = ROLES["optimum"]
        C_AMBER = "#fbbf24"
        C_PURPLE = "#a78bfa"
        TINT_PURPLE = "#251c3d"
    TINT_BLUE = tints["debt"]
    TINT_GREEN = tints["save"]
    TINT_RED = tints["loss"]
    TINT_AMBER = tints["excl"]
    HALO = [pe.withStroke(linewidth=3.2, foreground=BG_CUR)]
    plt.rcParams.update({
        "svg.hashsalt": "ecoudea",
        "figure.facecolor": "none",
        "axes.facecolor": "none",
        "axes.edgecolor": t["edge"],
        "axes.linewidth": 1.2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "grid.color": t["grid"],
        "grid.linestyle": "--",
        "grid.linewidth": 0.7,
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "DejaVu Sans"],
        "font.size": 10.5,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "axes.labelcolor": t["fg"],
        "text.color": t["fg"],
        "xtick.color": t["fg"],
        "ytick.color": t["fg"],
        "legend.frameon": True,
        "legend.facecolor": BG_CUR,
        "legend.edgecolor": t["grid"],
        "legend.labelcolor": t["fg"],
        "legend.fontsize": 9.2,
        "mathtext.fontset": "stix",
    })


def setup_ax(ax, title="", xlabel="", ylabel="", xlim=None, ylim=None):
    ax.set_facecolor("none")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, alpha=0.65)
    if title:
        ax.set_title(title, pad=10, color=C_DARK)
    if xlabel:
        ax.set_xlabel(xlabel, labelpad=6, color=C_DARK)
    if ylabel:
        ax.set_ylabel(ylabel, labelpad=6, color=C_DARK)
    if xlim:
        ax.set_xlim(xlim)
    if ylim:
        ax.set_ylim(ylim)


CHECK_RESULTS = []


def save_fig(fig, slug):
    fig.patch.set_alpha(0.0)
    for ax in fig.axes:
        ax.set_facecolor("none")
    errs, warns = check_figure(fig)
    CHECK_RESULTS.append((slug, CURRENT_THEME, len(errs), len(warns), errs))
    save(fig, f"microeconomia-i/{slug}", theme=CURRENT_THEME, outdir=OUTDIR_MD)


# 1. Apartamentos (Clase 01)
def fig_01():
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    q = np.linspace(0, 100, 300)
    p_d = 1000 - 8 * q
    ax.plot(q, p_d, color=C_BLUE, lw=2.5, label="Demanda $D(p)$ (disposición a pagar)")
    ax.axvline(50, color=C_RED, lw=2.5, label="Oferta fija $S = 50$ aptos.")
    ax.plot([0, 50], [600, 600], ls=":", color=C_GRAY, lw=1.3)
    ax.scatter([50], [600], color=C_GREEN, s=75, zorder=5)
    ax.annotate("Equilibrio competitivo\n$(Q^* = 50,\\; p^* = 600)$", xy=(50, 600), xytext=(56, 670),
                fontsize=9.5, color=C_DARK, fontweight="bold", path_effects=HALO,
                arrowprops=dict(arrowstyle="->", color=C_DARK, lw=1.2))
    # Control de alquileres p_max = 400
    ax.axhline(400, color=C_AMBER, lw=1.8, ls="--", label="Control de alquileres $p_{\\max} = 400$")
    ax.scatter([75], [400], color=C_AMBER, s=60, zorder=5)
    ax.annotate("", xy=(75, 360), xytext=(50, 360),
                arrowprops=dict(arrowstyle="<->", color=C_AMBER, lw=1.8))
    ax.text(62.5, 315, "Escasez = 25", ha="center", color=C_AMBER, fontweight="bold", fontsize=9.5, path_effects=HALO)
    setup_ax(ax, "Modelo del Mercado de Apartamentos (Círculo Interior)", "Cantidad de apartamentos ($Q$)", "Alquiler mensual ($p$)", (0, 105), (0, 1100))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-01-apartamentos-equilibrio")


# 2. Optimización y Teorema de la Envolvente (Clase 02)
def fig_02():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    x = np.linspace(0, 6, 300)
    for a, col, lbl in [(2, C_BLUE, "$a=2$ ($x^*=2$)"), (3, C_PURPLE, "$a=3$ ($x^*=3$)"), (4, C_GREEN, "$a=4$ ($x^*=4$)")]:
        f = -(x - a)**2 + 2 * a + 1
        ax1.plot(x, f, color=col, lw=2.2, label=lbl)
        ax1.scatter([a], [2 * a + 1], color=col, s=60, zorder=5)
    setup_ax(ax1, "Familia de funciones objetivo $f(x,a)$", "Variable de elección ($x$)", "$f(x,a)$", (0, 6), (-2, 11))
    ax1.legend(loc="lower right")

    a_vals = np.linspace(1, 5, 200)
    V = 2 * a_vals + 1
    ax2.plot(a_vals, V, color=C_RED, lw=2.6, label="Función valor $V(a) = \\max_x f(x,a)$")
    for a0 in [2, 3, 4]:
        ax2.scatter([a0], [2 * a0 + 1], color=C_DARK, s=55, zorder=5)
    ax2.annotate("Pendiente: $\\frac{dV}{da} = \\left.\\frac{\\partial f}{\\partial a}\\right|_{x=x^*(a)} = 2$",
                 xy=(3, 7), xytext=(1.4, 8.8), fontsize=9.5, color=C_DARK, path_effects=HALO,
                 arrowprops=dict(arrowstyle="->", color=C_DARK, lw=1.2))
    setup_ax(ax2, "Teorema de la Envolvente", "Parámetro ($a$)", "Valor óptimo $V(a)$", (1, 5), (2, 11.5))
    ax2.legend(loc="lower right")
    save_fig(fig, "fig-02-optimizacion-envolvente")


# 3. Restricción presupuestaria (Clase 03)
def fig_03():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    x1 = np.linspace(0, 14, 200)
    # W=120, p1=12, p2=10 => x2 = 12 - 1.2 x1
    x2_base = np.maximum(0, 12 - 1.2 * x1)
    poly = Polygon([[0, 0], [10, 0], [0, 12]], closed=True, facecolor=TINT_BLUE, edgecolor="none")
    ax1.add_patch(poly)
    ax1.plot([0, 10], [12, 0], color=C_BLUE, lw=2.5, label="Recta: $12x_1 + 10x_2 = 120$")
    ax1.text(3.2, 4.0, "Conjunto\npresupuestario\n$p_1 x_1 + p_2 x_2 \\leq W$", color=C_BLUE, fontweight="bold", ha="center", path_effects=HALO)
    ax1.annotate("Pendiente $= -\\frac{p_1}{p_2} = -1.2$", xy=(5, 6), xytext=(5.8, 8.5),
                 fontsize=9.5, color=C_DARK, path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax1, "Recta y Conjunto Presupuestario", "Bien 1 ($x_1$)", "Bien 2 ($x_2$)", (0, 13), (0, 15))
    ax1.legend(loc="upper right")

    # Estática comparativa
    ax2.plot([0, 10], [12, 0], color=C_BLUE, lw=2.3, label="Inicial ($W=120, p_1=12$)")
    ax2.plot([0, 12.5], [15, 0], color=C_GREEN, lw=2.3, ls="--", label="Aumento de ingreso ($W'=150$)")
    ax2.plot([0, 15], [12, 0], color=C_RED, lw=2.3, ls="-.", label="Caída de $p_1$ ($p_1'=8$)")
    setup_ax(ax2, "Desplazamiento vs. Rotación", "Bien 1 ($x_1$)", "Bien 2 ($x_2$)", (0, 16.5), (0, 16.5))
    ax2.legend(loc="upper right")
    save_fig(fig, "fig-03-restriccion-presupuestaria")


# 4. Restricciones no lineales (Clase 04)
def fig_04():
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2))
    # (a) Racionamiento x1 <= 6
    ax = axes[0]
    poly = Polygon([[0, 0], [6, 0], [6, 4.8], [0, 12]], closed=True, facecolor=TINT_BLUE, edgecolor="none")
    ax.add_patch(poly)
    ax.plot([0, 6], [12, 4.8], color=C_BLUE, lw=2.4)
    ax.plot([6, 6], [0, 4.8], color=C_RED, lw=2.4, label="Cuota $x_1 \\leq 6$")
    ax.plot([6, 10], [4.8, 0], color=C_GRAY, lw=1.6, ls=":")
    setup_ax(ax, "(a) Racionamiento", "$x_1$", "$x_2$", (0, 11), (0, 13.5))
    ax.legend(loc="upper right")

    # (b) Subsidio en especie (cupones de 4 unidades de x1)
    ax = axes[1]
    poly = Polygon([[0, 0], [14, 0], [4, 12], [0, 12]], closed=True, facecolor=TINT_GREEN, edgecolor="none")
    ax.add_patch(poly)
    ax.plot([0, 4], [12, 12], color=C_GREEN, lw=2.5, label="Con cupón ($\\bar{x}_1=4$)")
    ax.plot([4, 14], [12, 0], color=C_GREEN, lw=2.5)
    ax.plot([0, 10], [12, 0], color=C_BLUE, lw=1.8, ls="--", label="Sin cupón")
    ax.scatter([4], [12], color=C_DARK, s=45, zorder=5)
    setup_ax(ax, "(b) Subsidio en especie", "$x_1$", "$x_2$", (0, 15.5), (0, 14.5))
    ax.legend(loc="upper right")

    # (c) Tarifa por tramos (descuento por volumen si x1 > 5)
    ax = axes[2]
    ax.plot([0, 5], [12, 6], color=C_BLUE, lw=2.4, label="Tramo 1 ($p_1=1.2$)")
    ax.plot([5, 15], [6, 0], color=C_RED, lw=2.4, label="Tramo 2 ($p_1'=0.6$)")
    ax.scatter([5], [6], color=C_DARK, s=50, zorder=5)
    ax.annotate("Quiebre ($x_1=5$)", xy=(5, 6), xytext=(6.2, 8.2), fontsize=9, path_effects=HALO,
                arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax, "(c) Descuento por bloques", "$x_1$", "$x_2$", (0, 16), (0, 13.5))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-04-restricciones-no-lineales")


# 5. Curvas de indiferencia y TMS (Clase 05)
def fig_05():
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    x1 = np.linspace(0.6, 10, 300)
    for u, col, lbl in [(4, C_GRAY, "$U_0$"), (6, C_PURPLE, "$U_1$"), (8, C_BLUE, "$U_2$")]:
        x2 = (u**2) / x1
        ax.plot(x1, x2, color=col, lw=2.2, label=lbl)
    # Conjunto contorno superior de U_1
    x1_fill = np.linspace(2.5, 10, 200)
    ax.fill_between(x1_fill, (6**2)/x1_fill, 15, color=TINT_PURPLE)
    ax.text(7.0, 11.5, "Conjunto contorno\nsuperior ($y \\succsim x$)", color=C_PURPLE, fontweight="bold", ha="center", path_effects=HALO)
    # Tangente en x1 = 4 sobre U_1 (x2 = 9, pendiente = -9/4 = -2.25)
    ax.scatter([4], [9], color=C_RED, s=70, zorder=5)
    xt = np.linspace(2.0, 6.2, 50)
    ax.plot(xt, 9 - 2.25 * (xt - 4), color=C_RED, lw=1.8, ls="--")
    ax.annotate("Pendiente $= -TMS = -2.25$", xy=(4, 9), xytext=(4.8, 10.8), fontsize=9.5,
                color=C_RED, fontweight="bold", path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_RED))
    setup_ax(ax, "Curvas de Indiferencia Convexas y TMS Decreciente", "Bien 1 ($x_1$)", "Bien 2 ($x_2$)", (0, 10.5), (0, 15))
    ax.legend(loc="lower left")
    save_fig(fig, "fig-05-curvas-indiferencia-tms")


# 6. Familias de utilidad (Clase 06)
def fig_06():
    fig, axes = plt.subplots(2, 2, figsize=(10.5, 8.2))
    x = np.linspace(0.4, 10, 250)
    # Cobb-Douglas
    for c in [3, 5, 7]:
        axes[0, 0].plot(x, (c**2) / x, color=C_BLUE, lw=2.0)
    setup_ax(axes[0, 0], "Cobb-Douglas: $U = x_1^{0.5} x_2^{0.5}$", "$x_1$", "$x_2$", (0, 10), (0, 12))

    # Sustitutos perfectos
    for c in [4, 7, 10]:
        axes[0, 1].plot([0, c], [c, 0], color=C_GREEN, lw=2.0)
    setup_ax(axes[0, 1], "Sustitutos Perfectos: $U = x_1 + x_2$", "$x_1$", "$x_2$", (0, 11), (0, 11))

    # Complementos perfectos
    for k in [2, 4, 6]:
        axes[1, 0].plot([k, k, 10], [10, k, k], color=C_PURPLE, lw=2.2)
    axes[1, 0].plot([0, 9], [0, 9], color=C_GRAY, ls=":", lw=1.5, label="Rayo de vértices $x_1=x_2$")
    setup_ax(axes[1, 0], "Leontief: $U = \\min\\{x_1, x_2\\}$", "$x_1$", "$x_2$", (0, 10), (0, 10))
    axes[1, 0].legend(loc="upper right")

    # Cuasilineal
    x_q = np.linspace(0.3, 9, 250)
    for c in [4, 6, 8]:
        axes[1, 1].plot(x_q, c - 2.0 * np.sqrt(x_q), color=C_RED, lw=2.0)
    axes[1, 1].axvline(2.5, color=C_GRAY, ls=":", lw=1.2)
    setup_ax(axes[1, 1], "Cuasilineal: $U = 2\\sqrt{x_1} + x_2$", "$x_1$", "$x_2$", (0, 9.5), (0, 9.5))
    save_fig(fig, "fig-06-familias-utilidad")


# 7. Elección óptima (Clase 07)
def fig_07():
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2))
    # (a) Interior: U = x1*x2, W=12, p1=1, p2=1 => (6,6)
    ax = axes[0]
    ax.plot([0, 12], [12, 0], color=C_BLUE, lw=2.2, label="RP")
    x = np.linspace(2.5, 11, 200)
    ax.plot(x, 36 / x, color=C_PURPLE, lw=2.2, label="$U^*=36$")
    ax.scatter([6], [6], color=C_GREEN, s=70, zorder=5)
    ax.annotate("Tangencia\n$TMS = p_1/p_2$", xy=(6, 6), xytext=(6.8, 8.2), fontsize=9, path_effects=HALO,
                arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax, "(a) Solución Interior", "$x_1$", "$x_2$", (0, 13), (0, 13))
    ax.legend(loc="upper right")

    # (b) Esquina: sustitutos perfectos U = 2x1 + x2, p1=1, p2=1 => (12, 0)
    ax = axes[1]
    ax.plot([0, 10], [10, 0], color=C_BLUE, lw=2.2, label="RP ($p_1/p_2=1$)")
    for u in [10, 16, 20]:
        ax.plot([0, u/2], [u, 0], color=C_PURPLE, lw=1.8, ls="--")
    ax.scatter([10], [0], color=C_GREEN, s=75, zorder=5)
    ax.annotate("Esquina $(10, 0)$\n$TMS=2 > p_1/p_2$", xy=(10, 0), xytext=(4.5, 2.5), fontsize=9, path_effects=HALO,
                arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax, "(b) Solución de Esquina", "$x_1$", "$x_2$", (0, 12), (0, 13))
    ax.legend(loc="upper right")

    # (c) Leontief: U = min{x1, x2}, p1=1, p2=1, W=12 => (6,6)
    ax = axes[2]
    ax.plot([0, 12], [12, 0], color=C_BLUE, lw=2.2, label="RP")
    ax.plot([6, 6, 12], [12, 6, 6], color=C_PURPLE, lw=2.2, label="$U^*=6$")
    ax.plot([0, 10], [0, 10], color=C_GRAY, ls=":", lw=1.4)
    ax.scatter([6], [6], color=C_GREEN, s=70, zorder=5)
    setup_ax(ax, "(c) Vértice Leontief", "$x_1$", "$x_2$", (0, 13), (0, 13))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-07-eleccion-optima-casos")


# 8. Dualidad PMU vs PMG (Clase 08)
def fig_08():
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    x = np.linspace(2.2, 11, 250)
    ax.plot(x, 36 / x, color=C_PURPLE, lw=2.6, label="Curva objetivo $\\bar{U} = 36$")
    ax.plot([0, 12], [12, 0], color=C_BLUE, lw=2.4, label="Recta isogasto mínima ($E^* = W = 12$)")
    ax.plot([0, 15], [15, 0], color=C_GRAY, lw=1.5, ls="--", label="Isogasto mayor ($E > E^*$)")
    ax.plot([0, 9], [9, 0], color=C_RED, lw=1.5, ls=":", label="Isogasto insuficiente ($E < E^*$)")
    ax.scatter([6], [6], color=C_GREEN, s=80, zorder=5)
    ax.annotate("$x^*(p,W) = x^h(p,\\bar{U}) = (6,6)$", xy=(6, 6), xytext=(6.6, 8.8),
                fontsize=9.5, fontweight="bold", color=C_DARK, path_effects=HALO,
                arrowprops=dict(arrowstyle="->", color=C_DARK, lw=1.2))
    setup_ax(ax, "Dualidad del Consumidor: PMU y PMG en el Óptimo", "$x_1$", "$x_2$", (0, 15.5), (0, 15.5))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-08-dualidad-pmu-pmg")


# 9. Oferta-renta y Curva de Engel (Clase 09)
def fig_09():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    for W, col in [(4, C_GRAY), (8, C_BLUE), (12, C_PURPLE)]:
        ax1.plot([0, W], [W, 0], color=col, lw=1.8)
        x = np.linspace(max(0.5, W/2 - 2.5), min(13, W/2 + 4), 150)
        ax1.plot(x, (W/2)**2 / x, color=col, lw=1.6, ls="--")
        ax1.scatter([W/2], [W/2], color=C_GREEN, s=55, zorder=5)
    ax1.plot([0, 7], [0, 7], color=C_RED, lw=2.3, label="Senda de expansión del ingreso")
    setup_ax(ax1, "Curva Oferta-Renta (Cobb-Douglas)", "$x_1$", "$x_2$", (0, 13), (0, 13))
    ax1.legend(loc="upper left")

    W_vals = np.linspace(0, 14, 200)
    ax2.plot(W_vals, 0.5 * W_vals, color=C_BLUE, lw=2.4, label="Homotético / Normal ($\\epsilon_W = 1$)")
    ax2.plot(W_vals, 0.04 * W_vals**2, color=C_GREEN, lw=2.2, ls="--", label="Bien de lujo ($\\epsilon_W > 1$)")
    ax2.plot(W_vals, np.maximum(0, 4.5 * np.sin(W_vals / 4.2)), color=C_RED, lw=2.2, ls="-.", label="Normal $\\to$ Inferior")
    setup_ax(ax2, "Curvas de Engel", "Ingreso ($W$)", "Cantidad demandada ($x_1^*$)", (0, 14), (0, 8.5))
    ax2.legend(loc="upper left")
    save_fig(fig, "fig-09-engel-y-oferta-renta")


# 10. Agregación de demanda y Elasticidad / Ingreso Total (Clase 09)
def fig_10():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    # Agregación: D1: P = 10 - Q1 (Q1 = 10-P para P<=10), D2: P = 6 - Q2 (Q2 = 6-P para P<=6)
    p1 = np.linspace(0, 10, 100)
    ax1.plot(10 - p1, p1, color=C_BLUE, lw=2.0, ls="--", label="$D_1(p) = 10 - p$")
    p2 = np.linspace(0, 6, 100)
    ax1.plot(6 - p2, p2, color=C_GREEN, lw=2.0, ls=":", label="$D_2(p) = 6 - p$")
    # Agregada
    ax1.plot([0, 4, 16], [10, 6, 0], color=C_RED, lw=2.6, label="$D_M(p)$ (Suma horizontal)")
    ax1.scatter([4], [6], color=C_DARK, s=55, zorder=5)
    ax1.annotate("Vértice en $p=6$", xy=(4, 6), xytext=(6.2, 7.2), fontsize=9, path_effects=HALO,
                 arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax1, "Agregación Horizontal con Vértice", "Cantidad ($Q$)", "Precio ($p$)", (0, 17), (0, 11.5))
    ax1.legend(loc="upper right")

    # Elasticidad e Ingreso total: P = 10 - Q => IT = 10Q - Q^2
    q = np.linspace(0, 10, 200)
    it = (10 - q) * q
    ax2.plot(q, it, color=C_PURPLE, lw=2.6, label="$IT(Q) = p(Q)\\cdot Q$")
    ax2.axvline(5, color=C_GRAY, ls="--", lw=1.4)
    ax2.scatter([5], [25], color=C_GREEN, s=65, zorder=5)
    ax2.text(2.5, 22, "Tramo elástico\n$|\\epsilon| > 1$", ha="center", color=C_BLUE, fontweight="bold", path_effects=HALO)
    ax2.text(7.5, 22, "Tramo inelástico\n$|\\epsilon| < 1$", ha="center", color=C_RED, fontweight="bold", path_effects=HALO)
    ax2.annotate("Máximo $IT$ ($|\\epsilon|=1$)", xy=(5, 25), xytext=(5.4, 27.5), fontsize=9, path_effects=HALO,
                 arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax2, "Elasticidad Precio e Ingreso Total", "Cantidad ($Q$)", "Ingreso Total ($IT$)", (0, 10.5), (0, 31))
    ax2.legend(loc="lower center")
    save_fig(fig, "fig-10-agregacion-demanda-y-elasticidad")


# 11. Slutsky: Bien normal vs Giffen (Clase 10)
def fig_11():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
    # (a) Normal: cae p1 => A(4,6) -> B_S(6,4) -> C(7.5, 6.5)
    ax = axes = ax1
    ax.plot([0, 10], [10, 0], color=C_BLUE, lw=2.0, label="$RP_0$")
    ax.plot([0, 16], [10, 0], color=C_RED, lw=2.2, label="$RP_1$ ($p_1' < p_1$)")
    ax.plot([0, 12], [7.5, 0], color=C_AMBER, lw=1.9, ls="--", label="$RP_S$ (compensada)")
    ax.scatter([4, 6, 7.5], [6, 4.5, 5.3], color=[C_DARK, C_AMBER, C_GREEN], s=60, zorder=6)
    ax.text(4, 6.6, "$A$", fontweight="bold", path_effects=HALO)
    ax.text(5.8, 3.6, "$B_S$", fontweight="bold", color=C_AMBER, path_effects=HALO)
    ax.text(7.7, 5.8, "$C$", fontweight="bold", color=C_GREEN, path_effects=HALO)
    ax.annotate("", xy=(6, 0.8), xytext=(4, 0.8), arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=1.8))
    ax.text(5, 1.2, "$ES$", ha="center", color=C_AMBER, fontweight="bold", fontsize=9)
    ax.annotate("", xy=(7.5, 0.8), xytext=(6, 0.8), arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.8))
    ax.text(6.75, 1.2, "$EI$", ha="center", color=C_GREEN, fontweight="bold", fontsize=9)
    setup_ax(ax, "(a) Bien Normal ($ES > 0, EI > 0$)", "$x_1$", "$x_2$", (0, 16.5), (0, 11))
    ax.legend(loc="upper right")

    # (b) Giffen: cae p1 => A(5,5) -> B_S(7,3.5) -> C(3.2, 8.0)
    ax = ax2
    ax.plot([0, 10], [10, 0], color=C_BLUE, lw=2.0, label="$RP_0$")
    ax.plot([0, 16], [10, 0], color=C_RED, lw=2.2, label="$RP_1$ ($p_1' < p_1$)")
    ax.plot([0, 12.8], [8, 0], color=C_AMBER, lw=1.9, ls="--", label="$RP_S$")
    ax.scatter([5, 7, 3.2], [5, 3.6, 8.0], color=[C_DARK, C_AMBER, C_RED], s=60, zorder=6)
    ax.text(5.1, 5.5, "$A$", fontweight="bold", path_effects=HALO)
    ax.text(7.2, 3.9, "$B_S$", fontweight="bold", color=C_AMBER, path_effects=HALO)
    ax.text(3.3, 8.4, "$C$", fontweight="bold", color=C_RED, path_effects=HALO)
    ax.annotate("", xy=(7, 0.8), xytext=(5, 0.8), arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=1.8))
    ax.text(6, 1.2, "$ES>0$", ha="center", color=C_AMBER, fontweight="bold", fontsize=8.5)
    ax.annotate("", xy=(3.2, 2.0), xytext=(7, 2.0), arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.8))
    ax.text(5.1, 2.35, "$EI < 0$ (domina)", ha="center", color=C_RED, fontweight="bold", fontsize=8.5)
    setup_ax(ax, "(b) Bien Giffen ($|EI| > |ES|$)", "$x_1$", "$x_2$", (0, 16.5), (0, 11))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-11-slutsky-normal-y-giffen")


# 12. Slutsky vs Hicks (Clase 10)
def fig_12():
    fig, ax = plt.subplots(figsize=(7.6, 5.0))
    # U = x1 * x2. Inicial: W=12, p1=2, p2=1 => A=(3, 6), U0 = 18.
    # Cae p1 a p1'=1: Final C=(6, 6), U1 = 36.
    # Slutsky: m' = 1*3 + 1*6 = 9 => RP_S: x1+x2=9 => B_S=(4.5, 4.5), U_S = 20.25.
    # Hicks: min x1+x2 s.a. x1*x2=18 => B_H=(sqrt(18), sqrt(18)) = (4.243, 4.243).
    x = np.linspace(1.7, 11, 250)
    ax.plot(x, 18 / x, color=C_PURPLE, lw=2.3, label="$U_0 = 18$")
    ax.plot(x, 36 / x, color=C_GREEN, lw=2.0, ls=":", label="$U_1 = 36$")
    ax.plot([0, 6], [12, 0], color=C_BLUE, lw=2.2, label="$RP_0$ ($p_1=2$)")
    ax.plot([0, 12], [12, 0], color=C_RED, lw=2.2, label="$RP_1$ ($p_1'=1$)")
    ax.plot([0, 9], [9, 0], color=C_AMBER, lw=1.9, ls="--", label="$RP_{Slutsky}$ ($m'=9$)")
    bh = np.sqrt(18)
    ax.plot([0, 2 * bh], [2 * bh, 0], color="#0891B2", lw=1.9, ls="-.", label="$RP_{Hicks}$ ($e(p',U_0)=8.49$)")
    ax.scatter([3, 4.5, bh, 6], [6, 4.5, bh, 6], color=[C_DARK, C_AMBER, "#0891B2", C_GREEN], s=65, zorder=6)
    ax.text(2.6, 6.4, "$A(3,6)$", fontweight="bold", path_effects=HALO)
    ax.text(4.7, 4.7, "$B_S$", fontweight="bold", color=C_AMBER, path_effects=HALO)
    ax.text(3.7, 3.6, "$B_H$", fontweight="bold", color="#0891B2", path_effects=HALO)
    ax.text(6.2, 6.2, "$C(6,6)$", fontweight="bold", color=C_GREEN, path_effects=HALO)
    setup_ax(ax, "Descomposición Comparada: Slutsky vs. Hicks", "$x_1$", "$x_2$", (0, 12.5), (0, 12.5))
    ax.legend(loc="upper right", fontsize=8.8)
    save_fig(fig, "fig-12-slutsky-vs-hicks")


# 13. WARP (Clase 11)
def fig_13():
    fig, ax = plt.subplots(figsize=(7.0, 4.6))
    ax.plot([0, 10], [8, 0], color=C_BLUE, lw=2.3, label="Presupuesto $p^A$")
    ax.plot([0, 8], [10, 0], color=C_RED, lw=2.3, label="Presupuesto $p^B$")
    ax.scatter([3.5, 5.5], [5.2, 3.6], color=[C_BLUE, C_RED], s=75, zorder=6)
    ax.text(3.1, 5.6, "$A$ (elegida bajo $p^A$)", color=C_BLUE, fontweight="bold", fontsize=9.5, path_effects=HALO)
    ax.text(5.7, 3.7, "$B$ (elegida bajo $p^B$)", color=C_RED, fontweight="bold", fontsize=9.5, path_effects=HALO)
    ax.text(4.2, 1.5, "Violación de WARP:\n$B$ era asequible en $p^A$ y\n$A$ era asequible en $p^B$",
            ha="center", bbox=dict(boxstyle="round,pad=0.4", facecolor=TINT_RED, edgecolor=C_RED), fontsize=9)
    setup_ax(ax, "Violación del Axioma Débil de Preferencias Reveladas (WARP)", "$x_1$", "$x_2$", (0, 11), (0, 11))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-13-preferencia-revelada-warp")


# 14. Dotaciones iniciales y oferta de trabajo (Clase 11)
def fig_14():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.5))
    # Dotación w=(5, 5)
    ax1.plot([0, 10], [10, 0], color=C_BLUE, lw=2.2, label="RP inicial ($p_1/p_2=1$)")
    ax1.plot([0, 7.5], [15, 0], color=C_RED, lw=2.2, ls="--", label="Sube $p_1$ (pivote en $\\omega$)")
    ax1.scatter([5], [5], color=C_DARK, s=75, zorder=6)
    ax1.text(5.3, 5.2, "$\\omega = (\\omega_1, \\omega_2)$", fontweight="bold", path_effects=HALO)
    ax1.text(2.1, 8.8, "Vendedor neto\nde $x_1$ ($x_1 < \\omega_1$)", color=C_RED, fontsize=8.8, fontweight="bold", path_effects=HALO)
    ax1.text(7.2, 2.2, "Comprador neto\nde $x_1$ ($x_1 > \\omega_1$)", color=C_BLUE, fontsize=8.8, fontweight="bold", path_effects=HALO)
    setup_ax(ax1, "Restricción con Dotación Inicial", "$x_1$", "$x_2$", (0, 11.5), (0, 15.5))
    ax1.legend(loc="upper right")

    # Oferta de trabajo doblada hacia atrás
    w = np.linspace(1, 12, 250)
    L_s = 10 * w * np.exp(-0.14 * w) + 2
    ax2.plot(L_s, w, color=C_PURPLE, lw=2.6, label="Oferta de trabajo $L^s(w)$")
    w_peak = 1 / 0.14
    L_peak = 10 * w_peak * np.exp(-1) + 2
    ax2.axhline(w_peak, color=C_GRAY, ls=":", lw=1.3)
    ax2.scatter([L_peak], [w_peak], color=C_RED, s=60, zorder=5)
    ax2.text(16, 4.0, "$ES > |EI|$ (pendiente +)", color=C_GREEN, fontsize=9, fontweight="bold", path_effects=HALO)
    ax2.text(16, 9.8, "$|EI| > ES$ (doblada hacia atrás)", color=C_RED, fontsize=9, fontweight="bold", path_effects=HALO)
    setup_ax(ax2, "Curva de Oferta de Trabajo", "Horas trabajadas ($L = \\bar{R} - R$)", "Salario real ($w$)", (10, 32), (1, 12.5))
    ax2.legend(loc="lower right")
    save_fig(fig, "fig-14-dotaciones-y-oferta-trabajo")


# 15. Elección intertemporal (Clase 12)
def fig_15():
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    # m1=50, m2=55, r=0.1 => VP=100, VF=110
    ax.plot([0, 100], [110, 0], color=C_BLUE, lw=2.4, label="RP intertemporal ($r = 10\\%$)")
    ax.plot([0, 90], [135, 0], color=C_RED, lw=2.0, ls="--", label="Sube tasa a $r' = 50\\%$")
    ax.scatter([50], [55], color=C_DARK, s=75, zorder=6)
    ax.text(52, 57, "Dotación $(m_1, m_2)$", fontweight="bold", path_effects=HALO)
    ax.scatter([35], [71.5], color=C_GREEN, s=65, zorder=6)
    ax.text(14, 74, "Prestamista\n($c_1 < m_1$)", color=C_GREEN, fontweight="bold", fontsize=9, path_effects=HALO)
    ax.scatter([70], [33], color=C_AMBER, s=65, zorder=6)
    ax.text(72, 34, "Prestatario\n($c_1 > m_1$)", color=C_AMBER, fontweight="bold", fontsize=9, path_effects=HALO)
    setup_ax(ax, "Elección Intertemporal: Prestamista vs. Prestatario", "Consumo presente ($c_1$)", "Consumo futuro ($c_2$)", (0, 110), (0, 145))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-15-eleccion-intertemporal")


# 16. Excedente del Consumidor, VC y VE (Clase 12)
def fig_16():
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    p = np.linspace(1.5, 9, 200)
    x_m = 10 - p          # Marshalliana
    x_h0 = 8.5 - 0.7 * p  # Hicksiana en U0 (corta en p0=5 => x=5)
    x_h1 = 11.5 - 0.7 * p # Hicksiana en U1 (corta en p1=2 => x=8? ajuste: en p0=5, x_m=5; en p1=2, x_m=8)
    x_h1 = 9.4 - 0.7 * p  # en p1=2 => 8.0

    ax.plot(x_m, p, color=C_BLUE, lw=2.5, label="Demanda Marshalliana $x_1(p_1, W)$")
    ax.plot(x_h0, p, color=C_PURPLE, lw=2.1, ls="--", label="Hicksiana $x_1^h(p_1, U_0)$")
    ax.plot(x_h1, p, color=C_GREEN, lw=2.1, ls="-.", label="Hicksiana $x_1^h(p_1, U_1)$")
    ax.axhline(5, color=C_GRAY, ls=":", lw=1.2)
    ax.axhline(2, color=C_GRAY, ls=":", lw=1.2)
    p_band = np.linspace(2, 5, 100)
    ax.fill_betweenx(p_band, 0, 10 - p_band, color=TINT_BLUE, label="Área $\\Delta EC$ (entre $p_0=5$ y $p_1=2$)")
    ax.text(0.6, 5.2, "$p_0=5$", fontweight="bold", path_effects=HALO)
    ax.text(0.6, 2.2, "$p_1=2$", fontweight="bold", path_effects=HALO)
    ax.text(3.2, 3.4, "$|VC| < |\\Delta EC| < |VE|$\n(si cae $p_1$, bien normal)", ha="center", fontsize=9.2,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=BG_CUR, edgecolor=C_BLUE))
    setup_ax(ax, "Medidas de Bienestar ante Caída de Precio: $VC$, $\\Delta EC$ y $VE$", "Cantidad ($x_1$)", "Precio ($p_1$)", (0, 10), (1, 9.5))
    ax.legend(loc="upper right", fontsize=8.8)
    save_fig(fig, "fig-16-excedente-vc-ve")


# 17. Producción a corto plazo (Clase 13)
def fig_17():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.2, 7.2), sharex=True)
    L = np.linspace(0, 10.5, 300)
    PT = 6 * L**2 - 0.5 * L**3  # PMg = 12L - 1.5L^2 (max en L=4), PMe = 6L - 0.5L^2 (max en L=6), PT max en L=8
    PMg = 12 * L - 1.5 * L**2
    PMe = 6 * L - 0.5 * L**2

    ax1.plot(L, PT, color=C_BLUE, lw=2.6, label="Producto Total $PT(L)$")
    ax1.plot([0, 6], [0, 6 * 6**2 - 0.5 * 6**3], color=C_GRAY, ls="--", lw=1.3)
    ax1.scatter([4, 6, 8], [6*16 - 0.5*64, 6*36 - 0.5*216, 6*64 - 0.5*512], color=[C_AMBER, C_GREEN, C_RED], s=60, zorder=5)
    ax1.axvline(6, color=C_GREEN, ls=":", lw=1.2)
    ax1.axvline(8, color=C_RED, ls=":", lw=1.2)
    ax1.text(2.5, 115, "Etapa I", color=C_AMBER, fontweight="bold")
    ax1.text(7.0, 115, "Etapa II", ha="center", color=C_GREEN, fontweight="bold")
    ax1.text(9.3, 115, "Etapa III", ha="center", color=C_RED, fontweight="bold")
    setup_ax(ax1, "Producción a Corto Plazo: Producto Total, Medio y Marginal", "", "Producto Total ($q$)", (0, 10.5), (0, 145))
    ax1.legend(loc="upper left")

    ax2.plot(L, PMg, color=C_RED, lw=2.4, label="Producto Marginal ($PMg_L$)")
    ax2.plot(L, PMe, color=C_GREEN, lw=2.4, label="Producto Medio ($PMe_L$)")
    ax2.axhline(0, color=C_DARK, lw=1.0)
    ax2.axvline(6, color=C_GREEN, ls=":", lw=1.2)
    ax2.axvline(8, color=C_RED, ls=":", lw=1.2)
    ax2.scatter([4, 6, 8], [24, 18, 0], color=[C_AMBER, C_GREEN, C_RED], s=60, zorder=5)
    ax2.annotate("Máximo $PMe_L = PMg_L$", xy=(6, 18), xytext=(6.6, 21.5), fontsize=9, path_effects=HALO,
                 arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax2, "", "Trabajo ($L$)", "Producto Medio / Marginal", (0, 10.5), (-8, 28))
    ax2.legend(loc="upper right")
    save_fig(fig, "fig-17-produccion-corto-plazo")


# 18. Isocuantas y elasticidad de sustitución (Clase 14)
def fig_18():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.5))
    L = np.linspace(0.6, 10, 250)
    for q, col in [(3, C_GRAY), (5, C_PURPLE), (7, C_BLUE)]:
        ax1.plot(L, (q**2) / L, color=col, lw=2.2, label=f"$q = {q}$")
    ax1.scatter([5], [5], color=C_RED, s=65, zorder=5)
    Lt = np.linspace(2.8, 7.2, 50)
    ax1.plot(Lt, 5 - 1.0 * (Lt - 5), color=C_RED, ls="--", lw=1.8)
    ax1.annotate("$TMST = \\frac{PMg_L}{PMg_K}$", xy=(5, 5), xytext=(5.8, 6.8), fontsize=9.5, color=C_RED,
                 fontweight="bold", path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_RED))
    setup_ax(ax1, "Mapa de Isocuantas y TMST", "Trabajo ($L$)", "Capital ($K$)", (0, 10.5), (0, 11.5))
    ax1.legend(loc="upper right")

    # Comparación de sigma alrededor de (4,4)
    ax2.plot([0, 8], [8, 0], color=C_GREEN, lw=2.2, label="Lineal ($\\sigma = \\infty$)")
    L2 = np.linspace(1.3, 9, 200)
    ax2.plot(L2, 16 / L2, color=C_BLUE, lw=2.4, label="Cobb-Douglas ($\\sigma = 1$)")
    ax2.plot([4, 4, 9.5], [9.5, 4, 4], color=C_PURPLE, lw=2.2, label="Leontief ($\\sigma = 0$)")
    ax2.scatter([4], [4], color=C_DARK, s=65, zorder=6)
    setup_ax(ax2, "Curvatura según Elasticidad de Sustitución ($\\sigma$)", "Trabajo ($L$)", "Capital ($K$)", (0, 10), (0, 10))
    ax2.legend(loc="upper right")
    save_fig(fig, "fig-18-isocuantas-y-elasticidad-sustitucion")


# 19. Minimización de costos y senda de expansión (Clase 15)
def fig_19():
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    L = np.linspace(0.8, 12, 250)
    for q, c_opt in [(3, 6), (5, 10), (7, 14)]:
        ax.plot(L, (q**2) / L, color=C_PURPLE, lw=2.1)
        ax.plot([0, c_opt], [c_opt, 0], color=C_BLUE, lw=1.7, ls="--")
        ax.scatter([q], [q], color=C_GREEN, s=65, zorder=5)
    ax.plot([0, 9], [0, 9], color=C_RED, lw=2.4, label="Senda de expansión de largo plazo")
    ax.annotate("Óptimo: $TMST = \\frac{w}{r}$\n(Isocosto tangente)", xy=(5, 5), xytext=(6.2, 3.0),
                fontsize=9.5, fontweight="bold", path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax, "Minimización de Costos y Senda de Expansión", "Trabajo ($L$)", "Capital ($K$)", (0, 12.5), (0, 12.5))
    ax.legend(loc="upper left")
    save_fig(fig, "fig-19-minimizacion-costos-senda")


# 20. Costos CP y Envolvente LP (Clase 16)
def fig_20():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6))
    q = np.linspace(1.2, 12, 300)
    # CT = 20 + 2q + 0.5q^2 => CMe = 20/q + 2 + 0.5q, CVMe = 2 + 0.5q, CMg = 2 + q
    # Corrección cúbica para U-shape en CVMe y CMg: CT = 30 + 12q - 2q^2 + 0.2q^3
    CMe  = 30/q + 12 - 2*q + 0.2*q**2
    CVMe = 12 - 2*q + 0.2*q**2
    CMg  = 12 - 4*q + 0.6*q**2
    ax1.plot(q, CMg, color=C_RED, lw=2.4, label="$CMg_{CP}$")
    ax1.plot(q, CMe, color=C_BLUE, lw=2.4, label="$CMe_{CP}$")
    ax1.plot(q, CVMe, color=C_GREEN, lw=2.2, ls="--", label="$CVMe_{CP}$")
    # Mínimos: CVMe min en q=5 (CVMe=7), CMe min en q≈6.72 (CMe≈11.99)
    ax1.scatter([5, 6.72], [7, 12.02], color=[C_GREEN, C_BLUE], s=55, zorder=5)
    setup_ax(ax1, "Curvas de Costo Medio y Marginal (Corto Plazo)", "Producción ($q$)", "Costo por unidad", (0, 12), (0, 28))
    ax1.legend(loc="upper left")

    # Envolvente LP
    q2 = np.linspace(1, 13, 300)
    CMe_LP = 0.25 * (q2 - 7)**2 + 6
    ax2.plot(q2, CMe_LP, color=C_DARK, lw=2.8, label="$CMe_{LP}$ (Envolvente)")
    for q0, col in [(3.5, C_BLUE), (7.0, C_GREEN), (10.5, C_PURPLE)]:
        ql = np.linspace(max(1, q0 - 2.3), min(13, q0 + 2.3), 120)
        # Tangente cuadrática más cerrada
        slope = 0.5 * (q0 - 7)
        val0 = 0.25 * (q0 - 7)**2 + 6
        CMe_CP = val0 + slope * (ql - q0) + 1.1 * (ql - q0)**2
        ax2.plot(ql, CMe_CP, color=col, lw=1.8, ls="--", label=f"$CMe_{{CP}}$ ($K_{{{int(q0)}}}$)")
        ax2.scatter([q0], [val0], color=col, s=50, zorder=5)
    setup_ax(ax2, "Envolvente de Largo Plazo ($CMe_{LP}$)", "Producción ($q$)", "Costo medio", (0, 14), (4, 18))
    ax2.legend(loc="upper center", ncol=2, fontsize=8.5)
    save_fig(fig, "fig-20-costos-cp-y-envolvente-lp")


# 21. Maximización de beneficio CP (Clase 17)
def fig_21():
    fig, ax = plt.subplots(figsize=(7.2, 4.7))
    L = np.linspace(0, 10, 250)
    q = 4 * np.sqrt(L)  # PMg_L = 2/sqrt(L). Si w/p = 1 => 2/sqrt(L)=1 => L*=4, q*=8
    ax.plot(L, q, color=C_BLUE, lw=2.6, label="Frontera de producción $q = f(L, \\bar{K})$")
    for pi_p, col, lbl in [(4, C_GREEN, "Isobeneficio máxima ($\\Pi^*/p = 4$)"), (6, C_GRAY, "Isobeneficio inalcanzable")]:
        ax.plot(L, pi_p + 1.0 * L, color=col, lw=2.0, ls="--", label=lbl)
    ax.scatter([4], [8], color=C_RED, s=75, zorder=6)
    ax.annotate("Óptimo: $PMg_L = \\frac{w}{p}$\n$(L^*=4,\\; q^*=8)$", xy=(4, 8), xytext=(4.8, 5.2),
                fontsize=9.5, fontweight="bold", path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax, "Maximización del Beneficio a Corto Plazo con Rectas Isobeneficio", "Trabajo ($L$)", "Producción ($q$)", (0, 10.5), (0, 14))
    ax.legend(loc="upper left")
    save_fig(fig, "fig-21-maximizacion-beneficio-cp")


# 22. Descomposición demanda de factor (Clase 17)
def fig_22():
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    L = np.linspace(1.2, 12, 250)
    ax.plot(L, 16 / L, color=C_PURPLE, lw=2.3, label="Isocuanta inicial $q_0$")
    ax.plot(L, 36 / L, color=C_GREEN, lw=2.3, label="Isocuanta expandida $q_1 > q_0$")
    # Inicial w0/r = 1 => (4,4)
    ax.plot([0, 8], [8, 0], color=C_BLUE, lw=2.0, label="Isocosto inicial ($w_0$)")
    # Nuevo w1/r = 0.5 => sobre q0: L/K = 2 => L*K=16 => L=sqrt(32)=5.66, K=2.83
    ax.plot([0, 11.31], [5.66, 0], color=C_AMBER, lw=1.8, ls="--", label="Efecto sustitución ($q_0$ fijo)")
    # Sobre q1: L*K=36, L/K=2 => L=8.49, K=4.24
    ax.plot([0, 16.97], [8.49, 0], color=C_RED, lw=2.0, label="Óptimo final ($w_1 < w_0$)")
    ax.scatter([4, 5.66, 8.49], [4, 2.83, 4.24], color=[C_DARK, C_AMBER, C_RED], s=65, zorder=6)
    ax.text(3.4, 4.4, "$A$", fontweight="bold", path_effects=HALO)
    ax.text(5.7, 2.1, "$B$", fontweight="bold", color=C_AMBER, path_effects=HALO)
    ax.text(8.7, 4.5, "$C$", fontweight="bold", color=C_RED, path_effects=HALO)
    setup_ax(ax, "Descomposición de Demanda de Factores (Caída de $w$)", "Trabajo ($L$)", "Capital ($K$)", (0, 13), (0, 11))
    ax.legend(loc="upper right", fontsize=8.8)
    save_fig(fig, "fig-22-descomposicion-demanda-factor")


# 23. Oferta de la empresa y punto de cierre (Clase 18)
def fig_23():
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    q = np.linspace(1.2, 11.5, 300)
    CMe  = 30/q + 12 - 2*q + 0.2*q**2
    CVMe = 12 - 2*q + 0.2*q**2
    CMg  = 12 - 4*q + 0.6*q**2
    ax.plot(q, CMe, color=C_BLUE, lw=2.1, label="$CMe$")
    ax.plot(q, CVMe, color=C_GREEN, lw=2.1, ls="--", label="$CVMe$")
    ax.plot(q[q < 5], CMg[q < 5], color=C_GRAY, lw=1.8, ls=":")
    ax.plot(q[q >= 5], CMg[q >= 5], color=C_RED, lw=3.0, label="Curva de Oferta $S(p)$ ($CMg \\geq \\min CVMe$)")
    ax.scatter([5, 6.72], [7, 12.02], color=[C_GREEN, C_BLUE], s=70, zorder=6)
    ax.annotate("Punto de cierre\n($P = \\min CVMe = 7$)", xy=(5, 7), xytext=(1.5, 4.0), fontsize=9,
                fontweight="bold", color=C_GREEN, path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_GREEN))
    ax.annotate("Beneficio nulo\n($P = \\min CMe$)", xy=(6.72, 12.02), xytext=(2.2, 15.5), fontsize=9,
                fontweight="bold", color=C_BLUE, path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_BLUE))
    setup_ax(ax, "Curva de Oferta a Corto Plazo de la Empresa Competitiva", "Cantidad ($q$)", "Precio / Costo", (0, 11.5), (0, 28))
    ax.legend(loc="upper left")
    save_fig(fig, "fig-23-oferta-empresa-cierre")


# 24. Oferta de la industria LP (Clase 18)
def fig_24():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.5))
    q = np.linspace(1, 10, 200)
    ax1.plot(q, 10 - 0.8*q, color=C_BLUE, lw=2.2, label="$D_0$")
    ax1.plot(q, 13 - 0.8*q, color=C_PURPLE, lw=2.2, ls="--", label="$D_1$ (expansión)")
    ax1.plot(q, 2 + 0.8*q, color=C_RED, lw=2.0, label="$S_{CP}^0$")
    ax1.plot(q, -0.5 + 0.8*q, color=C_GREEN, lw=2.0, ls=":", label="$S_{CP}^1$ (entrada)")
    ax1.axhline(6, color=C_DARK, lw=2.6, label="$S_{LP}$ (Costos constantes)")
    setup_ax(ax1, "Industria de Costos Constantes", "$Q$", "$P$", (0, 11), (0, 13))
    ax1.legend(loc="upper right", fontsize=8.5)

    ax2.plot(q, 3 + 0.5*q, color=C_RED, lw=2.5, label="$S_{LP}$ Costos crecientes")
    ax2.axhline(6, color=C_DARK, lw=2.2, ls="--", label="$S_{LP}$ Costos constantes")
    ax2.plot(q, 9 - 0.45*q, color=C_GREEN, lw=2.5, label="$S_{LP}$ Costos decrecientes")
    setup_ax(ax2, "Oferta de Largo Plazo según Costos de Factores", "$Q$", "$P$", (0, 11), (0, 11))
    ax2.legend(loc="upper right")
    save_fig(fig, "fig-24-industria-lp-costos")


# 25. Equilibrio parcial y Telaraña (Clase 19)
def fig_25():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6))
    Q = np.linspace(0, 10, 200)
    ax1.fill_between(Q[Q <= 5], 6, 11 - Q[Q <= 5], color=TINT_BLUE, label="$EC$")
    ax1.fill_between(Q[Q <= 5], 1 + Q[Q <= 5], 6, color=TINT_GREEN, label="$EP$")
    ax1.plot(Q, 11 - Q, color=C_BLUE, lw=2.5, label="Demanda $D$")
    ax1.plot(Q, 1 + Q, color=C_RED, lw=2.5, label="Oferta $S$")
    ax1.scatter([5], [6], color=C_DARK, s=70, zorder=5)
    ax1.text(2.0, 7.2, "$EC$", fontweight="bold", color=C_BLUE, fontsize=11, path_effects=HALO)
    ax1.text(2.0, 4.4, "$EP$", fontweight="bold", color=C_GREEN, fontsize=11, path_effects=HALO)
    setup_ax(ax1, "Equilibrio Competitivo y Bienestar ($EC + EP$)", "$Q$", "$P$", (0, 10.5), (0, 12))
    ax1.legend(loc="upper right")

    # Telaraña convergente: D: P = 12 - 1.2 Q, S: P_t-1 = 2 + 0.8 Q_t => Q_t = (P_t-1 - 2)/0.8
    ax2.plot(Q, 12 - 1.2*Q, color=C_BLUE, lw=2.4, label="Demanda ($|D_p|$ menor)")
    ax2.plot(Q, 2 + 1.6*Q, color=C_RED, lw=2.4, label="Oferta ($S_p$ más empinada)")
    # Iteración telaraña desde Q0=1.2
    q_curr = 1.2
    for _ in range(4):
        p_d = 12 - 1.2 * q_curr
        q_next = (p_d - 2) / 1.6
        ax2.plot([q_curr, q_curr], [2 + 1.6*q_curr, p_d], color=C_AMBER, lw=1.5, ls="--")
        ax2.plot([q_curr, q_next], [p_d, p_d], color=C_AMBER, lw=1.5, ls="--")
        q_curr = q_next
    setup_ax(ax2, "Teorema de la Telaraña Convergente", "$Q_t$", "$P_t$", (0, 8), (0, 13))
    ax2.legend(loc="upper right")
    save_fig(fig, "fig-25-equilibrio-parcial-y-telarana")


# 26. Controles de precios (Clase 20)
def fig_26():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6))
    Q = np.linspace(0, 10, 200)
    # Precio máximo P_max = 4 (P*=6, Q*=5). En P=4: Q_s=3, Q_d=7. P_d(3)=8.
    ax1.add_patch(Polygon([[3, 4], [3, 8], [5, 6]], closed=True, facecolor=TINT_RED, label="$PIE$"))
    ax1.plot(Q, 11 - Q, color=C_BLUE, lw=2.4, label="$D$")
    ax1.plot(Q, 1 + Q, color=C_RED, lw=2.4, label="$S$")
    ax1.axhline(4, color=C_AMBER, lw=2.2, ls="--", label="$P_{\\max} = 4$")
    ax1.annotate("", xy=(7, 3.2), xytext=(3, 3.2), arrowprops=dict(arrowstyle="<->", color=C_AMBER, lw=1.8))
    ax1.text(5, 2.4, "Escasez", ha="center", color=C_AMBER, fontweight="bold")
    setup_ax(ax1, "Precio Máximo ($P_{\\max} < P^*$)", "$Q$", "$P$", (0, 10), (0, 12))
    ax1.legend(loc="upper right")

    # Precio mínimo / Salario mínimo P_min = 8 => Q_d=3, Q_s=7
    ax2.add_patch(Polygon([[3, 4], [3, 8], [5, 6]], closed=True, facecolor=TINT_RED, label="$PIE$"))
    ax2.plot(Q, 11 - Q, color=C_BLUE, lw=2.4, label="$D$")
    ax2.plot(Q, 1 + Q, color=C_RED, lw=2.4, label="$S$")
    ax2.axhline(8, color=C_PURPLE, lw=2.2, ls="--", label="$P_{\\min} = 8$")
    ax2.annotate("", xy=(7, 8.7), xytext=(3, 8.7), arrowprops=dict(arrowstyle="<->", color=C_PURPLE, lw=1.8))
    ax2.text(5, 9.3, "Excedente / Desempleo", ha="center", color=C_PURPLE, fontweight="bold")
    setup_ax(ax2, "Precio Mínimo ($P_{\\min} > P^*$)", "$Q$", "$P$", (0, 10), (0, 12))
    ax2.legend(loc="lower right")
    save_fig(fig, "fig-26-controles-precios-y-cuotas")


# 27. Incidencia de impuestos y PIE (Clase 20)
def fig_27():
    fig, ax = plt.subplots(figsize=(7.6, 5.0))
    Q = np.linspace(0, 10, 200)
    # D: P = 12 - 1.5 Q, S: P = 2 + 0.5 Q => Eq: 12 - 1.5Q = 2 + 0.5Q => Q*=5, P*=4.5
    # Impuesto t = 4 => P_D - P_O = 4 => 12 - 1.5Q - (2 + 0.5Q) = 4 => 2Q = 6 => Q_t=3
    # P_D = 7.5, P_O = 3.5. Recaudación = 3 * 4 = 12. Carga cons = (7.5-4.5)*3=9, prod = (4.5-3.5)*3=3
    ax.add_patch(Polygon([[0, 4.5], [3, 4.5], [3, 7.5], [0, 7.5]], closed=True, facecolor=TINT_BLUE, label="Carga consumidor ($9$)"))
    ax.add_patch(Polygon([[0, 3.5], [3, 3.5], [3, 4.5], [0, 4.5]], closed=True, facecolor=TINT_GREEN, label="Carga productor ($3$)"))
    ax.add_patch(Polygon([[3, 3.5], [3, 7.5], [5, 4.5]], closed=True, facecolor=TINT_RED, label="Triángulo de Harberger ($PIE=4$)"))
    ax.plot(Q, 12 - 1.5*Q, color=C_BLUE, lw=2.5, label="Demanda (más inelástica)")
    ax.plot(Q, 2 + 0.5*Q, color=C_RED, lw=2.5, label="Oferta (más elástica)")
    ax.plot(Q, 6 + 0.5*Q, color=C_RED, lw=1.8, ls="--", label="$S + t$ ($t=4$)")
    ax.scatter([5, 3, 3], [4.5, 7.5, 3.5], color=C_DARK, s=60, zorder=6)
    ax.text(5.2, 4.5, "$E^*$", fontweight="bold", path_effects=HALO)
    ax.text(3.2, 7.7, "$P_D=7.5$", fontweight="bold", color=C_BLUE, path_effects=HALO)
    ax.text(3.2, 3.0, "$P_O=3.5$", fontweight="bold", color=C_GREEN, path_effects=HALO)
    setup_ax(ax, "Incidencia Fiscal y Pérdida Irrecuperable de Eficiencia ($PIE$)", "Cantidad ($Q$)", "Precio ($P$)", (0, 9), (0, 12.5))
    ax.legend(loc="upper right", fontsize=8.8)
    save_fig(fig, "fig-27-incidencia-impuestos-pie")


# 28. Gráfica auxiliar de práctica: Tarifas escalonadas de telefonía (Práctica 01)
def fig_28():
    fig, ax = plt.subplots(figsize=(7.4, 4.7))
    # Ejemplo clásico del taller: ingreso W=100, precio otros bienes p_y=1.
    # Llamadas x: primeros 40 min gratis (o tarifa plana $20), luego $1/min de 40 a 80, luego $0.5/min > 80.
    # Hagamos: cargo fijo $20 por primeros 30 min, luego $1/min.
    # Sin plan: p_x = 1.5. Con plan: x in [0,30] => y = 80; x > 30 => y = 80 - 1*(x - 30) = 110 - x.
    ax.plot([0, 30], [80, 80], color=C_BLUE, lw=2.6, label="Plan A: Cargo fijo $20$ (incluye $30$ min), luego $p_x=1$")
    ax.plot([30, 110], [80, 0], color=C_BLUE, lw=2.6)
    ax.plot([0, 66.67], [100, 0], color=C_RED, lw=2.2, ls="--", label="Plan B: Sin cargo fijo, $p_x = 1.5$")
    ax.scatter([30, 40], [80, 40], color=[C_DARK, C_GREEN], s=65, zorder=6)
    ax.annotate("Cruce ($40, 40$)", xy=(40, 40), xytext=(52, 58), fontsize=9.5, fontweight="bold",
                path_effects=HALO, arrowprops=dict(arrowstyle="->", color=C_DARK))
    setup_ax(ax, "Práctica 01: Restricción Presupuestaria con Tarifas por Tramos", "Minutos de llamada ($x$)", "Bien compuesto ($y$)", (0, 115), (0, 110))
    ax.legend(loc="upper right")
    save_fig(fig, "fig-28-practica-tarifas-tramos")



if __name__ == "__main__":
    fns = [
        fig_01, fig_02, fig_03, fig_04, fig_05, fig_06, fig_07,
        fig_08, fig_09, fig_10, fig_11, fig_12, fig_13, fig_14,
        fig_15, fig_16, fig_17, fig_18, fig_19, fig_20, fig_21,
        fig_22, fig_23, fig_24, fig_25, fig_26, fig_27, fig_28,
    ]
    for th in ("light", "dark"):
        apply_theme(th)
        for fn in fns:
            fn()
    tot_e = sum(r[2] for r in CHECK_RESULTS)
    tot_w = sum(r[3] for r in CHECK_RESULTS)
    print(f"[micro1] {len(CHECK_RESULTS)//2} figuras (x2 temas): {tot_e} errores, {tot_w} avisos.")
    for slug, th, ne, nw, errs in CHECK_RESULTS:
        if ne > 0:
            for e in errs:
                print(f"  ERROR {slug} [{th}]: {e['kind']} '{e['text']}' - {e['detail']}")
