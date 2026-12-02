---
title: "Clase 02: Representación de un Juego en Forma Extensiva y Teoría de Grafos"
course: "teoria-de-juegos"
order: 3
classType: "clase"
description: "Traducción didáctica y formalización matemática de los 6 componentes de un juego en forma extensiva (K, Z, R, P, Ki, A(x), Hi, pi) con árboles de tres jugadores, Matching Pennies, Carta Más Alta y el Caballo de Selten."
math: true
unit: "Unidad 1: Estructura Teórica"
conceptos: ["Forma extensiva", "Conjunto de información", "Información perfecta", "Caballo de Selten"]
---

## ¿Por qué Necesitamos "Notación Rara" para Dibujar un Árbol?

En la Clase 01 dibujamos árboles intuitivos con flechas y números. Ese dibujo funciona bien para dos jugadores y cuatro ramas, pero cuando modelamos una subasta, una negociación salarial infinita o un juego con azar e información oculta, el dibujo se queda corto si no tenemos una **definición matemática exacta** que evite ambigüedades: ¿quién mueve?, ¿qué ha visto antes?, ¿puede distinguir si está en la rama de arriba o en la de abajo?

La **forma extensiva**, denotada por `$\Gamma$`, responde exactamente a esa necesidad usando **teoría de grafos** (un árbol dirigido). Todo juego en forma extensiva se define mediante **6 componentes**:

$$
\begin{align*}
\Gamma = \left\{ N, \{K_i\}_{i=0}^n, R, \{H_i\}_{i=1}^n, \{A(x)\}_{x \in K \setminus Z}, \{\{\pi_i(z)\}_{i=1}^n\}_{z \in Z} \right\}
\end{align*}
$$

No te intimides por la expresión completa: vamos a desarmarla pieza por pieza y a ver cada símbolo sobre un árbol real.

---

## Los 6 Componentes de `$\Gamma$` Traducidos a Castellano

### 1. El Conjunto de Jugadores `$(N)$`

$$
\begin{align*}
N = \{0, 1, 2, \ldots, n\}
\end{align*}
$$

Los índices `$1, 2, \ldots, n$` representan a los jugadores reales que toman decisiones estratégicas. El índice **`$0$` representa a la Naturaleza** (*Nature*): un jugador ficticio no estratégico que introduce el azar (por ejemplo, repartir cartas de una baraja o sortear el tipo de un trabajador) mediante probabilidades objetivas conocidas.

### 2. El Orden de Sucesos: El Árbol `$(K, x_0, R, P, Z)$`

Un árbol de sucesos es un grafo sin ciclos compuesto por:
* **`$K$`:** Conjunto finito o infinito no vacío de **nodos** (cada punto de la historia del juego).
* **`$x_0 \in K$`:** El **nodo inicial o raíz** del árbol (donde arranca todo). Si la Naturaleza interviene al inicio, postulamos `$K_0 = \{x_0\}$`.
* **`$R$`:** Relación binaria de **precedencia estricta** sobre `$K$`. Escribir `$x R y$` significa *"el suceso `$x$` ocurre estrictamente antes que `$y$` en el camino del juego"*.
* **`$P$` y `$P^{-1}(x)$`:** Mientras `$R$` mide toda la historia previa, **`$P(x)$`** indica el **predecesor inmediato** único de `$x$`. A la inversa, **`$P^{-1}(x) = \{y \in K : P(y) = x\}$`** es el conjunto de **sucesores inmediatos** que nacen directamente de `$x$`.
* **`$Z \subset K$`:** Conjunto de **nodos finales o terminales**, donde el juego termina y ya no salen más ramas `$(z \in Z \iff P^{-1}(z) = \emptyset)$`. Por diferencia, **`$K \setminus Z$`** es el conjunto de **nodos de decisión** (iniciales e intermedios).

### 3. El Orden de Movimientos: La Partición `$(\{K_0, K_1, \ldots, K_n\})$`

El conjunto de nodos donde alguien debe elegir, `$K \setminus Z$`, se **particiona** en `$n + 1$` subconjuntos disjuntos:

$$
\begin{align*}
K \setminus Z = \bigcup_{i=0}^n K_i, \quad \text{con } K_i \cap K_j = \emptyset \; \forall i \neq j
\end{align*}
$$

Leer **`$x \in K_i$`** significa simplemente: *"una vez alcanzado el nodo `$x$`, es el turno del jugador `$i \in N$`"*.

### 4. Las Acciones Posibles `$(A(x))$`

Para todo nodo de decisión `$x \in K \setminus Z$`, el conjunto de acciones disponibles para quien decide allí se denota por **`$A(x)$`**. Cada rama que sale de `$x$` corresponde a una única acción `$a \in A(x)$` que conduce a un único sucesor inmediato en `$P^{-1}(x)$`. Matemáticamente, ambos conjuntos tienen exactamente el mismo tamaño (son isomórficos):

$$
\begin{align*}
\#\{A(x)\} = \#\{P^{-1}(x)\}
\end{align*}
$$

### 5. Los Conjuntos de Información (`$H_i$` y `$h \in H_i$`)

Aquí está el corazón de la teoría moderna de la información. Para cada jugador `$i \in N$`, sus nodos de decisión `$K_i$` se agrupan en una partición **`$H_i$`** de subconjuntos disjuntos llamados **conjuntos de información** `$(h \in H_i)$`:

$$
\begin{align*}
K_i = \bigcup_{h \in H_i} h \quad \text{con } h \cap h' = \emptyset \; \forall h \neq h'
\end{align*}
$$

> **¿Qué significa un conjunto de información `$h$`?** Si dos nodos `$x$` y `$x'$` pertenecen al mismo conjunto `$h$` (gráficamente unidos por una **línea punteada**), cuando le toca jugar al jugador `$i$` **no sabe si está en `$x$` o en `$x'$`**. Por coherencia lógica, en todos los nodos de un mismo `$h$` debe tener exactamente las mismas opciones disponibles: `$A(x) = A(x') = A(h)$` (si tuviera acciones distintas, sabría en qué nodo está).

Esto nos da una clasificación fundamental:
* **Juego de Información Perfecta:** Todos los conjuntos de información tienen un solo nodo (`$|h| = 1$` para todo `$h$`). Todo jugador observa siempre toda la historia previa.
* **Juego de Información Imperfecta:** Existe al menos un conjunto de información con dos o más nodos `$(|h| > 1)$`, porque algún movimiento previo (de otro jugador o de la Naturaleza) quedó oculto.

### 6. Los Pagos `$(\pi(z))$`

En cada nodo terminal `$z \in Z$` asignamos un vector `$n$`-dimensional de números reales:

$$
\begin{align*}
\pi(z) = \left(\pi_1(z), \pi_2(z), \ldots, \pi_n(z)\right) \in \mathbb{R}^n
\end{align*}
$$

Donde **`$\pi_i(z)$`** es la utilidad o pago que obtiene el jugador `$i$` si el juego termina en `$z$`.

---

## Anatomía Visual: Un Árbol de Tres Jugadores Paso a Paso

Observa cómo cobran vida los 6 componentes en el siguiente juego de 3 jugadores con información imperfecta:

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/anatomia-arbol-extensivo-light.svg" alt="Árbol en forma extensiva con tres jugadores: el Jugador 1 elige A, B o C en la raíz; tras A o B decide el Jugador 2 dentro de un mismo conjunto de información unido por línea punteada; tras (A, a) decide el Jugador 3." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/anatomia-arbol-extensivo-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: árbol en forma extensiva de 3 jugadores mostrando la raíz x0, acciones A(x), el conjunto de información h del Jugador 2 y los pagos terminales.</figcaption>
</figure>

Leamos cada elemento de esta gráfica con precisión:
* **Jugadores:** `$N = \{1, 2, 3\}$` (sin Naturaleza).
* **Raíz y acciones iniciales:** En `$x_0 \in K_1$`, el Jugador 1 tiene `$A(x_0) = \{A, B, C\}$`. Si elige `$C$`, el juego termina de inmediato en el nodo terminal con pago `$(5, 1, 0)$`.
* **Conjunto de información `$h \in H_2$`:** Si el Jugador 1 elige `$A$` o `$B$`, le toca al Jugador 2. La **línea punteada** que une sus dos nodos indica que forman un único conjunto de información `$h$`: el Jugador 2 sabe que el Jugador 1 *no* eligió `$C$`, pero **no sabe si eligió `$A$` o `$B$`**. Por eso sus acciones son idénticas en ambos nodos: `$A(h) = \{a, b\}$`.
* **Turno del Jugador 3:** Solo si el juego recorre `$A$` y luego `$a$`, se alcanza el nodo `$K_3$`, donde el Jugador 3 elige `$A(x) = \{\alpha, \beta\}$`.
* **Nodos terminales `$(Z)$`:** Hay `6` nodos terminales en total, cada uno rotulado con su vector `$\pi(z) = (\pi_1(z), \pi_2(z), \pi_3(z))$`.

---

## Tres Ejemplos Clásicos de Información Imperfecta

### 1. El Juego de las Monedas (*Matching Pennies*)

Dos jugadores (`$1$` y `$2$`) eligen **simultáneamente** cara (`$H$`, *Head*) o sello (`$T$`, *Tail*). Si coinciden, el Jugador 2 paga `1` dólar al Jugador 1; si difieren, el Jugador 1 paga `1` dólar al Jugador 2.

¿Cómo se dibuja una decisión simultánea en un árbol secuencial? Haciendo que el Jugador 1 mueva primero (`$H$` o `$T$`) y poniendo los dos nodos resultantes del Jugador 2 **dentro de un mismo conjunto de información** (unidos por una línea punteada). Como el Jugador 2 no observa la elección de 1, es estratégicamente idéntico a decidir al mismo tiempo.

### 2. El Juego de la Carta Más Alta (Azar + Asimetría de Información)

Se tiene una baraja de tres cartas: `$\{a \text{ (alta)}, m \text{ (media)}, b \text{ (baja)}\}$`.
1. La **Naturaleza `$(0)$`** reparte una carta al Jugador 1 (con probabilidad `$1/3$` cada una). El Jugador 1 la ve (información privada) y decide **Apostar `$(A)$`** o **Pasar `$(P)$`**.
2. Si el Jugador 1 apuesta, la **Naturaleza** entrega una de las dos cartas restantes al Jugador 2, quien la ve y decide también si **Apuesta `$(A)$`** o **Pasa `$(P)$`**.
3. Si ambos apuestan, quien tiene la carta más alta gana `100` dólares del oponente; si alguno pasa, ambos reciben `0`.

Aquí la Naturaleza crea **conjuntos de información** para el Jugador 2: cuando el Jugador 2 ve que tiene, por ejemplo, la carta media `$m$` y que 1 apostó, sabe que 1 tiene `$a$` o `$b$`, pero no cuál de las dos.

### 3. El Caballo de Selten (1975)

Este famoso árbol de 3 jugadores fue diseñado por Reinhard Selten para mostrar las sutilezas de la información imperfecta y los equilibrios secuenciales:

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/caballo-selten-light.svg" alt="Árbol del Caballo de Selten (1975) con tres jugadores: 1 elige C o B, 2 elige C prima o B prima tras C, y 3 decide I o D sin distinguir si llegó por B o por B prima." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/caballo-selten-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: El Caballo de Selten (1975). El Jugador 3 no puede distinguir entre los nodos alcanzados tras B o tras (C, B').</figcaption>
</figure>

Observa la trampa cognitiva del Caballo de Selten:
* Si el Jugador 1 elige `$B$`, el juego llega directamente al conjunto de información `$h \in H_3$` del Jugador 3.
* Si el Jugador 1 elige `$C$` y el Jugador 2 elige `$B'$`, el juego llega al **mismo** conjunto de información `$h \in H_3$` del Jugador 3.
* Como el Jugador 3 no sabe si llegó por la izquierda o por la derecha, solo puede fijar una única acción (`$I$` o `$D$`) para todo `$h$`. ¡Pero nota sus pagos! En el nodo izquierdo gana `2` con `$I$` `$(2 > 0)$`, mientras que en el nodo derecho gana `1` con `$D$` `$(1 > 0)$`. Su decisión óptima dependerá de qué probabilidad crea que asignaron `$1$` y `$2$` antes de llegar ahí.

En la **Clase 03** veremos cómo transformar cualquier árbol `$\Gamma$` en su matriz o **forma estratégica `$G(\Gamma)$`**, definiendo con total rigor qué es una **estrategia completa**.
