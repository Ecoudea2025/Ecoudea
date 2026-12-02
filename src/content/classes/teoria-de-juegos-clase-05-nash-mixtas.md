---
title: "Clase 05: Equilibrio de Nash, Mejores Respuestas y Estrategias Mixtas"
course: "teoria-de-juegos"
order: 6
classType: "clase"
description: "Equilibrio de Nash en estrategias puras, correspondencias de mejor respuesta, extensión mixta de von Neumann-Morgenstern, Teorema de Existencia de Nash (1951), Debreu-Fan-Glicksberg (1952) y estrategias racionalizables."
math: true
unit: "Unidad 2: Análisis de la Forma Estratégica"
conceptos: ["Equilibrio de Nash", "Mejor respuesta", "Estrategia mixta", "Estrategia racionalizable"]
---

## Cuando la Dominancia No Basta: El Equilibrio de Nash

En la Clase 04 vimos que si un juego no tiene estrategias estrictamente dominadas, la E.I.E.E.D. se queda paralizada. Para avanzar, John Nash (1950) propuso una idea engañosamente simple: en lugar de preguntar qué estrategias son siempre malas, preguntemos **qué perfil de estrategias es estable una vez que todos anticipan correctamente lo que harán los demás**.

### Definición 2: Equilibrio de Nash en Estrategias Puras

Sea `$G(\Gamma)$` un juego en forma estratégica. El perfil estratégico `$s^* = (s_1^*, s_2^*, \ldots, s_n^*)$` es un **Equilibrio de Nash (EN)** si para todo jugador `$i = 1, 2, \ldots, n$` y toda estrategia alternativa `$s_i \in S_i$`:

$$
\begin{align*}
\pi_i(s_i^*, s_{-i}^*) \geq \pi_i(s_i, s_{-i}^*)
\end{align*}
$$

> **Intuición estratégica:** Un Equilibrio de Nash es una situación donde **ningún jugador tiene incentivos unilaterales para desviarse**. Dado lo que están haciendo los demás `$(s_{-i}^*)$`, lo mejor que puede hacer el jugador `$i$` es mantener `$s_i^*$`.

### Conexión entre E.I.E.E.D. y Equilibrio de Nash

* Todo Equilibrio de Nash en forma estratégica involucra únicamente estrategias que sobreviven a la E.I.E.E.D. `$(s_i^* \in S_i^\infty)$`.
* Si un juego es **soluble por dominancia** `$(\prod_{i=1}^n S_i^\infty = \{s^*\})$`, entonces `$s^*$` es el **único candidato** (y único Equilibrio de Nash puro) del juego, como `$(Y, A)$` en el Ejemplo 1.
* Pero lo contrario **no** es cierto: un juego puede no eliminar ninguna estrategia con E.I.E.E.D. y aun así tener un único Equilibrio de Nash.

#### Ejemplo 2: Donde la E.I.E.E.D. Falla pero Nash Encuentra la Solución

Observa la Tabla 5 (las mejores respuestas están marcadas con asterisco `*`):

| Jugador 1 \ Jugador 2 | `$I$` | `$C$` | `$D$` |
| :--- | :--- | :--- | :--- |
| **`$A$`** | `$0, 4^*$` | `$4^*, 0$` | `$5, 3$` |
| **`$M$`** | `$4^*, 0$` | `$0, 4^*$` | `$5, 3$` |
| **`$B$`** | `$3, 5$` | `$3, 5$` | `$6^*, 6^*$` |

En este juego no se elimina ninguna estrategia por dominancia estricta `$(S_1^\infty \times S_2^\infty = \{A, M, B\} \times \{I, C, D\})$`. Sin embargo, al buscar celdas donde ambos jugadores juegan su mejor respuesta simultánea, el único perfil sin desviaciones unilaterales beneficiosas es **`$EN = \{(B, D)\}$`**.

---

## ¿Siempre Existe un Equilibrio de Nash en Estrategias Puras?

En el Dilema del Prisionero hay `1` equilibrio puro; en la Batalla de los Sexos simultánea hay `2`. Pero considera ahora el **Juego de las Monedas (*Matching Pennies*)**:

| Jugador 1 \ Jugador 2 | `$H$` | `$T$` |
| :--- | :--- | :--- |
| **`$H$`** | `$1, -1$` | `$-1, 1$` |
| **`$T$`** | `$-1, 1$` | `$1, -1$` |

Si buscas una celda estable en estrategias puras, **no existe ninguna**:
* En `$(H, H)$`, el Jugador 2 quiere desviarse a `$T$` `$(1 > -1)$`.
* En `$(H, T)$`, el Jugador 1 quiere desviarse a `$T$` `$(1 > -1)$`.
* En `$(T, T)$`, el Jugador 2 quiere desviarse a `$H$` `$(1 > -1)$`.
* En `$(T, H)$`, el Jugador 1 quiere desviarse a `$H$` `$(1 > -1)$`.

Para garantizar que todo juego finito tenga solución, debemos permitir que los jugadores **aleatoricen** sus decisiones.

---

## La Extensión Mixta del Juego

Sea `$S_i = \{s_{i1}, s_{i2}, \ldots, s_{ir_i}\}$` el espacio de `$r_i$` estrategias puras del jugador `$i$`. Una **estrategia mixta** para el jugador `$i$` es una distribución de probabilidad sobre `$S_i$`:

$$
\begin{align*}
\Sigma_i = \left\{ \sigma_i = (\sigma_{i1}, \sigma_{i2}, \ldots, \sigma_{ir_i}) \in \mathbb{R}^{r_i} : \sigma_{iq} \geq 0 \; \forall q, \quad \sum_{q=1}^{r_i} \sigma_{iq} = 1 \right\}
\end{align*}
$$

Donde `$\sigma_{iq}$` es la probabilidad con la que el jugador `$i$` elige la estrategia pura `$s_{iq}$`. Geométricamente, `$\Sigma_i$` es el simplex de vectores no negativos de dimensión `$r_i$` que suman `1`.

### Pagos Esperados (von Neumann-Morgenstern)

Dado un perfil mixto `$\sigma = (\sigma_1, \ldots, \sigma_n) \in \Sigma = \Sigma_1 \times \cdots \times \Sigma_n$`, como las aleatorizaciones son **independientes**, el pago esperado del jugador `$i$` es:

$$
\begin{align*}
\pi_i(\sigma) = \sum_{q_1=1}^{r_1} \cdots \sum_{q_n=1}^{r_n} \sigma_{1q_1} \sigma_{2q_2} \cdots \sigma_{nq_n} \, \pi_i(s_{1q_1}, \ldots, s_{nq_n})
\end{align*}
$$

#### Cálculo Explícito en el Juego de las Monedas

Sean `$\sigma_1 = (\sigma_{1H}, 1 - \sigma_{1H})$` y `$\sigma_2 = (\sigma_{2H}, 1 - \sigma_{2H})$`. El pago esperado del Jugador 1 es:

$$
\begin{align*}
\pi_1(\sigma_1, \sigma_2) &= (1)\sigma_{1H}\sigma_{2H} + (-1)\sigma_{1H}(1 - \sigma_{2H}) + (-1)(1 - \sigma_{1H})\sigma_{2H} + (1)(1 - \sigma_{1H})(1 - \sigma_{2H}) \\
&= \sigma_{1H}(2\sigma_{2H} - 1) + (1 - \sigma_{1H})(1 - 2\sigma_{2H}) \\
&= (1 - 2\sigma_{1H})(1 - 2\sigma_{2H})
\end{align*}
$$

Y como es suma cero, `$\pi_2(\sigma_1, \sigma_2) = -\pi_1(\sigma_1, \sigma_2) = -(1 - 2\sigma_{1H})(1 - 2\sigma_{2H})$`.

---

## Correspondencia de Mejor Respuesta y Existencia del Equilibrio

Para cada jugador `$i \in N$`, definimos la **correspondencia de mejor respuesta** `$\rho_i : \Sigma_{-i} \rightrightarrows \Sigma_i$` (con doble flecha porque puede devolver un conjunto de estrategias, no solo un punto):

$$
\begin{align*}
\rho_i(\sigma_{-i}) = \left\{ \sigma_i \in \Sigma_i : \pi_i(\sigma_i, \sigma_{-i}) \geq \pi_i(\tilde{\sigma}_i, \sigma_{-i}) \; \forall \tilde{\sigma}_i \in \Sigma_i \right\}
\end{align*}
$$

### Definición 3 y 4: Equilibrio de Nash en Estrategias Mixtas

El perfil estratégico `$\sigma^* = (\sigma_1^*, \ldots, \sigma_n^*)$` es un **Equilibrio de Nash** si:

$$
\begin{align*}
\forall i \in N, \quad \sigma_i^* \in \rho_i(\sigma_{-i}^*) \quad \Longleftrightarrow \quad \sigma^* \in \rho(\sigma^*)
\end{align*}
$$

Es decir, el Equilibrio de Nash es un **punto fijo** de la correspondencia conjunta de mejor respuesta `$\rho$`.

### ¿Por qué el Principio de Indiferencia? (Volviendo a las Monedas)

Mirando `$\pi_1(\sigma_1, \sigma_2) = (1 - 2\sigma_{1H})(1 - 2\sigma_{2H})$`:
* Si el Jugador 2 elige `$\sigma_{2H} > 1/2$`, entonces `$(1 - 2\sigma_{2H}) < 0$`, y el Jugador 1 maximiza eligiendo `$\sigma_{1H} = 1$` (siempre `$H$`).
* Si `$\sigma_{2H} < 1/2$`, entonces `$(1 - 2\sigma_{2H}) > 0$`, y el Jugador 1 maximiza eligiendo `$\sigma_{1H} = 0$` (siempre `$T$`).
* **Solo si `$\sigma_{2H} = 1/2$`** el Jugador 1 queda indiferente `$(\pi_1 = 0)$` y está dispuesto a aleatorizar cualquier `$\sigma_{1H} \in [0, 1]$`.

> **Por qué funciona:** El Jugador 2 no elige `$\sigma_{2H} = 1/2$` para beneficiarse a sí mismo directamente, sino porque es la **única probabilidad que vuelve al Jugador 1 no explotable** e indiferente entre `$H$` y `$T$`. Simétricamente, el Jugador 1 elige `$\sigma_{1H} = 1/2$` para hacer indiferente al Jugador 2.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/mejor-respuesta-monedas-light.svg" alt="Correspondencias de mejor respuesta rho_1 y rho_2 en el cuadrado unitario [0,1]x[0,1] para Matching Pennies, cruzándose en el único equilibrio de Nash mixto (1/2, 1/2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/mejor-respuesta-monedas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: intersección de las correspondencias de mejor respuesta en Matching Pennies, revelando el único equilibrio de Nash mixto en (1/2, 1/2).</figcaption>
</figure>

### Dos Teoremas Fundamentales de Existencia

1. **Teorema de Nash (1951):** *Todo juego finito en forma estratégica —esto es, su extensión mixta— posee al menos un Equilibrio de Nash.* (Se demuestra verificando las hipótesis del **teorema del punto fijo de Kakutani** sobre `$\rho$`).
2. **Teorema de Debreu, Fan y Glicksberg (1952):** *Si en un juego en forma estratégica `$G(\Gamma)$` cada espacio de estrategias `$S_i \subseteq \mathbb{R}^m$` es **compacto y convexo**, y cada función de pagos `$\pi_i(s)$` es **continua en `$s$` y cuasi-cóncava en `$s_i$`** (como en los modelos de Cournot con cantidades continuas), entonces el juego posee al menos un Equilibrio de Nash en estrategias puras.*

---

## Estrategias Dominadas por Mixtas y Estrategias Racionalizables

Una estrategia pura `$s_i \in S_i$` también puede estar **estrictamente dominada por una estrategia mixta** `$\sigma_i^* \in \Sigma_i$` si:

$$
\begin{align*}
\pi_i(\sigma_i^*, s_{-i}) > \pi_i(s_i, s_{-i}) \quad \forall s_{-i} \in S_{-i}
\end{align*}
$$

### Ejemplo 3 (Tabla 7): El Poder Oculto de Mezclar

Considera el siguiente juego donde **ninguna estrategia pura** domina estrictamente a otra:

| Jugador 1 \ Jugador 2 | `$D$` | `$E$` | `$F$` |
| :--- | :--- | :--- | :--- |
| **`$A$`** | `$5, 3$` | `$5, 4$` | `$2, 3$` |
| **`$B$`** | `$1, 4$` | `$1, 0$` | `$8, 3$` |
| **`$C$`** | `$2, 2$` | `$2, 5$` | `$4, 4$` |

Sin embargo, si el Jugador 1 usa la estrategia mixta `$\sigma_1 = (\sigma_{1A}, \sigma_{1B}, \sigma_{1C}) = (1/2, 1/2, 0)$`, sus pagos esperados frente a cada columna de 2 son:
* Contra `$D$` o `$E$`: `$5(1/2) + 1(1/2) = 3 > 2$` (supera a `$C$`).
* Contra `$F$`: `$2(1/2) + 8(1/2) = 5 > 4$` (también supera a `$C$`).

Más aún, si planteamos `$\sigma_{1A} = p \in [0, 1]$` y `$\sigma_{1B} = 1 - p$`, la mezcla domina a `$C$` siempre que `$1 + 4p > 2$` y `$8 - 6p > 4$`, es decir, para todo `$p \in (1/4, 2/3)$`.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/dominancia-mixta-ejemplo3-light.svg" alt="Gráfico de pago esperado del Jugador 1 al mezclar A y B frente a la estrategia pura C contra D, E y F, mostrando la franja p en (1/4, 2/3) donde la mezcla domina estrictamente a C." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/dominancia-mixta-ejemplo3-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: demostración gráfica de cómo cualquier mezcla entre A y B con p en (1/4, 2/3) domina estrictamente a la estrategia pura C en todas las columnas.</figcaption>
</figure>

Eliminada `$C$`, en la matriz restante `$\{A, B\} \times \{D, E, F\}$`, la estrategia `$F$` del Jugador 2 queda estrictamente dominada por la mezcla `$\sigma_2 = (\sigma_{2D}, \sigma_{2E}) = (9/10, 1/10)$`:
* Contra `$A$`: `$3(9/10) + 4(1/10) = 3.1 > 3$`.
* Contra `$B$`: `$4(9/10) + 0(1/10) = 3.6 > 3$`.

Descartada `$F$`, en la tabla `$\{A, B\} \times \{D, E\}$` la estrategia pura `$A$` domina estrictamente a `$B$` `$(5 > 1)$`, y finalmente el Jugador 2 elige `$E$` `$(4 > 3)$`. Las estrategias que sobreviven a la eliminación iterativa usando dominancia por puras y mixtas se llaman **estrategias racionalizables**. Todo Equilibrio de Nash es siempre racionalizable, y en este juego el único equilibrio es `$(A, E)$`.
