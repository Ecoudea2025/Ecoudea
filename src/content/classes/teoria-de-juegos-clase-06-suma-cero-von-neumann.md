---
title: "Clase 06: Suma Cero, Paranoia Racional y Von Neumann"
course: "teoria-de-juegos"
order: 7
classType: "clase"
description: "Juegos de suma cero: estrategias Maximin y Minimax, punto de silla, Teorema de Von Neumann y cálculo práctico en matrices."
math: true
unit: "Unidad 2: Forma Estratégica y Aplicaciones"
bloom: [entender, aplicar, analizar]
conceptos: ["Suma cero", "Maximin", "Minimax", "Punto de silla"]
---

> **Recorderis:** Los juegos de suma cero son un caso especial del [Equilibrio de Nash en puras y mixtas](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas "Existencia del equilibrio mixto y mejores respuestas") donde $\pi_1 + \pi_2 = 0$, como vimos en *Matching Pennies* en la [Clase 01](/cursos/teoria-de-juegos/teoria-de-juegos-clase-01-introduccion-dilemas "Juegos de conflicto puro"). Practica puntos de silla y penaltis en el [Taller 1](/cursos/teoria-de-juegos/teoria-de-juegos-practica-01-taller-1 "Problemas 14 a 17 de suma cero").

## Cuando Tu Felicidad Es Exactamente Mi Desgracia

Hasta ahora vimos juegos donde podíamos ganar juntos (como la Batalla de los Sexos) o perder juntos (como el Dilema del Prisionero). Pero en el ajedrez, el póker, un duelo de penaltis o una pelea por cuota fija de mercado, **el pastel no crece**: cada peso que tú ganas sale directamente del bolsillo del otro. Esos son los **juegos de suma cero**, donde $u_1(s) + u_2(s) = 0$, o de manera equivalente $u_2(s) = -u_1(s)$.

Como todo lo que te beneficia perjudica al rival, las matrices de suma cero suelen escribirse mostrando **un solo número por celda**: el pago del Jugador 1 (el Jugador 2 automáticamente gana el negativo de ese número). El objetivo del Jugador 1 es maximizar ese número; el del Jugador 2 es hacerlo lo más pequeño posible.

## Maximin y Minimax: El Arte de Cubrirse las Espaldas

En un juego de suma cero, la paranoia está completamente justificada. Supón que eres el Jugador 1 y piensas: *"si elijo esta fila, mi rival me va a hacer el mayor daño posible dentro de esa fila"*. Entonces, para cada fila calculas el **peor pago posible** (el mínimo de esa fila), y luego eliges la fila cuyo peor escenario sea el menos malo:

$$
\begin{aligned}
v_1 = \max_{s_1 \in S_1} \min_{s_2 \in S_2} u_1(s_1, s_2)
\end{aligned}
$$

Ese valor $v_1$ se llama **valor Maximin**: es tu piso garantizado, lo mínimo que te vas a llevar sin importar qué tan genio o malvado sea tu oponente.

Ahora ponte en los zapatos del Jugador 2, que quiere minimizar lo que gana el Jugador 1. Para cada columna, el Jugador 2 sabe que el Jugador 1 buscará el **máximo** pago de esa columna. Así que el Jugador 2 escoge la columna cuyo máximo sea lo más bajito posible:

$$
\begin{aligned}
v_2 = \min_{s_2 \in S_2} \max_{s_1 \in S_1} u_1(s_1, s_2)
\end{aligned}
$$

Ese valor $v_2$ se llama **valor Minimax**: es el techo máximo que el Jugador 2 permite que alcance el Jugador 1. Siempre se cumple que el piso no supera al techo ($v_1 \le v_2$).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/punto-silla-suma-cero-light.svg" alt="Punto de silla, valor Maximin y valor Minimax en suma cero" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/punto-silla-suma-cero-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## El Punto de Silla y el Teorema de Von Neumann (1928)

¿Cuándo existe un Equilibrio de Nash en **estrategias puras** en un juego de suma cero? Exactamente cuando el piso del Jugador 1 coincide con el techo del Jugador 2 ($v_1 = v_2 = v^*$). A esa celda —que es simultáneamente el **mínimo de su fila** y el **máximo de su columna**— se le llama **punto de silla** (como la silla de montar de un caballo, que curva hacia arriba en una dirección y hacia abajo en la otra).

En la figura de arriba se representa una matriz $3 \times 2$ con estrategias $A, B, C$ para el Jugador 1 y $D, E$ para el Jugador 2:

| J1 \ J2 | $D$ | $E$ | Mínimo de fila |
| :--- | :--- | :--- | :--- |
| $A$ | $2$ | $1$ | **$1$ (Maximin $v_1 = 1$)** |
| $B$ | $0$ | $-3$ | $-3$ |
| $C$ | $4$ | $0$ | $0$ |
| Máximo de col. | $4$ | **$1$ (Minimax $v_2 = 1$)** | **Punto de silla $v^* = 1$** |

Como $v_1 = v_2 = 1$, la celda $(A, E)$ es el **punto de silla** y único Equilibrio de Nash en estrategias puras del juego.

Ahora contrasta con esta otra matriz $3 \times 3$, donde el piso y el techo **no** coinciden:

| J1 \ J2 | $I$ | $C$ | $D$ | Mínimo de fila |
| :--- | :--- | :--- | :--- | :--- |
| $Ar$ | $3$ | $5$ | $1$ | $1$ |
| $Me$ | $4$ | $2$ | $3$ | $2$ (Maximin $v_1 = 2$) |
| $Ab$ | $-1$ | $0$ | $4$ | $-1$ |
| Máximo de col. | $4$ | $5$ | $4$ | Techo $v_2 = 4$ |

Aquí $v_1 = 2 < v_2 = 4$, así que **no hay punto de silla en puras**. Si hubiera un $2$ en la intersección de mínimo de fila y máximo de columna, ese sería el punto de silla y el valor del juego.

¿Y qué pasa cuando $v_1 < v_2$ como en la tabla anterior? Ahí aparece **John von Neumann (1928)** con su famoso **Teorema Minimax**: si permitimos **estrategias mixtas**, la brecha entre $v_1$ y $v_2$ desaparece por arte de magia! Siempre existe un par de distribuciones de probabilidad $\sigma_1^*$ y $\sigma_2^*$ y un único **valor del juego $v^*$** tal que:

$$
\begin{aligned}
\max_{\sigma_1} \min_{\sigma_2} E[u_1(\sigma_1, \sigma_2)] = v^* = \min_{\sigma_2} \max_{\sigma_1} E[u_1(\sigma_1, \sigma_2)]
\end{aligned}
$$

Además, en suma cero todo Equilibrio de Nash es intercambiable y garantiza exactamente el mismo valor $v^*$. No tienes que preocuparte por "cuál equilibrio coordinar": cualquier equilibrio protege tu valor garantizado.

## Mini-glosario

* **Juego de suma cero:** juego estrictamente competitivo en el que la suma de los pagos de todos los jugadores es constante e igual a cero en cada resultado.
* **Maximin:** estrategia conservadora que maximiza la ganancia mínima garantizada frente al peor escenario posible.
* **Punto de silla:** celda de una matriz de suma cero que es a la vez el mínimo de su fila y el máximo de su columna, definiendo un Equilibrio de Nash puro.

## Referencias

* Von Neumann, J. (1928). Zur Theorie der Gesellschaftsspiele. *Mathematische Annalen*, 100(1), 295-320.
* Binmore, K. (2007). *Playing for Real: A Text on Game Theory*. Oxford University Press.
