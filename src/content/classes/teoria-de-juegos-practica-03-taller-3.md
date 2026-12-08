---
title: "Práctica 03: Taller 3 Resuelto (Subjuegos, Stackelberg y Rubinstein)"
course: "teoria-de-juegos"
order: 14
classType: "practica"
description: "Solución completa de los 11 problemas del Tercer Taller: entrada al mercado, I+D Norte/Sur, Figuras 1 a 6 (EN y ENPS), sindicato, Stackelberg y Rubinstein."
math: true
unit: "Unidad 3: Juegos Dinámicos y Refinamientos"
bloom: [aplicar, analizar, evaluar]
conceptos: ["ENPS", "Inducción hacia atrás", "Stackelberg", "Negociación de Rubinstein"]
---

> **Repaso previo (Recorderis):** Este taller cubre toda la Unidad 3: [Clase 09 (Amenazas no creíbles y ENPS)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-09-amenazas-no-creibles-enps), [Clase 10 (Stackelberg, sindicatos y Rubinstein)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-10-stackelberg-sindicatos-rubinstein) y [Clase 11 (Juegos en dos etapas y repetidos)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-11-juegos-dos-etapas-y-repetidos).

## Cazando Amenazas Falsas en el Tercer Taller

Este taller oficial de la Unidad 3 (11 problemas completos) pone a prueba todo lo que vimos sobre árboles secuenciales, líneas punteadas que bloquean subjuegos, liderazgo de Stackelberg y negociación de Rubinstein. Vamos uno por uno sin saltarnos ningún paso.

## Problemas 1 y 2: Entrada al Mercado e I+D Norte/Sur

**Problema 1 (Entrada al mercado):** Firma 1 decide si `Entra` o `No entra` ($(0, 2)$). Si entra, Firma 2 elige `Conceder` ($(1, 1)$) o `Pelear` ($(-1, -1)$).
* **a. Formas:** en el árbol, 1 mueve primero y 2 observa la entrada antes de decidir. La matriz estratégica $2 \times 2$ cruza $\{\text{Entrar}, \text{No entra}\}$ con $\{\text{Conceder}, \text{Pelear}\}$.
* **b. Equilibrios de Nash:** hay dos EN en puras: ($\text{Entrar}, \text{Conceder}$) y ($\text{No entra}, \text{Pelear}$).
* **c. ENPS:** por inducción hacia atrás, si 1 entra, 2 prefiere `Conceder` ($1 > -1$). Anticipándolo, 1 prefiere `Entrar` ($1 > 0$). Único ENPS: **($\text{Entrar}, \text{Conceder}$)**.

**Problema 2 (Centros de I+D en Norte o Sur):** Empresa 1 elige primero ( $N$ o $S$ ); Empresa 2 observa y luego elige ( $N$ o $S$ ).
* **a. Equilibrios de Nash:** 1 tiene $\{N, S\}$ y 2 tiene cuatro estrategias contingentes ($NN, NS, SN, SS$). Los EN en puras son ($N, NN$), ($N, NS$) y ($S, SS$).
* **b. ENPS:** si 1 elige $N$, 2 elige $N$ ($3 > 2$). Si 1 elige $S$, 2 elige $S$ ($4 > 1$). Así que en el subjuego raíz, 1 compara $N \to (4, 3)$ contra $S \to (3, 4)$, eligiendo $N$. Único ENPS: **($N, NS$)** (la ventaja de mover primero impone el Norte).

## Problemas 3 a 6 y 9: Figuras 1 a 6 del Taller 3

**Problema 3 (Figura 1):** 1 elige $A$ o $B$; 2 tiene un conjunto de información $\{A, B\}$ y elige $X$ o $Y$. Tras ($A, X$), 1 vuelve a mover eligiendo $C$ ($(1, 0)$) o $D$ ($(2, 10)$).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig1-light.svg" alt="Árbol en forma extensiva de la Figura 1 del Taller 3" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig1-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Solución:** hay un único subjuego propio interno tras ($A, X$), donde 1 elige **$D$** ($2 > 1$). Reemplazando `$(A, X)` por ($2, 10$), el juego restante es simultáneo $2 \times 2$ entre $\{A, B\}$ y $\{X, Y\}$: tras $A$, 2 prefiere $X$ ($10 > 5$); tras $B$, 2 prefiere $Y$ ($8 > 3$); frente a $X$, 1 prefiere $B$ ($8 > 2$); frente a $Y$, 1 prefiere $A$ ($5 > 3$). No hay ENPS en puras! El único ENPS es en mixtas (y los EN en puras sin restricción de subjuego tampoco existen si $D$ domina, o con $C$ revisando `((B, C), Y)` donde frente a $C$ 2 prefiere $Y$ ($5 > 0$) pero entonces 1 prefiere $A$ ($5 > 3$), tampoco cierra!). Así que el juego solo tiene equilibrio en estrategias mixtas.

**Problema 4 (Figura 2):** 1 elige $C$ ($(3, 2)$), $B$ o $A$. Tras $B$ o $A$, 2 (sin distinguir) elige $b$ o $a$.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig2-light.svg" alt="Árbol en forma extensiva de la Figura 2 del Taller 3" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Solución:** no hay subjuegos propios internos porque la nube de duda une $B$ y $A$. En la matriz $3 \times 2$, el pago máximo de 1 al elegir $C$ es $3$. Si 2 elige $b$, 1 saca $3$ con $C$ o $B$; si 2 elige $a$, 1 saca $3$ con $C$ o $A$. Revisando a 2: frente a $C$, 2 es indiferente entre $a$ y $b$ ($2 = 2$), así que **($C, a$) y ($C, b$)** son EN (y también ENPS al no haber subjuegos propios). Además **($B, b$)** da ($3, 1$), pero frente a $B$, 2 prefiere $a$ ($2 > 1$), así que no es EN. Y frente a $A$, 2 prefiere $a$ ($1 > 0$), donde 1 saca $3$ (empate con $C$ ), por tanto **($A, a$)** también es EN y ENPS! En PBE, bajo $C$, cualquier creencia $\mu$ mantiene óptimo $a$ o $b$.

**Problema 5 (Figura 3):** 1 elige $A$ ($(1, 3)$), $B$ o $C$. Tras $B$ o $C$, 2 (en misma nube) elige $a$ o $b$.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig3-light.svg" alt="Árbol en forma extensiva de la Figura 3 del Taller 3" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig3-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Solución:** no hay subjuegos propios internos. Si 2 elige $b$, 1 prefiere $C$ ($2 > 1 > 0$), y frente a $C$, 2 prefiere $b$ ($1 > 0$), dando el EN y ENPS **($C, b$)**. Si 2 elige $a$, 1 prefiere $A$ ($1 > 0$), y frente a $A$ cualquier acción de 2 empata ($3 = 3$), dando también **($A, a$)** como EN y ENPS. Sin embargo, como PBE, si 1 juega $A$ y 2 cree con alta probabilidad que llegó por $B$, $b$ paga $2 > 1$ y $a$ nunca sería óptimo bajo ninguna creencia sobre $\{B, C\}$! Por eso el único **PBE** es **($C, b$)** (ejemplo clásico de por qué el PBE supera al ENPS cuando la nube empieza arriba).

**Problema 6 (Figuras 4 y 5):**

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig4-light.svg" alt="Árbol de tres jugadores de la Figura 4 del Taller 3" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig4-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Figura 4:** el Jugador 3 no distingue entre $B$ y ($C, B'$), así que no hay subjuegos propios internos (`ENPS = EN`). Si 3 juega $I$, 2 tras $C$ elige $B'$ ($4 > 1$), y 1 prefiere $C$ ($4 > 3$): perfil **($C, B', I$)**? Ojo: frente a ($C, B'$), 3 prefiere $D$ ($1 > 0$)! Si 3 juega $D$, 2 elige $C'$ ($1 > 0$) y 1 elige $C$ ($1 > 0$). Pero frente a $C$, la nube de 3 no se alcanza y cualquier jugada de 3 es indiferente, aunque en ($C, C', D$) 3 sostiene $C'$ con $D$. Revisando ($B, C', I$): frente a $B$, 3 prefiere $I$ ($2 > 0$), 2 elige $C'$ o $B'$, pero si 3 juega $I$ y 2 elige $B'$, 1 se desvía a $C$. Así el ENPS limpio es **($C, C', D$)**.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig5-light.svg" alt="Árbol en forma extensiva de la Figura 5 del Taller 3" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig5-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Figura 5:** hay un subjuego propio empezando en el Jugador 2 (tras $A$ ). Dentro de ese subjuego simultáneo entre 2 ($\{a, b\}$) y 1 ($\{C, D\}$): tras $a$, 1 elige $C$ ($3 > 1$); tras $b$, 1 elige $D$ ($0 = 0$). Frente a $C$, 2 elige $a$ ($-1 > -3$). Frente a $D$, 2 elige $b$ ($0 > -2$). Así hay **dos** equilibrios en el subjuego: ($a, C$) (que paga ($3, -1$) a 1, por lo que 1 en la raíz elige $A$ ) y ($b, D$) (que paga ($0, 0$) a 1, por lo que 1 en la raíz elige $B$, ganando ($1, 0$) ). Los dos ENPS son **($(A, C), a$)** y **($(B, D), b$)**.

**Problema 9 (Figura 6):** 1 elige $Z, X$ o $Y$. Tras $Z$ o $X$, 2 no los distingue y elige $R$ o $L$. Tras ($X, L$), 1 elige $B$ o $A$. Tras $Y$, 2 sí sabe que fue $Y$ y elige $R$ o $L$.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig6-light.svg" alt="Árbol en forma extensiva de la Figura 6 del Taller 3" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-taller3-fig6-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Solución:** hay dos subjuegos propios internos:
  1. Tras $Y$: 2 elige **$L$** ($3 > 2$), dejando pago ($2, 3$) para 1 si juega $Y$.
  2. Tras ($X, L$): 1 elige **$B$** ($3 > 1$), dejando ($3, 2$).
  Ahora resolvemos la etapa superior entre 1 ($\{Z, X, Y\}$) y 2 en la nube $\{Z, X\}$ ($\{R, L\}$): si 2 elige $R$, 1 gana $1$ con $Z$, $0$ con $X$ y $2$ con $Y$ (gana $Y$!). Si 2 elige $L$, 1 gana $0$ con $Z$, $3$ con $X$ y $2$ con $Y$ (gana $X$, y frente a $X$, 2 prefiere $L$ porque $2 > 0$!). Por tanto **($(X, B), (L, L)$)** es ENPS; y también **($(Y, B), (R, L)$)** es ENPS porque si 1 juega $Y$, la nube $\{Z, X\}$ no se alcanza y $R$ en esa nube es consistente!

## Problemas 7, 8, 10 y 11: Sindicato, Stackelberg y Rubinstein

**Problema 7 (Sindicato y Empresa, Leontief):** el sindicato exige $w$; la empresa observa $w$ y elige $L$.
* **Solución:** en forma extensiva, el sindicato mueve primero ($w \ge 0$) y la empresa responde en un continuo de subjuegos ($L \ge 0$). En la etapa 2, la empresa maximiza $I(L) - wL$, por lo que su mejor respuesta $L^*(w)$ satisface la condición de primer orden $I'(L^*(w)) = w$, con pendiente negativa dado que $I''(L) < 0$.

**Problema 8 (Stackelberg con $P = M - dQ$ y $c$ ):**
* **Solución:** en etapa 2, $R_2(q_1) = (M - c - d q_1)/(2d)$. Sustituyendo en $\pi_1$ y derivando respecto a $q_1$, obtenemos $q_1^* = (M - c)/(2d)$ y $q_2^* = (M - c)/(4d)$.

**Problemas 10 y 11 (Stahl-Rubinstein con $\delta_1, \delta_2$ para $T=3$, $T$ finito y $T \to \infty$ ):**
* **Solución para $T = 3$:** en la ronda 3 (propone 1, última ronda), 1 ofrece $0$ a 2 y se queda con $1$. En la ronda 2 (propone 2), para que 2 convenza a 1 de aceptar hoy en vez de esperar a la ronda 3 (donde 1 ganaría $\delta_1 \cdot 1$ ), 2 ofrece $\delta_1$ a 1 y se queda con $1 - \delta_1$. En la ronda 1 (propone 1), 1 sabe que si 2 rechaza se llevará $\delta_2(1 - \delta_1)$ en la ronda 2, así que 1 ofrece justo eso a 2 y se queda con **$s_1^* = 1 - \delta_2(1 - \delta_1)$** en acuerdo inmediato.
* **Límite $T \to \infty$:** iterando la serie geométrica alternada para $T$ finito y tomando el límite cuando $T \to \infty$, obtenemos la fórmula estacionaria única de Rubinstein:
  $$
  \begin{aligned}
  s_1^* = \frac{1 - \delta_2}{1 - \delta_1 \delta_2}, \qquad s_2^* = \frac{\delta_2(1 - \delta_1)}{1 - \delta_1 \delta_2}
  \end{aligned}
  $$

## Mini-glosario

* **Subjuego propio:** subjuego distinto del árbol completo que inicia en un nodo solitario posterior a la raíz.
* **Senda de equilibrio:** secuencia de acciones que efectivamente se observa desde la raíz hasta una hoja cuando todos juegan sus estrategias de equilibrio.
* **Líder de Stackelberg:** empresa que compromete su nivel de producción antes que su competidora, internalizando la función de reacción de esta última.

## Referencias

* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Rubinstein, A. (1982). Perfect equilibrium in a bargaining model. *Econometrica*, 50(1), 97-109.
