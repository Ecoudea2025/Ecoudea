---
title: "Clase 08: Arbitraje de Oferta Final (Modelo de Farber, 1980)"
course: "teoria-de-juegos"
order: 9
classType: "clase"
description: "Análisis completo del juego simultáneo de Arbitraje de Oferta Final (Farber, 1980): probabilidades de elección del árbitro, condiciones de primer orden y equilibrio de Nash bajo incertidumbre normal."
math: true
unit: "Unidad 2: Análisis de la Forma Estratégica"
conceptos: ["Arbitraje de oferta final", "Equilibrio de Nash", "Incertidumbre del árbitro", "Trade-off estratégico"]
---

## El Problema de Negociación Salarial con Árbitro

Cuando una empresa y un sindicato no logran acordar un salario, suelen acudir a un tercero neutral: un árbitro. Existen dos mecanismos principales:
* **Arbitraje convencional:** el árbitro escucha a ambas partes y tiene libertad para imponer cualquier salario intermedio.
* **Arbitraje de oferta final (*Final-Offer Arbitration*):** la empresa `$(f)$` y el grupo de trabajadores `$(g)$` entregan en sobre cerrado sus ofertas salariales simultáneas `$w_f$` y `$w_g$`, y el árbitro **debe elegir íntegramente una de las dos ofertas** (sin poder promediarlas).

Este mecanismo —muy usado en negociaciones laborales y deportivas— fue modelado como un juego en forma estratégica por **Henry Farber (1980)**. Su magia didáctica radica en que enfrenta a cada jugador a un dilema clásico entre **ambición y probabilidad de ganar**.

---

## Estructura del Juego

1. **Jugadores:** `$N = \{f, g\}$` (empresa y trabajadores).
2. **Estrategias:** Cada parte elige simultáneamente un salario no negativo: `$S_f = S_g = \mathbb{R}_+ = [0, \infty)$`, con ofertas `$w_f$` y `$w_g$`.
3. **El acuerdo ideal del árbitro `$(x)$`:** El árbitro tiene en mente un salario justo o ideal `$x$`, pero las partes **no lo observan**. Saben únicamente que `$x$` es una variable aleatoria con función de distribución acumulada `$F(x)$` y densidad `$f(x)$`.
4. **Regla de decisión del árbitro:** El árbitro elige la oferta que quede **más cerca** de `$x$`. Sin pérdida de generalidad, asumiendo `$w_f < w_g$`:
   * Elige `$w_f$` si `$x < \frac{w_f + w_g}{2}$`.
   * Elige `$w_g$` si `$x > \frac{w_f + w_g}{2}$`.
   * Si `$x = \frac{w_f + w_g}{2}$`, lanza una moneda justa (evento de probabilidad cero en distribuciones continuas).

---

## Derivación Paso a Paso del Equilibrio de Nash

### Paso 1: Probabilidades y Salario Esperado
Las creencias de ambas partes sobre la probabilidad de que cada oferta sea elegida son:

$$
\begin{align*}
P\{w_f \text{ elegido}\} &= P\left\{x < \frac{w_f + w_g}{2}\right\} = F\left(\frac{w_f + w_g}{2}\right) \\
P\{w_g \text{ elegido}\} &= 1 - F\left(\frac{w_f + w_g}{2}\right)
\end{align*}
$$

Por tanto, el acuerdo salarial esperado impuesto por el árbitro es:

$$
\begin{align*}
\mathbb{E}[w] = w_f F\left(\frac{w_f + w_g}{2}\right) + w_g \left[1 - F\left(\frac{w_f + w_g}{2}\right)\right]
\end{align*}
$$

La empresa `$f$` busca **minimizar** este salario esperado `$\left(\min_{w_f} \pi_f(w_f, w_g^*)\right)$`, mientras que los trabajadores `$g$` buscan **maximizarlo** `$\left(\max_{w_g} \pi_g(w_f^*, w_g)\right)$`.

### Paso 2: Condición de Primer Orden de la Empresa `$(f)$`
Derivando el salario esperado respecto a `$w_f$` (fijando `$w_g = w_g^*$`) e igualando a cero:

$$
\begin{align*}
\frac{\partial \pi_f}{\partial w_f} = F\left(\frac{w_f^* + w_g^*}{2}\right) + w_f^* \frac{1}{2} f\left(\frac{w_f^* + w_g^*}{2}\right) - w_g^* \frac{1}{2} f\left(\frac{w_f^* + w_g^*}{2}\right) = 0
\end{align*}
$$

Reordenando los términos con `$(w_g^* - w_f^*)$` obtenemos la ecuación `(TJ-8.1)`:

$$
\begin{align*}
(w_g^* - w_f^*) \frac{1}{2} f\left(\frac{w_f^* + w_g^*}{2}\right) = F\left(\frac{w_f^* + w_g^*}{2}\right) \tag{TJ-8.1}
\end{align*}
$$

### Paso 3: Condición de Primer Orden de los Trabajadores `$(g)$`
Derivando respecto a `$w_g$` (fijando `$w_f = w_f^*$`) e igualando a cero:

$$
\begin{align*}
\frac{\partial \pi_g}{\partial w_g} = w_f^* \frac{1}{2} f\left(\frac{w_f^* + w_g^*}{2}\right) + \left[1 - F\left(\frac{w_f^* + w_g^*}{2}\right)\right] - w_g^* \frac{1}{2} f\left(\frac{w_f^* + w_g^*}{2}\right) = 0
\end{align*}
$$

Reordenando obtenemos la ecuación `(TJ-8.2)`:

$$
\begin{align*}
(w_g^* - w_f^*) \frac{1}{2} f\left(\frac{w_f^* + w_g^*}{2}\right) = 1 - F\left(\frac{w_f^* + w_g^*}{2}\right) \tag{TJ-8.2}
\end{align*}
$$

### Paso 4: Igualación y Regla de la Mediana
Como los lados izquierdos de `(TJ-8.1)` y `(TJ-8.2)` son idénticos, sus lados derechos también deben ser iguales:

$$
\begin{align*}
F\left(\frac{w_f^* + w_g^*}{2}\right) = 1 - F\left(\frac{w_f^* + w_g^*}{2}\right) \implies F\left(\frac{w_f^* + w_g^*}{2}\right) = \frac{1}{2} \tag{TJ-8.3}
\end{align*}
$$

Esto demuestra un resultado general notable: **en equilibrio, el promedio de las dos ofertas coincide exactamente con la mediana de la distribución del árbitro**, por lo que cada parte gana con probabilidad `$1/2$`. Además, sustituyendo `(TJ-8.3)` en `(TJ-8.1)` obtenemos la brecha entre ofertas:

$$
\begin{align*}
(w_g^* - w_f^*) \frac{1}{2} f\left(\frac{w_f^* + w_g^*}{2}\right) = \frac{1}{2} \implies w_g^* - w_f^* = \frac{1}{f\left(\frac{w_f^* + w_g^*}{2}\right)}
\end{align*}
$$

---

## Solución Explícita Bajo Distribución Normal `$N(m, \sigma^2)$`

Supongamos que `$x \sim N(m, \sigma^2)$` con densidad:

$$
\begin{align*}
f(x) = \frac{1}{\sqrt{2\pi \sigma^2}} \exp\left(-\frac{(x - m)^2}{2\sigma^2}\right)
\end{align*}
$$

Como la normal es simétrica alrededor de su media `$m$`, su mediana es igual a `$m$`. Por `(3)`, el punto medio de las ofertas es `$\frac{w_f^* + w_g^*}{2} = m$`, y evaluando `$f(m) = \frac{1}{\sqrt{2\pi\sigma^2}}$` la brecha entre ofertas resulta:

$$
\begin{align*}
w_g^* - w_f^* = \frac{1}{f(m)} = \sqrt{2\pi\sigma^2}
\end{align*}
$$

Resolviendo este sistema lineal de dos ecuaciones (`$\frac{w_f^*+w_g^*}{2} = m$` y `$w_g^* - w_f^* = \sqrt{2\pi\sigma^2}$`) llegamos al **Equilibrio de Nash**:

$$
\begin{align*}
w_g^* &= m + \frac{\sqrt{2\pi\sigma^2}}{2} = m + \sqrt{\frac{\pi\sigma^2}{2}} \\
w_f^* &= m - \frac{\sqrt{2\pi\sigma^2}}{2} = m - \sqrt{\frac{\pi\sigma^2}{2}}
\end{align*}
$$

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/arbitraje-oferta-final-light.svg" alt="Curva de densidad normal del acuerdo ideal del árbitro centrada en m, mostrando las ofertas de equilibrio simétricas wf* y wg* separadas por la raíz de 2*pi*sigma^2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/arbitraje-oferta-final-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio de Nash en el Arbitraje de Oferta Final bajo distribución normal N(m, sigma^2).</figcaption>
</figure>

> **Intuición económica:** Cada parte enfrenta un trade-off exacto entre **margen** y **probabilidad**. Pedir un salario más agresivo (más alto para `$g$`, más bajo para `$f$`) mejora el pago si el árbitro lo escoge, pero desplaza el punto medio y reduce la probabilidad de ser elegido. Cuando la incertidumbre sobre el árbitro `$\left(\sigma^2\right)$` es alta, ambos se atreven a hacer ofertas más extremas (`$w_g^* - w_f^*$` crece con `$\sigma$`). Cuando `$\sigma^2 \to 0$`, nadie puede alejarse de `$m$` y ambas ofertas convergen a la media.
