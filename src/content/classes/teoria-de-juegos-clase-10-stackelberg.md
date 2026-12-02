---
title: "Clase 10: Aplicación del ENPS: El Modelo de Oligopolio de Stackelberg (1934)"
course: "teoria-de-juegos"
order: 11
classType: "clase"
description: "Formalización dinámica en dos etapas del duopolio de Stackelberg (1934), resolución paso a paso mediante inducción hacia atrás para hallar el ENPS y comparación analítica y gráfica con Cournot."
math: true
unit: "Unidad 3: Refinamientos del Equilibrio de Nash"
conceptos: ["Modelo de Stackelberg", "Ventaja del primer movedor", "ENPS", "Función de reacción"]
---

## Asimetría Temporal en la Competencia Industrial

En el modelo de Cournot (Clase 07), las dos empresas elegían sus cantidades simultáneamente. Pero en muchas industrias reales existe una empresa dominante o pionera (**líder**) que compromete primero su capacidad instalada, y una o varias empresas (**seguidoras**) que observan esa decisión y ajustan su producción después.

**Heinrich von Stackelberg (1934)** modeló esta asimetría como un juego dinámico en **dos escenarios**:
1. **Escenario 1:** La **Firma 1 (líder)** elige su nivel de producción `$q_1 \in \mathbb{R}_+$`.
2. **Escenario 2:** La **Firma 2 (seguidora)** observa `$q_1$` perfectamente y elige su producción `$q_2 \in \mathbb{R}_+$`.

### Supuestos y Forma Estratégica
* **Costos marginales constantes e idénticos:** `$C_i(q_i) = c q_i$` con `$c > 0$` para `$i = 1, 2$`.
* **Demanda inversa lineal:** `$P(Q) = M - dQ$` con `$M, d > 0$` y `$Q = q_1 + q_2$` `$(M > c)$`.
* **Espacio de estrategias de la líder:** `$S_1 = \mathbb{R}_+$`.
* **Espacio de estrategias de la seguidora:** ¡Atención! Como la Firma 2 mueve *después* de observar cualquier `$q_1 \in \mathbb{R}_+$`, una estrategia suya no es un número, sino una **función** que prescribe qué hará ante cada posible cantidad de la líder:

$$
\begin{align*}
S_2 = \left\{ s_2 : \mathbb{R}_+ \longrightarrow \mathbb{R}_+, \; q_2 = s_2(q_1) \right\}
\end{align*}
$$

* **Beneficios:**

$$
\begin{align*}
\pi_1(s_1, s_2) &= \left\{ M - d\left(s_1 + s_2(s_1)\right) - c \right\} s_1 \\
\pi_2(s_1, s_2) &= \left\{ M - d\left(s_1 + s_2(s_1)\right) - c \right\} s_2(s_1)
\end{align*}
$$

---

## Resolución Paso a Paso del ENPS por Inducción hacia Atrás

Como este es un juego de información perfecta en dos etapas, cada posible cantidad `$q_1 \in S_1$` elegida por la líder induce un **subjuego propio** para la seguidora. Para descartar amenazas no creíbles (como que la Firma 2 amenace con inundar el mercado si la líder produce mucho), resolvemos de atrás hacia adelante.

### Paso 1: Problema de la Seguidora (Segundo Escenario)
Para **todo** `$q_1 \in S_1$`, la Firma 2 resuelve:

$$
\begin{align*}
\max_{q_2 \in \mathbb{R}_+} \pi_2(q_1, q_2) = \max_{q_2 \in \mathbb{R}_+} \left\{ [M - d(q_1 + q_2)]q_2 - c q_2 \right\}
\end{align*}
$$

Expandiendo la función objetivo:

$$
\begin{align*}
\max_{q_2 \in \mathbb{R}_+} \left\{ M q_2 - d q_1 q_2 - d q_2^2 - c q_2 \right\}
\end{align*}
$$

Tomando la Condición de Primer Orden (C.P.O.) para una solución interior `$\tilde{q}_2 > 0$`:

$$
\begin{align*}
\frac{d \pi_2(q_1, \tilde{q}_2)}{d q_2} = 0 \implies M - d q_1 - 2d \tilde{q}_2 - c = 0
\end{align*}
$$

Despejando `$\tilde{q}_2$` obtenemos la **única estrategia creíble** `$\tilde{s}_2(\cdot)$` que puede formar parte de un Equilibrio Perfecto en Subjuegos:

$$
\begin{align*}
\tilde{q}_2 = \tilde{s}_2(q_1) = \frac{M - c - d q_1}{2d}
\end{align*}
$$

> **Observación clave:** Algebraicamente, `$\tilde{s}_2(q_1)$` coincide con la función de reacción de Cournot con decisiones simultáneas. Sin embargo, su significado estratégico es distinto: aquí es un **plan contingente observado** que la líder puede explotar anticipadamente.

### Paso 2: Problema de la Líder (Primer Escenario)
La Firma 1 anticipa con exactitud cuál será la reacción óptima `$\tilde{s}_2(q_1)$` de la Firma 2 ante cada `$q_1$` que ella elija. Sustituyendo `$\tilde{s}_2(q_1)$` en su función de beneficios:

$$
\begin{align*}
\max_{q_1 \in \mathbb{R}_+} \pi_1\left(q_1, \tilde{s}_2(q_1)\right) = \max_{q_1 \in \mathbb{R}_+} \left\{ \left[ M - d\left(q_1 + \frac{M - c - d q_1}{2d}\right) \right] q_1 - c q_1 \right\}
\end{align*}
$$

Simplificando dentro del corchete:

$$
\begin{align*}
\pi_1\left(q_1, \tilde{s}_2(q_1)\right) = \left[ \frac{M - c - d q_1}{2} \right] q_1 = \frac{M - c}{2} q_1 - \frac{d}{2} q_1^2
\end{align*}
$$

Tomando la C.P.O. respecto a `$q_1$`:

$$
\begin{align*}
\frac{d \pi_1}{d q_1} = \frac{M - c}{2} - d \tilde{q}_1 = 0 \implies \tilde{q}_1 = \frac{M - c}{2d}
\end{align*}
$$

Finalmente, sustituyendo `$\tilde{q}_1$` en la función de reacción `$\tilde{s}_2(\cdot)$` hallamos la producción de equilibrio de la seguidora:

$$
\begin{align*}
\tilde{q}_2 = \tilde{s}_2(\tilde{q}_1) = \frac{M - c - d\left(\frac{M - c}{2d}\right)}{2d} = \frac{M - c}{4d}
\end{align*}
$$

---

## Stackelberg vs. Cournot: La Ventaja de Mover Primero

Comparemos directamente el ENPS de Stackelberg `$\left(\tilde{q}_1, \tilde{q}_2\right)$` con el Equilibrio de Cournot simultáneo `$\left(q_1^{*C}, q_2^{*C}\right)$` donde `$q_1^{*C} = q_2^{*C} = \frac{M-c}{3d}$`:

| Indicador | Cournot (Simultáneo) | Stackelberg (Secuencial) | Comparación |
| :--- | :--- | :--- | :--- |
| **Producción Firma 1 (Líder)** | `$\frac{M-c}{3d}$` | `$\frac{M-c}{2d}$` | `$\tilde{q}_1 > q_1^{*C}$` |
| **Producción Firma 2 (Seguidora)** | `$\frac{M-c}{3d}$` | `$\frac{M-c}{4d}$` | `$\tilde{q}_2 < q_2^{*C}$` |
| **Producción Agregada `$(Q)$`** | `$\frac{2(M-c)}{3d}$` | `$\frac{3(M-c)}{4d}$` | `$Q^{\text{Stack}} > Q^{\text{Cournot}}$` |
| **Precio de Mercado `$(P)$`** | `$\frac{M + 2c}{3}$` | `$\frac{M + 3c}{4}$` | `$P^{\text{Stack}} < P^{\text{Cournot}}$` |

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/stackelberg-vs-cournot-light.svg" alt="Plano (q1, q2) mostrando la función de reacción de la seguidora s2(q1), la curva de isobeneficio de la líder tangente en el equilibrio de Stackelberg ((M-c)/2d, (M-c)/4d) y el punto de Cournot en ((M-c)/3d, (M-c)/3d)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/stackelberg-vs-cournot-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio de Stackelberg como punto de tangencia entre la curva de reacción de la seguidora y la isobeneficio más alta alcanzable por la líder.</figcaption>
</figure>

> **Intuición económica:** Al comprometerse de forma creíble e irreversible con una producción mayor `$\left(\frac{M-c}{2d}\right)$`, la líder obliga racionalmente a la seguidora a contraer su producción a `$\frac{M-c}{4d}$`. En competencia en cantidades (sustitutos estratégicos), **mover primero otorga una ventaja estratégica clara** a la líder y, además, aumenta el excedente total del consumidor al bajar el precio respecto a Cournot.
