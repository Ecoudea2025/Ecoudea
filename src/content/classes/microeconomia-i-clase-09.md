---
title: "Clase 09: Curvas de Engel, Agregación y Elasticidades de la Demanda"
course: "microeconomia-i"
order: 9
classType: "clase"
description: "Estática comparativa: senda de expansión del ingreso, curvas de Engel, bienes normales e inferiores, agregación de demanda y elasticidades."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Bien normal", "Bien inferior", "Agregación de Engel", "Agregación de Cournot", "Curva de Engel"]
---

A partir de las funciones de demanda marshalliana `$x_i^*(p_1, p_2, W)$`, estudiamos ahora cómo responde el consumo individual cuando varían el ingreso o los precios, cómo se suman las demandas de múltiples consumidores heterogéneos y cómo se miden estas respuestas de manera adimensional mediante elasticidades (Varian, 2014; Nicholson y Snyder, 2018).

## Senda de expansión del ingreso y Curvas de Engel

Manteniendo los precios `$(p_1, p_2)$` fijos y variando el ingreso `$W$`, el lugar geométrico de las cestas óptimas en el plano `$(x_1, x_2)$` se denomina **curva de oferta-renta** o senda de expansión del ingreso. Si graficamos directamente la cantidad óptima `$x_1^*(W)$` frente al ingreso `$W$`, obtenemos la **Curva de Engel**.

Según el signo y la magnitud de la respuesta al ingreso, los bienes se clasifican en (Varian, 2014):
- **Bien normal:** Su demanda aumenta cuando sube el ingreso , `$\partial x_1^* / \partial W > 0$`. Dentro de ellos, un **bien necesario** crece menos que proporcionalmente que el ingreso , `$0 < \epsilon_{x_1, W} < 1$`, mientras un **bien de lujo** crece más que proporcionalmente , `$\epsilon_{x_1, W} > 1$`.
- **Bien inferior:** Su demanda disminuye cuando sube el ingreso , `$\partial x_1^* / \partial W < 0$`, porque el consumidor lo sustituye por bienes de mayor calidad.

En preferencias **homotéticas** (como Cobb-Douglas o Leontief), la senda de expansión del ingreso es una línea recta desde el origen y la Curva de Engel es lineal , `$x_1^* = k W$`. En preferencias **cuasilineales**, una vez superado el umbral interior, todo ingreso adicional se destina al bien 2, por lo que la Curva de Engel del bien 1 es completamente vertical , `$\partial x_1^* / \partial W = 0$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-09-engel-y-oferta-renta-light.svg" alt="Senda de expansión del ingreso y perfiles de Curvas de Engel" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-09-engel-y-oferta-renta-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: senda de expansión del ingreso y perfiles de Curvas de Engel.</figcaption>
</figure>

## Curva de oferta-precio, agregación de demanda e inversa

Si ahora mantenemos `$W$` y `$p_2$` fijos y variamos `$p_1$`, la trayectoria de cestas óptimas forma la **curva de oferta-precio**, cuya proyección sobre el plano `$(x_1, p_1)$` es la **curva de demanda**. Un bien es **ordinario** si su demanda cae cuando sube su precio , `$\partial x_1^* / \partial p_1 < 0$`, y es **Giffen** si su demanda sube cuando aumenta su precio , `$\partial x_1^* / \partial p_1 > 0$`.

La **demanda de mercado** `$X_1(p_1, p_2, W_1, \dots, W_n)$` se obtiene mediante la **suma horizontal** de las demandas individuales para cada precio vigente:

$$
\begin{align*}
X_1(p_1) &= \sum_{j=1}^{n} x_{1j}^*(p_1)
\end{align*}
$$

Cuando los consumidores tienen precios de reserva distintos (por ejemplo, `$p_{\max, 1} = 10$` y `$p_{\max, 2} = 6$` en este caso), la demanda agregada presenta **vértices o quiebres** en los precios a los cuales nuevos consumidores entran al mercado (**margen extensivo**), sumándose al ajuste de cantidad de quienes ya compraban (**margen intensivo**). La función inversa de demanda `$p_1(X_1)$` mide la disposición marginal a pagar por la última unidad vendida en el mercado.

## Sistema de elasticidades, gasto total y Curva de Laffer

La **elasticidad-precio de la demanda** mide la variación porcentual de la cantidad demandada ante una variación del 1% en el precio:

$$
\begin{align*}
\epsilon_{x_1, p_1} &= \frac{\partial x_1}{\partial p_1}\frac{p_1}{x_1}
\end{align*}
$$

Su relación directa con el ingreso total del vendedor , `$IT = p_1 x_1$`, es:

$$
\begin{align*}
\frac{\partial IT}{\partial p_1} &= x_1 + p_1 \frac{\partial x_1}{\partial p_1} = x_1 \left(1 + \epsilon_{x_1, p_1}\right) = x_1 \left(1 - |\epsilon_{x_1, p_1}|\right)
\end{align*}
$$

De esta identidad se sigue que en el tramo elástico , `$|\epsilon| > 1$`, subir el precio reduce el ingreso total; en el tramo inelástico , `$|\epsilon| < 1$`, subir el precio aumenta el ingreso total; y el ingreso total alcanza su máximo exactamente cuando `$|\epsilon| = 1$`. De manera análoga, el ingreso marginal cumple `$IMg = p_1(1 + 1/\epsilon)$` (Varian, 2014).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-10-agregacion-demanda-y-elasticidad-light.svg" alt="Agregación horizontal de demandas con vértice y relación elasticidad-ingreso total" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-10-agregacion-demanda-y-elasticidad-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: agregación horizontal de demandas con vértice y relación elasticidad-ingreso total.</figcaption>
</figure>

Finalmente, diferenciando la restricción presupuestaria `$\sum_i p_i x_i^* = W$` respecto a `$W$` y respecto a `$p_j$` se demuestran dos identidades contables universales (Nicholson y Snyder, 2018):
- **Agregación de Engel:** `$\sum_{i} s_i \epsilon_{x_i, W} = 1$`, donde `$s_i = p_i x_i / W$` es la participación en el gasto. No todos los bienes pueden ser inferiores ni todos de lujo simultáneamente.
- **Agregación de Cournot:** `$\sum_{i} s_i \epsilon_{x_i, p_j} = -s_j$`, que vincula las elasticidades precio propias y cruzadas , `$\epsilon_{x_i, p_j}$`.

En el ámbito fiscal, la relación no lineal entre la tasa impositiva y el recaudo (debido a la erosión de la base gravable cuando el bien tiene demanda elástica) da origen a la **Curva de Laffer**: por encima de cierta tarifa tributaria crítica, aumentar el impuesto reduce la recaudación total.

> **Error común:** Confundir la pendiente de la curva de demanda , `$dx/dp$`, con la elasticidad-precio , `$\epsilon$`. En una demanda lineal, la pendiente es constante en toda la recta, pero la elasticidad varía desde `$-\infty$` en el intercepto vertical hasta `$0$` en el intercepto horizontal.

## Mini-glosario

- **Curva de Engel:** Relación gráfica o funcional entre el nivel de ingreso de un consumidor y la cantidad óptima demandada de un bien, manteniendo constantes los precios.
- **Elasticidad:** Medida adimensional de sensibilidad porcentual de una variable dependiente frente a un cambio porcentual de una variable explicativa.
- **Bien normal:** Bien cuya cantidad demandada aumenta cuando se incrementa el ingreso del consumidor.
- **Bien inferior:** Bien cuya cantidad demandada disminuye cuando aumenta el ingreso del consumidor.

> **Siguiente clase:** En la Clase 10 descompondremos el efecto total de un cambio en el precio en efecto sustitución y efecto ingreso mediante los métodos de Slutsky y Hicks, deduciendo la Ecuación de Slutsky y la Ley de la Demanda.
