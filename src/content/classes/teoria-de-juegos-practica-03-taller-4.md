---
title: "Práctica 03: Taller 4 Resuelto — Juegos Bayesianos y Señalización"
course: "teoria-de-juegos"
order: 17
classType: "practica"
description: "Resolución directa del Cuarto Taller de Teoría de Juegos: Dilema del Prisionero con información incompleta, juego R/NR vs NE/E, Cournot con costos inciertos, Bertrand asimétrico, Batalla de los Sexos y árboles de Señalización (Figuras 1 y 2)."
math: true
unit: "Prácticas y Talleres Resueltos"
conceptos: ["Juego bayesiano estático", "Regla de Bayes", "Equilibrio separador y agrupador", "Señalización"]
---

## Enfoque Práctico: Tipos, Pagos Esperados y Chequeo de Desviaciones

En juegos bayesianos y de señalización todo se reduce a dos pasos sencillos:
1. El jugador que **sabe** su tipo elige lo mejor para cada caso.
2. El jugador que **no sabe** calcula el promedio ponderado por las probabilidades y elige lo que más le pague en promedio. Y en señalización, probamos los 4 casos (`II`, `DD`, `ID`, `DI`) viendo si alguien quiere desviarse.

---

## Solucionario Directo Paso a Paso

### 1. ¿Qué es un Juego Bayesiano Estático? (Punto 1)
Es un juego simultáneo donde al menos un jugador tiene información privada (**su tipo**) que afecta los pagos. Una **estrategia pura** dice qué acción toma el jugador para cada tipo posible suyo, y un **Equilibrio de Bayes-Nash** es un perfil donde cada tipo de cada jugador maximiza su pago esperado dadas sus creencias sobre los tipos de los demás.

---

### 2. Dilema del Prisionero con Información Incompleta (Punto 2)
El Jugador 1 no sabe si el Jugador 2 es **Normal** (Tabla 1, prob. `$p$`) o **Cooperativo** (Tabla 2, prob. `$1-p$`). El Jugador 2 sí sabe quién es.

* **Paso 1 (Jugador 2):**
  * Si es **Normal (Tabla 1):** `$N$` le paga más que `$C$` tanto contra `$C$` `$(3>2)$` como contra `$N$` `$(1>0)$`. Siempre juega **`$N$`**.
  * Si es **Cooperativo (Tabla 2):** contra `$C$` prefiere `$C$` `$(4>3)$`, y contra `$N$` también prefiere `$C$` `$(2>1)$`. Siempre juega **`$C$`**.
  * Estrategia de 2: **`$(N \text{ si normal}, \; C \text{ si cooperativo})$`**.

* **Paso 2 (Jugador 1):** Sabiendo lo que hace 2, calcula su pago esperado:
  * Si juega `$C$`: `$0 \cdot p + 4 \cdot (1 - p) = 4 - 4p$`.
  * Si juega `$N$`: `$1 \cdot p + 3 \cdot (1 - p) = 3 - 2p$`.
  * ¿Cuándo prefiere `$C$`? Cuando `$4 - 4p \geq 3 - 2p \iff 1 \geq 2p \iff p \leq \frac{1}{2}$`.

* **Equilibrios de Bayes-Nash:**
  * Si `$p < 1/2$` (es muy probable que 2 sea cooperativo): **`$(C, (N, C))$`**.
  * Si `$p > 1/2$` (es muy probable que 2 sea normal): **`$(N, (N, C))$`**.
  * Si `$p = 1/2$`: ambos son equilibrios.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-dilema-umbral-light.svg" alt="Pagos esperados del Jugador 1 al jugar C (4 - 4p) frente a N (3 - 2p), cruzándose en el umbral crítico p* = 1/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-dilema-umbral-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: el Jugador 1 coopera (C) cuando la probabilidad p de enfrentar a un rival normal es menor que 1/2, y deserta (N) cuando supera 1/2.</figcaption>
</figure>

---

### 3. Juego `$2\times 2$` (`$R/NR$` vs. `$NE/E$`, Punto 3)
Jugador 1 sabe qué tabla aplica; Jugador 2 asigna `$p$` a la Tabla 1 y `$1 - p$` a la Tabla 2.

* **Observa primero a 1:** En **ambas** tablas, la fila `$NR$` paga más que `$R$` si 2 juega `$NE$` (`$3 > 0$` y `$3 > 2$`). Pero si 2 juega `$E$`, en Tabla 1 prefiere `$NR$` `$(5 > 2)$`, y en Tabla 2 prefiere `$R$` `$(4 > 2)$`.
* **Estrategias posibles de 1 `(Tabla 1, Tabla 2)`:** tiene `4` planes: `$(R, R)$`, `$(R, NR)$`, `$(NR, R)$`, `$(NR, NR)$`.
* **Probemos los candidatos:**
  1. **¿Sirve `$(NR, NR)$` para 1?** Si 1 siempre juega `$NR$`, en ambas tablas 2 gana `2` con `$NE$` y `0` con `$E$`, así que 2 juega **`$NE$`**. Ante `$NE$`, 1 efectivamente prefiere `$NR$` en Tabla 1 `$(3>0)$` y en Tabla 2 `$(3>2)$`. **¡`((NR, NR), NE)` es BNE para todo `$p \in (0, 1)$`!**
  2. **¿Sirve `$(NR, R)$` para 1?** Si 1 juega `$NR$` en T1 y `$R$` en T2, entonces:
     * Pago esperado de 2 si juega `$NE$`: `$2p + (-1)(1-p) = 3p - 1$`.
     * Pago esperado de 2 si juega `$E$`: `$0p + 0(1-p) = 0$`.
     * Si `$p < 1/3$`, `$3p - 1 < 0$`, luego 2 elige **`$E$`**. Y ante `$E$`, 1 efectivamente prefiere `$NR$` en T1 `$(5>2)$` y `$R$` en T2 `$(4>2)$`. **¡`((NR, R), E)` es BNE si `$p < 1/3$`!**

---

### 4. Cournot con Costos Inciertos (Punto 4)
Demanda `$P(Q) = M - d(q_1 + q_2)$`. Firma 1 conoce `$c \in \{1, 2\}$`; Firma 2 da prob. `$p$` a `$c=1$` y `$1-p$` a `$c=2$`.
* **Firma 1:** Maximiza `$[M - d(q_1 + q_2) - c]q_1$`. Derivando respecto a `$q_1$`:

$$
\begin{align*}
q_{11} = \frac{M - 1 - d q_2}{2d}, \qquad q_{12} = \frac{M - 2 - d q_2}{2d}
\end{align*}
$$

* **Firma 2:** Maximiza `$p[M - d(q_{11}+q_2) - 1]q_2 + (1-p)[M - d(q_{12}+q_2) - 2]q_2$`. Derivando e igualando a cero, y sustituyendo `$q_{11}$` y `$q_{12}$`:

$$
\begin{align*}
q_2^* = \frac{M - 2 + p}{3d}, \qquad q_{11}^* = \frac{2M - 1 - p}{6d}, \qquad q_{12}^* = \frac{2M - 4 - p}{6d}
\end{align*}
$$

---

### 5. Batalla de los Sexos como Juego de Señalización (Punto 5)
Ella (`1`) mueve primero (`$F$` o `$C$`) sabiendo si es Tabla 1 (fan fútbol) o Tabla 2 (fan compras); Él (`2`) observa qué eligió Ella y responde `$F$` o `$C$`.
* Si Ella es fan de fútbol `$(t_1)$`: si Él la sigue a donde vaya, Ella gana `3` en `$F$` y `1` en `$C$`, así que siempre elige `$F$`.
* Si Ella es fan de compras `$(t_2)$`: si Él la sigue, Ella gana `3` en `$C$` y `1` en `$F$`, así que siempre elige `$C$`.
* Como Él la observa, en `$F$` Él aprende que es `$t_1$` (`$2>1$` `$\to$` elige `$F$`) y en `$C$` aprende que es `$t_2$` (`$3>0$` `$\to$` elige `$C$`).
* **Único equilibrio separador:** Ella juega **`$(F, C)$`** y Él juega **`$(F \text{ si } F, \; C \text{ si } C)$`**.

---

### 6. Bertrand Asimétrico con Productos Diferenciados (Punto 6)
Demanda `$q_i = a - p_i - b_i p_j$` con costos cero `$(\Pi_i = p_i(a - p_i - b_i p_j))$`. Firma 1 sabe ambos tipos `$(b_1, b_2)$`; Firma 2 solo sabe su propio `$b_2$` y da prob. `$\theta$` a `$b_1 = b_A$` y `$1-\theta$` a `$b_1 = b_B$`.
* **Mejores respuestas de Firma 1** (para cada par `$(b_1, b_2)$`): `$p_1(b_1, b_2) = \frac{a - b_1 p_2(b_2)}{2}$`.
* **Mejores respuestas de Firma 2** (para `$b_2 \in \{b_A, b_B\}$`), promediando sobre `$b_1$`:

$$
\begin{align*}
p_2(b_2) = \frac{a - b_2 \left[\theta p_1(b_A, b_2) + (1 - \theta) p_1(b_B, b_2)\right]}{2}
\end{align*}
$$

Sustituyendo `$p_1(b_1, b_2)$` dentro de `$p_2(b_2)$` y llamando `$\bar{b} = \theta b_A + (1-\theta)b_B$`:

$$
\begin{align*}
p_2(b_2) = \frac{a(2 - b_2)}{4 - b_2 \bar{b}}, \qquad p_1(b_1, b_2) = \frac{a}{2} - \frac{b_1}{2} p_2(b_2)
\end{align*}
$$

---

### 7. Regla de Bayes en Juegos Bayesianos (Punto 7)
Si la Naturaleza sortea el perfil `$(t_i, t_{-i})$` con probabilidad `$p(t_i, t_{-i})$`, el evento `$B$` es *"el jugador `$i$` recibe su tipo `$t_i$`"*, cuya probabilidad total es la suma sobre todos los posibles tipos de los rivales: `$P(B) = \sum_{t_{-i} \in T_{-i}} p(t_{-i}, t_i)$`. Por definición de probabilidad condicional, `$p(t_{-i} \mid t_i) = \frac{p(t_{-i}, t_i)}{\sum_{t_{-i} \in T_{-i}} p(t_{-i}, t_i)}$`.

---

### 8. Juegos de Señalización: Figuras 1 y 2 (Puntos 8 y 9)

#### Figura 1 `$(p(t_1) = p(t_2) = 0.5)$`

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig1-light.svg" alt="Árbol del Juego de Señalización (Figura 1 del Taller 4) con tipos t1 y t2 equiprobables, mensajes I y D, creencias mu y mu', y respuestas a y b." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig1-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: árbol de señalización de la Figura 1 del Taller 4. En I la acción a domina a b para el Jugador 2; en D depende de si mu' supera 2/3.</figcaption>
</figure>

* En `$I$`, los pagos de 2 son `3` vs `0` arriba (`$t_1$`) y `4` vs `1` abajo (`$t_2$`): **`$a$` siempre le gana a `$b$` para cualquier `$\mu$`** `$(3\mu + 4(1-\mu) > 1-\mu)$`.
* En `$D$`, los pagos son `(2, 1)` vs `(0, 0)` arriba (`$t_1$`) y `(0, 0)` vs `(1, 2)` abajo (`$t_2$`). Entonces `$a$` paga `$\mu'$`, y `$b$` paga `$2(1-\mu')$`, luego 2 elige `$a$` si `$\mu' > 2/3$` y `$b$` si `$\mu' < 2/3$`.

Probamos los 4 casos de 1:
1. **Agrupación `$(I, I)$`:** En `$I$`, 2 juega `$a$` (`$t_1$` gana `1`, `$t_2$` gana `2`). Si fuera de senda en `$D$` 2 juega `$b$` (con `$\mu' < 2/3$`), `$t_1$` ganaría `0` y `$t_2$` ganaría `1`, así que ninguno se desvía. **Es PBE: `$((I, I), (a, b))$` con `$\mu = 0.5, \; \mu' < 2/3$`.**
2. **Agrupación `$(D, D)$`:** `$\mu' = 0.5 < 2/3 \implies$` 2 juega `$b$` (`$t_1$` gana `0`, `$t_2$` gana `1`). Si se desvían a `$I$`, 2 juega `$a$` y ganan `1` y `2`. Se desvían. **No es PBE.**
3. **Separación `$(I, D)$`:** En `$D$`, `$\mu' = 0 \implies$` 2 juega `$b$` (`$t_2$` gana `1`), pero yéndose a `$I$` gana `2`. **No es PBE.**
4. **Separación `$(D, I)$`:** En `$D$`, `$\mu' = 1 \implies$` 2 juega `$a$` (`$t_1$` gana `2`); en `$I$`, `$\mu = 0 \implies$` 2 juega `$a$` (`$t_2$` gana `2`). Ninguno mejora desviándose. **Es PBE: `$((D, I), (a, a))$` con `$\mu' = 1, \; \mu = 0$`.**

#### Figura 2 `$(p(t_1) = p(t_2) = 0.5)$`

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig2-light.svg" alt="Árbol del Juego de Señalización (Figura 2 del Taller 4) con tipos t1 y t2 equiprobables, pagos (2,4) bajo (I, a) y mismas creencias en D." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: árbol de señalización de la Figura 2 del Taller 4. En I ambos tipos obtienen 2 si el Jugador 2 responde a.</figcaption>
</figure>

* En `$I$`: arriba `(2,4)` vs `(1,0)`, abajo `(2,4)` vs `(1,1)` `$\implies$` **`$a$` siempre le gana a `$b$` para cualquier `$\mu$`** (`4 > 0` y `4 > 1`), y para 1 siempre paga `2`.
* En `$D$`: igual que en la Figura 1, 2 elige `$a$` si `$\mu' > 2/3$` y `$b$` si `$\mu' < 2/3$`.

Probamos los 4 casos de 1:
1. **Agrupación `$(I, I)$`:** En `$I$`, 2 juega `$a$` (ambos tipos ganan `2`). Si en `$D$` 2 juega `$b$` `$(\mu' < 2/3)$`, ganarían `0` y `1`, así que nadie se desvía. **Es PBE: `$((I, I), (a, b))$` con `$\mu = 0.5, \; \mu' < 2/3$`.**
2. **Agrupación `$(D, D)$`:** `$\mu' = 0.5 < 2/3 \implies$` 2 juega `$b$` (ganan `0` y `1`), pero en `$I$` ganan `2`. Se desvían. **No es PBE.**
3. **Separación `$(I, D)$`:** En `$D$`, `$\mu' = 0 \implies$` 2 juega `$b$` (`$t_2$` gana `1`), pero en `$I$` gana `2`. **No es PBE.**
4. **Separación `$(D, I)$`:** En `$D$`, `$\mu' = 1 \implies$` 2 juega `$a$` (`$t_1$` gana `2`); en `$I$`, `$\mu = 0 \implies$` 2 juega `$a$` (`$t_2$` gana `2`). Ninguno mejora desviándose. **Es PBE: `$((D, I), (a, a))$` con `$\mu' = 1, \; \mu = 0$`.**
