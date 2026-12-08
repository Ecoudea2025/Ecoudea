---
title: "Clase 04: Caja de Edgeworth, Pareto y Curva de Contrato"
course: "microeconomia-ii"
order: 4
classType: "clase"
description: "Criterio de eficiencia de Pareto, problema del planificador social sin precios y deducción paso a paso de la curva de contrato en Edgeworth."
math: true
interactive: true
unit: "Unidad 1: Equilibrio General"
bloom: [entender, aplicar, analizar]
conceptos: ["Eficiencia de Pareto", "Caja de Edgeworth", "Curva de contrato"]
---

## El criterio de eficiencia de Pareto y la economía de intercambio

> **Conexión previa:** En la [Clase 03](/cursos/microeconomia-ii/microeconomia-ii-03-clase-03-diferenciacion-umg-rms-tts-tmt "Recorderis: Clase 03: Diferenciación Conceptual I (Umg, RMS, TTS y TMT)") distinguimos la `$RMS$` del consumidor de las tasas tecnológicas del productor. Ahora usamos la `$RMS$` en una economía sin producción (economía de dotaciones puras) para encontrar todas las asignaciones donde resulta imposible mejorar a alguien sin perjudicar a otro.

Consideremos dos consumidores (como `$A$` y `$B$`, respectivamente) y dos bienes (como `$X$` y `$Y$`, respectivamente) cuyas cantidades totales fijas en la economía son `$\bar{X} = \omega_x^A + \omega_x^B$` y `$\bar{Y} = \omega_y^A + \omega_y^B$`. Una asignación `$(x_A, y_A, x_B, y_B)$` es **factible** si `$x_A + x_B = \bar{X}$` y `$y_A + y_B = \bar{Y}$`.

Decimos que una asignación factible es **eficiente en el sentido de Pareto** (u óptimo de Pareto) si no existe otra asignación factible que mejore el bienestar de al menos un agente sin empeorar al otro (Varian, 2015). El conjunto de todas las asignaciones eficientes dentro de la Caja de Edgeworth se denomina **curva de contrato**, mientras que el subconjunto de asignaciones eficientes que además mejoran (o al menos no empeoran) a ambos respecto a su dotación inicial `$\boldsymbol{\omega}$` recibe el nombre de **núcleo de la economía**.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/caja-edgeworth-contrato-light.svg" alt="Caja de Edgeworth, curva de contrato y equilibrio walrasiano" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/caja-edgeworth-contrato-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Caja de Edgeworth, curva de contrato y equilibrio walrasiano.</figcaption>
</figure>
> **Intuición económica:** Imagina que `$A$` valora mucho `$X$` `$(RMS_A = 4)$` y `$B$` valora poco `$X$` `$(RMS_B = 1)$`. Si `$B$` le entrega una unidad de `$X$` a `$A$` a cambio de dos unidades de `$Y$`, ambos quedan estrictamente mejor: `$A$` estaba dispuesto a pagar hasta cuatro unidades de `$Y$` y solo pagó dos; `$B$` exigía al menos una unidad de `$Y$` y recibió dos. Mientras `$RMS_A \neq RMS_B$`, siempre hay espacio para intercambios mutuamente beneficiosos.

## El problema del planificador social y el Lagrangiano

Para encontrar la curva de contrato sin utilizar precios, planteamos el problema de un planificador benevolente que maximiza la utilidad de `$A$` fijando la utilidad de `$B$` en un nivel arbitrario `$\bar{U}_B$` y respetando las restricciones de recursos totales. Supongamos utilidades Cobb-Douglas: `$U_A(x_A, y_A) = x_A^\alpha y_A^{1-\alpha}$` y `$U_B(x_B, y_B) = x_B^\beta y_B^{1-\beta}$`, con `$\alpha, \beta \in (0, 1)$`.

Escribimos las restricciones usando `$x_B = \bar{X} - x_A$` y `$y_B = \bar{Y} - y_A$`, y formamos el Lagrangiano con multiplicador `$\lambda$`:

$$
\begin{aligned}
\mathcal{L}(x_A, y_A, \lambda) = x_A^\alpha y_A^{1-\alpha} + \lambda \left[ (\bar{X} - x_A)^\beta (\bar{Y} - y_A)^{1-\beta} - \bar{U}_B \right]
\end{aligned}
$$

Tomamos las derivadas parciales respecto a `$x_A$` y `$y_A$` e igualamos a cero:

$$
\begin{aligned}
\frac{\partial \mathcal{L}}{\partial x_A} &= \alpha x_A^{\alpha-1} y_A^{1-\alpha} - \lambda \beta (\bar{X} - x_A)^{\beta-1} (\bar{Y} - y_A)^{1-\beta} = 0 \\
\frac{\partial \mathcal{L}}{\partial y_A} &= (1-\alpha) x_A^\alpha y_A^{-\alpha} - \lambda (1-\beta) (\bar{X} - x_A)^\beta (\bar{Y} - y_A)^{-\beta} = 0
\end{aligned}
$$

Despejando el término con `$\lambda$` en ambas ecuaciones y dividiendo la primera entre la segunda, cancelamos `$\lambda$` y obtenemos la condición fundamental de tangencia de Pareto:

$$
\begin{aligned}
\frac{\alpha}{1-\alpha} \frac{y_A}{x_A} &= \frac{\beta}{1-\beta} \frac{\bar{Y} - y_A}{\bar{X} - x_A} \\
RMS_{x,y}^A &= RMS_{x,y}^B
\end{aligned}
$$

## Deducción explícita de la curva de contrato `$y_A(x_A)$`

Para graficar la curva de contrato dentro de la caja, despejamos `$y_A$` en función de `$x_A$`. Multiplicamos en cruz:

$$
\begin{aligned}
\alpha (1-\beta) y_A (\bar{X} - x_A) &= (1-\alpha)\beta x_A (\bar{Y} - y_A) \\
\alpha (1-\beta) y_A (\bar{X} - x_A) + (1-\alpha)\beta x_A y_A &= (1-\alpha)\beta \bar{Y} x_A \\
y_A(x_A) &= \frac{(1-\alpha)\beta \bar{Y} x_A}{\alpha(1-\beta)(\bar{X} - x_A) + (1-\alpha)\beta x_A}
\end{aligned}
$$

Observa qué ocurre en un caso particular muy útil: si `$\alpha = \beta$`, entonces `$(1-\alpha)\beta = \alpha(1-\beta)$` y ambos factores se cancelan, simplificando la curva de contrato a la diagonal recta `$y_A = (\bar{Y} / \bar{X}) x_A$`. Cuando `$\alpha > \beta$` (el agente `$A$` prefiere relativamente más `$X$` que `$B$`, respectivamente), la curva de contrato se arquea por debajo de la diagonal hacia la esquina inferior derecha.

## Laboratorio interactivo: mueve dotaciones y preferencias en Edgeworth

> **Espacio para gráfica 1:** Utiliza el siguiente laboratorio interactivo para variar `$\alpha$`, `$\beta$` y la dotación inicial `$\omega$` y observar cómo se curva la frontera de Pareto y se desplaza el equilibrio.

<eco-lab model="micro2-edgeworth-walras" layout="3"></eco-lab>

## Casos especiales sin tangencia interior: Leontief y sustitutos

> **Advertencia metodológica:** Nunca apliques mecánicamente `$RMS_A = RMS_B$` sin verificar primero si las preferencias son diferenciables y estrictamente convexas.

1. **Bienes complementarios perfectos (Leontief):** Si `$U_A = \min\{x_A, y_A\}$` y `$U_B = \min\{x_B, y_B\}$`, las curvas de indiferencia tienen vértices en `$90^\circ$`. Si `$\bar{X} \neq \bar{Y}$` (por ejemplo `$\bar{X} = 10, \bar{Y} = 8$`, respectivamente), los vértices de `$A$` `$(y_A = x_A)$` y los vértices de `$B$` `$(\bar{Y} - y_A = \bar{X} - x_A \implies y_A = x_A - 2)$` no coinciden en una línea sino que delimitan una **banda gruesa** de asignaciones eficientes en Pareto donde sobra del bien abundante.
2. **Sustitutos perfectos:** Si `$U_A = 2x_A + y_A$` `$(RMS_A = 2)$` y `$U_B = x_B + y_B$` `$(RMS_B = 1)$`, las `$RMS$` son constantes y distintas. Nunca se igualan en el interior; la curva de contrato recorre los bordes de la Caja de Edgeworth (dando todo `$X$` posible a `$A$` o todo `$Y$` a `$B$` antes de ceder el otro bien).

## Ejemplo numérico paso a paso

Sean `$\bar{X} = 10$`, `$\bar{Y} = 10$`, `$U_A = x_A^{0.5} y_A^{0.5}$` y `$U_B = x_B^{0.25} y_B^{0.75}$`. Aquí `$\alpha = 0.5$` y `$\beta = 0.25$`. Sustituyendo en la fórmula general:

$$
\begin{aligned}
y_A(x_A) &= \frac{(0.5)(0.25)(10) x_A}{(0.5)(0.75)(10 - x_A) + (0.5)(0.25) x_A} \\
&= \frac{1.25 x_A}{3.75 - 0.375 x_A + 0.125 x_A} = \frac{1.25 x_A}{3.75 - 0.25 x_A} = \frac{5 x_A}{15 - x_A}
\end{aligned}
$$

Si `$x_A = 5$`, entonces `$y_A = 25 / 10 = 2.5$`, y `$B$` recibe `$(x_B, y_B) = (5, 7.5)$`. Verificamos las `$RMS$` en ese punto: `$RMS_A = 2.5 / 5 = 0.5$`, y `$RMS_B = \frac{1}{3} \cdot \frac{7.5}{5} = 0.5$`. La tangencia es exacta.

> **Siguiente paso:** En la [Clase 05](/cursos/microeconomia-ii/microeconomia-ii-05-clase-05-walras-existencia-bienestar "Recorderis: Clase 05: Equilibrio Walrasiano, Ley de Walras y Teoremas") introduciremos un vector de precios `$(P_x, P_y)$` para que `$A$` y `$B$` alcancen la curva de contrato de manera descentralizada mediante el equilibrio general walrasiano.

## Mini-glosario

**Equilibrio:** Asignación compatible donde ningún agente desea alterar su cesta dada la restricción presupuestaria o de recursos.

**Lagrangiano:** Función auxiliar que transforma un problema de optimización restringida en condiciones de primer orden sin restricciones.

**Multiplicador:** Variable auxiliar `$\lambda$` que mide la variación marginal de la función objetivo al relajar en una unidad la restricción.

**Utilidad:** Índice ordinal que ordena las cestas de consumo según las preferencias del agente.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
