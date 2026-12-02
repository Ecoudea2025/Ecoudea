---
title: "Clase 07: Aplicaciones del Equilibrio de Nash: Oligopolios de Cournot y Bertrand"
course: "teoria-de-juegos"
order: 8
classType: "clase"
description: "Aplicación del Teorema de Debreu, Fan y Glicksberg (1952) a juegos económicos continuos: derivación paso a paso del duopolio de Cournot (1838) en cantidades y del oligopolio de Bertrand (1883) en precios con la Paradoja de Bertrand."
math: true
unit: "Unidad 2: Análisis de la Forma Estratégica"
conceptos: ["Oligopolio de Cournot", "Oligopolio de Bertrand", "Paradoja de Bertrand", "Debreu-Fan-Glicksberg"]
---

## De las Matrices Finitas a los Mercados Continuos

En las Clases 04 a 06 trabajamos con juegos finitos donde cada jugador elegía entre dos o tres acciones discretas. Sin embargo, en la economía industrial las empresas eligen **cantidades o precios continuos** `$q_i, p_i \in \mathbb{R}_+$`. ¿Cómo garantizamos que exista un Equilibrio de Nash en estrategias puras sin tener que aleatorizar?

Aquí entra en acción el **Teorema de Debreu, Fan y Glicksberg (1952)** que enunciamos en la Clase 05: si para todo jugador `$i \in N$`, su espacio de estrategias `$S_i \subseteq \mathbb{R}^m$` es **compacto y convexo**, y su función de beneficios `$\pi_i(s)$` es **continua en `$s$` y cuasi-cóncava en `$s_i$`** (por ejemplo, una parábola cóncava respecto a su propia variable), entonces **existe al menos un Equilibrio de Nash en estrategias puras**. Veamos sus dos aplicaciones más célebres.

---

## Aplicación 1: El Oligopolio de Cournot (1838)

Consideremos `$2$` empresas `$\{i, j\}$` que producen un bien homogéneo de forma **simultánea** eligiendo cantidades `$q_i, q_j \in \mathbb{R}_+$`:
* **Demanda inversa del mercado:** `$P(Q) = a - Q$`, donde `$Q = q_i + q_j$` es la producción agregada `$(a > c > 0)$`.
* **Costos de producción:** `$c_i(q_i) = c q_i$` y `$c_j(q_j) = c q_j$` con costo marginal constante `$c > 0$`.

### Paso 1: Traducción a la Forma Estratégica `$G(\Gamma)$`
* **Jugadores:** `$N = \{i, j\}$`.
* **Espacio de estrategias:** `$S_i = S_j = \mathbb{R}_+$` (en la práctica acotado al intervalo compacto `$[0, a]$`, pues producir más de `$a$` lleva el precio a cero).
* **Pagos (beneficios):**

$$
\begin{align*}
\pi_i(q_i, q_j) = P(Q)q_i - c_i(q_i) = (a - q_i - q_j)q_i - c q_i
\end{align*}
$$

### Paso 2: Problema de Optimización y Mejores Respuestas
Para que `$(q_i^*, q_j^*)$` sea un Equilibrio de Nash, cada firma debe maximizar su beneficio tomando como dada la cantidad del rival:

$$
\begin{align*}
\max_{q_i \in [0, \infty)} \pi_i(q_i, q_j^*) = \max_{q_i \in [0, \infty)} \left\{ (a - c - q_j^*)q_i - q_i^2 \right\}
\end{align*}
$$

Suponiendo solución interior `$(q < a - c)$`, tomamos la Condición de Primer Orden (C.P.O.) para ambas firmas:

$$
\begin{align*}
\frac{\partial \pi_i}{\partial q_i} = a - 2q_i^* - q_j^* - c &= 0 \implies q_i^* = R_i(q_j^*) = \frac{1}{2}(a - q_j^* - c) \tag{TJ-7.1} \\
\frac{\partial \pi_j}{\partial q_j} = a - 2q_j^* - q_i^* - c &= 0 \implies q_j^* = R_j(q_i^*) = \frac{1}{2}(a - q_i^* - c) \tag{TJ-7.2}
\end{align*}
$$

### Paso 3: Resolución del Sistema Simultáneo
Sustituyendo `(TJ-7.2)` en `(TJ-7.1)` (o aprovechando la simetría `$q_i^* = q_j^*$`):

$$
\begin{align*}
q_i^* = \frac{1}{2}\left(a - \frac{1}{2}(a - q_i^* - c) - c\right) \implies 4q_i^* = a - c + q_i^* \implies q_i^* = q_j^* = \frac{1}{3}(a - c)
\end{align*}
$$

> **Intuición económica:** Si las empresas coludieran como un monopolio conjunto, producirían `$Q^m = \frac{a-c}{2}$`, es decir, `$\frac{a-c}{4}$` cada una. En Cournot, cada firma internaliza solo su propio impacto sobre el precio y no la pérdida que le causa a su rival al expandir la oferta; por eso producen más `$\left(\frac{a-c}{3} > \frac{a-c}{4}\right)$` y ganan menos que bajo colusión, replicando un Dilema del Prisionero continuo.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/cournot-mejores-respuestas-light.svg" alt="Plano (qi, qj) con las funciones de reacción R1(q2) y R2(q1) de Cournot cruzándose en (a-c)/3, comparado con el punto de colusión en (a-c)/4." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/cournot-mejores-respuestas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: intersección de las curvas de mejor respuesta en el duopolio de Cournot frente al punto de colusión monopolística.</figcaption>
</figure>

*(Extensión a `$N$` firmas: si hay `$N$` empresas simétricas con `$P(Q) = a - bQ$`, la C.P.O. lleva a `$q_i^* = \frac{a-c}{b(N+1)}$` y `$Q^* = \frac{N}{N+1}\frac{a-c}{b}$`; cuando `$N \to \infty$`, el precio `$P(Q^*) \to c$` y se recupera la competencia perfecta).*

---

## Aplicación 2: El Oligopolio de Bertrand (1883) y su Paradoja

Joseph Bertrand criticó a Cournot argumentando que, en la realidad, las empresas compiten fijando **precios**, no cantidades. Veamos cómo cambia el equilibrio cuando la variable estratégica es el vector de precios `$p = (p_1, p_2, \ldots, p_n)$`.

### Estructura del Juego de Bertrand
* **Jugadores:** `$N = \{1, 2, \ldots, n\}$` con `$n \geq 2$` firmas que producen un **bien homogéneo**.
* **Estrategias:** Cada firma elige simultáneamente un precio `$p_i \in \mathbb{R}_+ = [0, \infty)$`.
* **Demanda y costos:** La demanda agregada es `$F: \mathbb{R}_+ \to \mathbb{R}_+$` (decreciente en el precio más bajo), los costos marginales son constantes e idénticos `$c > 0$`, y `$F(c) > 0$`.
* **Regla de asignación de demanda:** Como el bien es idéntico y los consumidores tienen información perfecta, todos compran a la firma (o firmas) que fije el **precio mínimo** `$\theta(p) = \min\{p_1, p_2, \ldots, p_n\}$`. Si varias empatan en `$\theta(p)$`, se reparten la demanda `$F(\theta(p))$` de forma uniforme.

Así, la función de pagos `$\pi_i(p)$` es discontinua:

$$
\begin{align*}
\pi_i(p) = \begin{cases} 0 & \text{si } p_i > \theta(p) \\ (p_i - c) \cdot \dfrac{F(\theta(p))}{\#\{j \in N : p_j = \theta(p)\}} & \text{si } p_i = \theta(p) \end{cases}
\end{align*}
$$

Donde `$\#\{\cdot\}$` denota la cardinalidad (número de firmas empatadas en el precio mínimo).

### Caracterización del Equilibrio de Bertrand-Nash `$(p^*)$`

**Proposición:** Todo vector de precios de equilibrio `$p^*$` satisface:

$$
\begin{align*}
\theta(p^*) = c \quad \text{y} \quad \#\left\{j \in N : p_j^* = \theta(p^*)\right\} \geq 2
\end{align*}
$$

¿Por qué ocurre esto? Razonemos por contradicción:
1. Si `$\theta(p^*) > c$` y una sola firma cobra `$\theta(p^*)$`, otra firma `$k$` que vendía `0` puede desviarse cobrando `$\theta(p^*) - \varepsilon > c$`, capturando **todo** el mercado y pasando de beneficio `0` a beneficio positivo.
2. Si `$\theta(p^*) > c$` y varias firmas empatan en ese precio compartiendo el mercado, cualquiera de ellas puede bajar su precio apenas `$\varepsilon$` y quedarse con el `100%` de las ventas en lugar de una fracción.
3. Si `$\theta(p^*) < c$`, quien vende al precio mínimo pierde dinero por cada unidad y prefiere subir su precio por encima de `$\theta(p^*)$` para ganar `0`.

Por lo tanto, la guerra de precios empuja el precio hasta el costo marginal `$\theta(p^*) = c$` con al menos dos firmas cobrando `$c$`.

> **La Paradoja de Bertrand:** Bastan **apenas dos empresas** compitiendo simultáneamente en precios sobre un bien homogéneo con costos marginales constantes para que los beneficios de equilibrio colapsen a cero `$\left(\pi_i^* = 0\right)$`, replicando el resultado de competencia perfecta. *(Como verás en el Segundo Taller, esta paradoja desaparece si los productos son diferenciados).*

---

## Comparación Directa: Cournot vs. Bertrand

| Característica | Modelo de Cournot (1838) | Modelo de Bertrand (1883) |
| :--- | :--- | :--- |
| **Variable estratégica** | Cantidades `$(q_i)$` | Precios `$(p_i)$` |
| **Continuidad de pagos** | Continua y cóncava en `$q_i$` (Debreu-Fan-Glicksberg) | Discontinua cuando `$p_i$` cruza al mínimo rival `$\theta(p)$` |
| **Precio de equilibrio `$(n=2)$`** | `$P^* = \frac{a + 2c}{3} > c$` | `$p_1^* = p_2^* = c$` |
| **Beneficios `$(n=2)$`** | Positivos `$\left(\pi_i^* = \frac{(a-c)^2}{9} > 0\right)$` | Cero `$\left(\pi_i^* = 0\right)$` — **Paradoja de Bertrand** |
