---
title: "Clase 07: Elección Óptima del Consumidor y Demandas Marshallianas"
course: "microeconomia-i"
order: 7
classType: "clase"
description: "Resolución del Problema de Maximización de la Utilidad (PMU): tangencia, multiplicador de Lagrange, soluciones de esquina, vértices y demandas."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Demanda marshalliana", "Solución de esquina", "Lagrangiano"]
---

El **Problema de Maximización de la Utilidad (PMU)** formaliza la decisión del consumidor racional: elegir la cesta `$(x_1, x_2) \in \mathbb{R}_+^2$` que maximiza `$U(x_1, x_2)$` sin exceder el presupuesto disponible `$W$` (Varian, 2014):

$$
\begin{align*}
\max_{x_1, x_2 \ge 0} \; U(x_1, x_2) \qquad \text{sujeto a} \qquad p_1 x_1 + p_2 x_2 = W
\end{align*}
$$

Por el Teorema de Weierstrass, si `$U$` es continua y los precios son estrictamente positivos, el conjunto presupuestario es compacto y siempre existe al menos una cesta óptima `$(x_1^*, x_2^*)$`.

## Soluciones interiores: tangencia y método de Lagrange

Cuando la cesta óptima consume cantidades positivas de ambos bienes , `$x_1^* > 0, x_2^* > 0$`, y la función de utilidad es diferenciable y estrictamente cuasicóncava, la curva de indiferencia más alta alcanzable es **tangente** a la recta presupuestaria. Formulando el lagrangiano:

$$
\begin{align*}
\mathcal{L}(x_1, x_2, \lambda) &= U(x_1, x_2) + \lambda (W - p_1 x_1 - p_2 x_2)
\end{align*}
$$

Las condiciones de primer orden son:

$$
\begin{align*}
\frac{\partial \mathcal{L}}{\partial x_1} &= UMg_1 - \lambda p_1 = 0 \implies \frac{UMg_1}{p_1} = \lambda \\
\frac{\partial \mathcal{L}}{\partial x_2} &= UMg_2 - \lambda p_2 = 0 \implies \frac{UMg_2}{p_2} = \lambda \\
\frac{\partial \mathcal{L}}{\partial \lambda} &= W - p_1 x_1 - p_2 x_2 = 0
\end{align*}
$$

Dividiendo la primera ecuación por la segunda se obtiene la regla de oro de la elección interior:

$$
\begin{align*}
TMS_{1,2} &= \frac{UMg_1}{UMg_2} = \frac{p_1}{p_2}
\end{align*}
$$

> **Intuición económica:** La condición `$\frac{UMg_1}{p_1} = \frac{UMg_2}{p_2} = \lambda$` establece que el último peso gastado en el bien 1 debe rendir exactamente la misma utilidad adicional que el último peso gastado en el bien 2. Si el primer cociente fuera mayor, el consumidor podría aumentar su utilidad transfiriendo gasto del bien 2 hacia el bien 1 sin gastar un peso extra. El multiplicador `$\lambda$` mide precisamente la utilidad marginal del ingreso.

## Soluciones de esquina y vértices

La condición de tangencia `$TMS = p_1/p_2$` no es universal: falla cuando las preferencias no son estrictamente convexas (sustitutos perfectos), cuando la curva de indiferencia corta los ejes con pendiente moderada (preferencias cuasilineales con ingreso bajo) o cuando la utilidad tiene vértices (Leontief) (Nicholson y Snyder, 2018).

1. **Soluciones de esquina:** Si en un punto de los ejes se verifica `$TMS_{1,2} > p_1/p_2$` para todo `$x_1$`, el consumidor valora el bien 1 por encima de su costo relativo en el mercado, por lo que gasta todo su presupuesto en el bien 1 , `$x_1^* = W/p_1, x_2^* = 0$`. En sustitutos perfectos `$U = a x_1 + b x_2$`:
   - Si `$a/b > p_1/p_2$`, elige `$(W/p_1, 0)$`.
   - Si `$a/b < p_1/p_2$`, elige `$(0, W/p_2)$`.
   - Si `$a/b = p_1/p_2$`, toda la recta presupuestaria es óptima.
2. **Vértices (Leontief):** Para `$U = \min\{a x_1, b x_2\}$`, el consumidor nunca desperdicia unidades en proporciones inútiles, por lo que sitúa su elección sobre la bisectriz `$a x_1 = b x_2$`. Sustituyendo `$x_2 = (a/b) x_1$` en la recta presupuestaria `$p_1 x_1 + p_2 x_2 = W$` resulta:

$$
\begin{align*}
x_1^*(p, W) &= \frac{b W}{b p_1 + a p_2}, \qquad x_2^*(p, W) = \frac{a W}{b p_1 + a p_2}
\end{align*}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-07-eleccion-optima-casos-light.svg" alt="Tipologías de elección óptima del consumidor: interior, esquina y vértice" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-07-eleccion-optima-casos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: tipologías de elección óptima del consumidor: interior, esquina y vértice.</figcaption>
</figure>

## Derivación explícita de las demandas marshallianas (caso Cobb-Douglas)

Al resolver el PMU dejando los precios `$(p_1, p_2)$` y el ingreso `$W$` como parámetros simbólicos, se obtienen las **funciones de demanda marshalliana** (u ordinaria) `$x_1^*(p_1, p_2, W)$` y `$x_2^*(p_1, p_2, W)$`. Para `$U(x_1, x_2) = x_1^{\alpha} x_2^{\beta}$`:

1. Igualamos la `$TMS$` al precio relativo:
   $$
   \begin{align*}
   \frac{\alpha x_2}{\beta x_1} &= \frac{p_1}{p_2} \implies p_2 x_2 = \frac{\beta}{\alpha} p_1 x_1
   \end{align*}
   $$

2. Sustituimos en la restricción presupuestaria `$p_1 x_1 + p_2 x_2 = W$`:
   $$
   \begin{align*}
   p_1 x_1 + \frac{\beta}{\alpha} p_1 x_1 &= W \implies p_1 x_1 \left(\frac{\alpha + \beta}{\alpha}\right) = W
   \end{align*}
   $$

3. Despejamos `$x_1^*$` y `$x_2^*$`:
   $$
   \begin{align*}
   x_1^*(p_1, p_2, W) &= \frac{\alpha}{\alpha + \beta}\frac{W}{p_1}, \qquad x_2^*(p_1, p_2, W) = \frac{\beta}{\alpha + \beta}\frac{W}{p_2}
   \end{align*}
   $$

Obsérvese que en las preferencias Cobb-Douglas el gasto en cada bien es una fracción constante del ingreso total (siendo `$\frac{\alpha}{\alpha+\beta}$` y `$\frac{\beta}{\alpha+\beta}$` en este caso), y ambas demandas son homogéneas de grado cero en `$(p_1, p_2, W)$`.

> **Error común:** Aplicar ciegamente la condición `$TMS = p_1/p_2$` sin verificar que `$x_1^* \ge 0$` y `$x_2^* \ge 0$`. Con preferencias cuasilineales `$U = 2\sqrt{x_1} + x_2$`, la tangencia arroja `$x_1^* = (p_2/p_1)^2$`; si `$W$` es menor que `$p_1 x_1^*$`, el despeje da `$x_2^* < 0$`, indicando que el verdadero óptimo es una solución de esquina `$(W/p_1, 0)$`.

## Mini-glosario

- **Demanda marshalliana:** Función que expresa la cantidad óptima consumida de cada bien en función de los precios de mercado y el ingreso monetario nominal.
- **Solución de esquina:** Óptimo del consumidor en el cual al menos uno de los bienes se consume en cantidad nula porque su valoración marginal relativa no supera su precio relativo.
- **Lagrangiano:** Herramienta analítica empleada para transformar la restricción presupuestaria en un término aditivo y deducir las condiciones de tangencia interior.

> **Siguiente clase:** En la Clase 8 abordaremos el enfoque dual del consumidor: el Problema de Minimización del Gasto (PMG), las demandas hicksianas, la función de utilidad indirecta, la Identidad de Roy y el Lema de Shephard.
