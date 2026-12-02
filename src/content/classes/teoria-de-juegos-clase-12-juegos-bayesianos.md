---
title: "Clase 12: Juegos Bayesianos y Equilibrio de Bayes-Nash (BNE)"
course: "teoria-de-juegos"
order: 13
classType: "clase"
description: "Transformación de Harsanyi (1967-1968) para juegos estáticos de información incompleta, formalización del Juego Bayesiano BG, definición del Equilibrio de Bayes-Nash (BNE) y aplicaciones a la Batalla de los Sexos y Cournot con costos inciertos."
math: true
unit: "Unidad 4: Información Incompleta"
conceptos: ["Juego Bayesiano", "Transformación de Harsanyi", "Equilibrio de Bayes-Nash", "Tipos privados"]
---

## Cuando Desconocemos al Rival: Información Incompleta

En todas las clases anteriores asumimos **información completa**: cada jugador conocía con certeza las preferencias, los costos y los pagos de sus oponentes. En la economía real ocurre lo contrario: una firma no conoce los costos marginales exactos de su competidor, un comprador desconoce la calidad real de un auto usado, y un empleador ignora la productividad verdadera de un candidato.

¿Cómo analizar estratégicamente un juego si ni siquiera conocemos la matriz de pagos del otro? **John Harsanyi (1967–1968)** resolvió este problema transformando la **información incompleta** (no saber quién es el otro) en **información imperfecta** (no haber observado una jugada previa del azar):

1. **La Naturaleza `$(N=0)$` mueve primero:** Al inicio del juego (*ex ante*), la Naturaleza sortea estocásticamente todos los rasgos privados no observados (los **tipos** `$t = (t_1, \ldots, t_n)$`) según una distribución de probabilidad `$P(t)$` de conocimiento común.
2. **Diseminación asimétrica (*interim*):** Antes de elegir su acción, cada jugador `$i$` es informado **únicamente de su propio tipo `$t_i$`**, pero permanece ignorante del tipo de los demás `$t_{-i}$`.
3. **Decisión óptima:** Conociendo `$t_i$` y formando probabilidades condicionales `$P_i(t_{-i} \mid t_i)$` sobre los demás mediante la Regla de Bayes, cada agente elige su plan de acción.

---

## Formalización de un Juego Bayesiano `$(BG)$`

Un **Juego Bayesiano estático** se define mediante la tupla:

$$
\begin{align*}
BG = \left\{ N, \{T_i\}_{i=1}^n, \{A_i\}_{i=1}^n, \{\pi_i(\cdot)\}_{i=1}^n, P(\cdot) \right\}
\end{align*}
$$

Donde:
* **`$N = \{1, 2, \ldots, n\}$`**: conjunto de jugadores reales.
* **`$T_i$`**: espacio de tipos del jugador `$i$`, siendo `$T = T_1 \times \cdots \times T_n$` el espacio de perfiles de tipos.
* **`$A_i$`**: espacio de acciones del jugador `$i$`, siendo `$A = A_1 \times \cdots \times A_n$`.
* **`$\pi_i : T \times A \longrightarrow \mathbb{R}$`**: función de pagos del jugador `$i$` (depende tanto de las acciones como de los tipos).
* **`$P : T \longrightarrow [0, 1]$`**: distribución de probabilidad discreta (con `$P(t) > 0$`) con la que la Naturaleza sortea `$t \in T$`.

Como cada tipo `$t_i \in T_i$` constituye un conjunto de información separado para el jugador `$i$`, una **estrategia pura** es una función `$s_i : T_i \longrightarrow A_i$` (y en estrategias mixtas, `$\gamma_i : T_i \longrightarrow \Delta(A_i)$`).

### Definición: Equilibrio de Bayes-Nash `$(BNE)$`

Un perfil estratégico `$s^* = (s_1^*, \ldots, s_n^*)$` es un **Equilibrio de Bayes-Nash (BNE)** de `$BG$` si para cada jugador `$i \in N$`, para cada uno de sus tipos posibles `$t_i \in T_i$`, y para toda acción alternativa `$s_i \in A_i$`:

$$
\begin{align*}
\sum_{t_{-i} \in T_{-i}} P_i(t_{-i} \mid t_i) \, \pi_i\left(t_i, t_{-i}, s_i^*(t_i), s_{-i}^*(t_{-i})\right) \geq \sum_{t_{-i} \in T_{-i}} P_i(t_{-i} \mid t_i) \, \pi_i\left(t_i, t_{-i}, s_i, s_{-i}^*(t_{-i})\right)
\end{align*}
$$

Donde las creencias condicionales se calculan por la **Regla de Bayes**:

$$
\begin{align*}
P_i(t_{-i} \mid t_i) = \frac{P(t_i, t_{-i})}{\sum_{t_{-i}' \in T_{-i}} P(t_i, t_{-i}')}
\end{align*}
$$

*(Teorema de existencia: todo juego bayesiano finito posee al menos un Equilibrio de Bayes-Nash, posiblemente en estrategias mixtas).*

---

## Aplicación 1: La Batalla de los Sexos con Información Incompleta

Supongamos que **Ella `$(1)$`** y **Él `$(2)$`** deciden simultáneamente entre ir al **Fútbol `$(F)$`** o de **Compras `$(C)$`**. Ella conoce sus propios gustos y los de Él, pero Él no sabe si Ella es **"fan del fútbol" (`$t_{11}$`, Tabla 1)** con probabilidad `$p$`, o **"fan de las compras" (`$t_{12}$`, Tabla 2)** con probabilidad `$1 - p$`:

| Tabla 1 (`$t_{11}$`: Fan del Fútbol, prob. `$p$`) | `$F$` | `$C$` |
| :--- | :--- | :--- |
| **`$F$`** | `$3, 2$` | `$2, 1$` |
| **`$C$`** | `$0, 0$` | `$1, 3$` |

| Tabla 2 (`$t_{12}$`: Fan de Compras, prob. `$1-p$`) | `$F$` | `$C$` |
| :--- | :--- | :--- |
| **`$F$`** | `$1, 2$` | `$0, 1$` |
| **`$C$`** | `$2, 0$` | `$3, 3$` |

* **Decisión de Ella `$(1)$`:** Observa su tipo y tiene una estrategia dominante en cada caso: `$s_1^*(t_{11}) = F$` (pues `$3 > 0$` y `$2 > 1$`) y `$s_1^*(t_{12}) = C$` (pues `$2 > 1$` y `$3 > 0$`). Así, `$s_1^* = (F, C)$`.
* **Decisión de Él `$(2)$`:** Sabe que Ella jugará `$s_1^* = (F, C)$`, por lo que compara sus pagos esperados según su creencia `$p$`:

$$
\begin{align*}
\mathbb{E}[\pi_2(F)] &= 2p + 0(1 - p) = 2p \\
\mathbb{E}[\pi_2(C)] &= 1p + 3(1 - p) = 3 - 2p
\end{align*}
$$

Igualando ambos pagos esperados encontramos el umbral crítico:

$$
\begin{align*}
2p > 3 - 2p \iff 4p > 3 \iff p > \frac{3}{4}
\end{align*}
$$

Por lo tanto, el **Equilibrio de Bayes-Nash** en función de `$p$` es:
* Si `$p > 3/4$`: `$\left((F, C), F\right)$`.
* Si `$p < 3/4$`: `$\left((F, C), C\right)$`.
* Si `$p = 3/4$`: Él es indiferente y cualquier estrategia mixta `$\gamma_2^*(t_2) = (x, 1-x)$` con `$x \in [0, 1]$` forma un BNE.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/bayes-nash-batalla-umbral-light.svg" alt="Rectas de pago esperado de Él al elegir Fútbol (2p) frente a Compras (3 - 2p), cruzándose en el umbral crítico p* = 3/4." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/bayes-nash-batalla-umbral-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: cambio de régimen en el Equilibrio de Bayes-Nash de la Batalla de los Sexos alrededor de la creencia crítica p* = 3/4.</figcaption>
</figure>

---

## Aplicación 2: Duopolio de Cournot con Costos Inciertos

Consideremos dos firmas `$N = \{1, 2\}$` con demanda inversa `$P(Q) = M - d(q_1 + q_2)$` (`$M, d > 0$` de conocimiento común) y costos lineales `$C_i(q_i) = c q_i$`. El costo marginal puede ser bajo `$(c = 1)$` o alto `$(c = 2)$`:
* La **Firma 1** conoce con certeza el valor de `$c$`: `$T_1 = \{1, 2\}$`.
* La **Firma 2** está desinformada `$(T_2 = \{t_2\})$` y asigna probabilidad `$p$` a `$c = 1$` y `$1 - p$` a `$c = 2$`.

Un BNE en estrategias puras consta de tres cantidades `$\left(q_{11}^*, q_{12}^*; q_2^*\right)$`:

1. **Condición para la Firma 1 (para cada tipo `$c \in \{1, 2\}$`):** Toma como dada `$q_2^*$` y maximiza `$\pi_1 = [M - d(q_1 + q_2^*) - c]q_1$`. Su C.P.O. produce:

$$
\begin{align*}
q_{11}^* &= \frac{M - 1 - d q_2^*}{2d} \tag{TJ-12.1} \\
q_{12}^* &= \frac{M - 2 - d q_2^*}{2d} \tag{TJ-12.2}
\end{align*}
$$

2. **Condición para la Firma 2:** Maximiza su beneficio esperado respecto a los dos escenarios posibles de `$c$` y a las cantidades anticipadas `$(q_{11}^*, q_{12}^*)$`:

$$
\begin{align*}
\max_{q_2 \in \mathbb{R}_+} \; p \left[M - d(q_{11}^* + q_2) - 1\right] q_2 + (1 - p)\left[M - d(q_{12}^* + q_2) - 2\right] q_2
\end{align*}
$$

Derivando respecto a `$q_2$` e igualando a cero:

$$
\begin{align*}
p\left(M - d q_{11}^* - 2d q_2^* - 1\right) + (1 - p)\left(M - d q_{12}^* - 2d q_2^* - 2\right) = 0
\end{align*}
$$

Agrupando los términos constantes y en `$q_2^*$` (usando `$p(1) + (1-p)(2) = 2 - p$`):

$$
\begin{align*}
2d q_2^* = M - (2 - p) - d\left[p q_{11}^* + (1 - p)q_{12}^*\right] \tag{TJ-12.3}
\end{align*}
$$

3. **Sustitución y Solución Final:** De `(TJ-12.1)` y `(TJ-12.2)` calculamos el promedio ponderado `$p q_{11}^* + (1-p)q_{12}^* = \frac{M - (2 - p) - d q_2^*}{2d}$`. Reemplazando esto en `(TJ-12.3)`:

$$
\begin{align*}
2d q_2^* &= M - (2 - p) - \frac{1}{2}\left[M - (2 - p) - d q_2^*\right] \\
\frac{3}{2} d q_2^* &= \frac{1}{2}\left[M - 2 + p\right] \implies q_2^* = \frac{M - 2 + p}{3d}
\end{align*}
$$

Sustituyendo `$q_2^*$` de vuelta en `(TJ-12.1)` y `(TJ-12.2)` obtenemos el **BNE completo**:

$$
\begin{align*}
q_{11}^* = \frac{2M - 1 - p}{6d}, \qquad q_{12}^* = \frac{2M - 4 - p}{6d}, \qquad q_2^* = \frac{M - 2 + p}{3d}
\end{align*}
$$

> **Intuición económica:** Observa que si `$p = 1$` (certidumbre de costos bajos `$c=1$`), todas las cantidades convergen a `$\frac{M-1}{3d}$` (Cournot clásico); si `$p = 0$` `$(c=2)$`, convergen a `$\frac{M-2}{3d}$`. Cuando hay incertidumbre `$p \in (0, 1)$`, la Firma 1 produce **menos** cuando tiene costos altos que cuando tiene costos bajos `$(q_{12}^* < q_{11}^*)$`, mientras la Firma 2 elige un punto intermedio ponderado por su creencia `$p$`.
