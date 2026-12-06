---
title: "Clase 08: Dualidad del Consumidor, PMG, Roy y Shephard"
course: "microeconomia-i"
order: 8
classType: "clase"
description: "Dualidad del consumidor: utilidad indirecta, Identidad de Roy, Problema de Minimización del Gasto (PMG), demandas hicksianas y Lema de Shephard."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Utilidad indirecta", "Demanda hicksiana", "Función de gasto"]
---

En la Clase 7 resolvimos el problema primal del consumidor (maximizar utilidad sujeto a un presupuesto dado). Sin embargo, todo problema de optimización económica posee una perspectiva dual igualmente informativa: alcanzar una meta de bienestar fijada al menor costo monetario posible (Mas-Colell et al., 1995; Nicholson y Snyder, 2018).

## Función de utilidad indirecta e Identidad de Roy

Al sustituir las demandas marshallianas `$x^*(p, W)$` dentro de la función de utilidad directa `$U(x_1, x_2)$`, se obtiene la **función de utilidad indirecta** `$v(p_1, p_2, W)$`, que indica el máximo nivel de bienestar alcanzable a los precios `$(p_1, p_2)$` y con el ingreso `$W$`:

$$
\begin{align*}
v(p_1, p_2, W) &= U\bigl(x_1^*(p_1, p_2, W),\; x_2^*(p_1, p_2, W)\bigr)
\end{align*}
$$

Para la utilidad Cobb-Douglas `$U = x_1^{\alpha} x_2^{1-\alpha}$` con demandas `$x_1^* = \alpha W / p_1$` y `$x_2^* = (1-\alpha) W / p_2$`, la función de utilidad indirecta es:

$$
\begin{align*}
v(p_1, p_2, W) &= \alpha^{\alpha} (1-\alpha)^{1-\alpha} \frac{W}{p_1^{\alpha} p_2^{1-\alpha}}
\end{align*}
$$

Sus propiedades fundamentales son: es homogénea de grado cero en `$(p, W)$`, estrictamente creciente en `$W$`, no creciente en cada precio `$p_i$`, continua y cuasiconvexa en los precios (Mas-Colell et al., 1995). Además, aplicando el Teorema de la Envolvente al lagrangiano del PMU se deduce la **Identidad de Roy**, que permite recuperar las demandas marshallianas sin resolver sistemas de ecuaciones:

$$
\begin{align*}
x_i^*(p, W) &= -\frac{\partial v(p, W) / \partial p_i}{\partial v(p, W) / \partial W}
\end{align*}
$$

> **Intuición económica:** Un alza marginal en `$p_i$` reduce la utilidad indirecta a tasa `$\partial v / \partial p_i = -\lambda x_i^*$`. Al dividir por la utilidad marginal del ingreso , `$\partial v / \partial W = \lambda$`, se convierte esa pérdida de utilidad en unidades monetarias y luego en unidades físicas del bien `$i$`.

## Problema de Minimización del Gasto (PMG) y demandas hicksianas

El problema dual o **Problema de Minimización del Gasto (PMG)** consiste en elegir `$(x_1, x_2)$` para minimizar el desembolso total necesario para alcanzar al menos el nivel de utilidad objetivo `$\bar{U}$` (Nicholson y Snyder, 2018):

$$
\begin{align*}
\min_{x_1, x_2 \ge 0} \; p_1 x_1 + p_2 x_2 \qquad \text{sujeto a} \qquad U(x_1, x_2) \ge \bar{U}
\end{align*}
$$

Geométricamente, se buscan las rectas **isogasto** más cercanas al origen que toquen la curva de indiferencia `$\bar{U}$`. En una solución interior, la tangencia exige nuevamente `$TMS_{1,2} = p_1/p_2$` junto con `$U(x_1, x_2) = \bar{U}$`. Resolviendo para `$(x_1, x_2)$` se obtienen las **demandas hicksianas** (o compensadas) `$x_i^h(p_1, p_2, \bar{U})$`.

Sustituyendo las demandas hicksianas en la función objetivo se define la **función de gasto mínimo** `$e(p_1, p_2, \bar{U})$`:

$$
\begin{align*}
e(p_1, p_2, \bar{U}) &= p_1 x_1^h(p_1, p_2, \bar{U}) + p_2 x_2^h(p_1, p_2, \bar{U})
\end{align*}
$$

La función `$e(p, \bar{U})$` es homogénea de grado 1 en precios, no decreciente en `$p_i$`, estrictamente creciente en `$\bar{U}$`, continua y **cóncava** en precios (porque el consumidor sustituye los bienes que se encarecen por otros relativamente más baratos, por lo que el gasto crece menos que proporcionalmente) (Varian, 2014).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-08-dualidad-pmu-pmg-light.svg" alt="Dualidad del consumidor: coincidencia geométrica del PMU y el PMG en el óptimo" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-08-dualidad-pmu-pmg-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: dualidad del consumidor: coincidencia geométrica del PMU y el PMG en el óptimo.</figcaption>
</figure>

## Lema de Shephard y las cuatro identidades de dualidad

Aplicando el Teorema de la Envolvente al PMG, la derivada parcial de la función de gasto respecto al precio del bien `$i$` es igual a su demanda hicksiana (**Lema de Shephard**):

$$
\begin{align*}
\frac{\partial e(p, \bar{U})}{\partial p_i} &= x_i^h(p, \bar{U})
\end{align*}
$$

Como `$e(p, \bar{U})$` es cóncava en precios, su segunda derivada cumple `$\frac{\partial^2 e}{\partial p_i^2} = \frac{\partial x_i^h}{\partial p_i} \le 0$`: las demandas compensadas siempre tienen pendiente no positiva respecto a su propio precio.

Finalmente, los dos problemas están ligados por cuatro identidades de dualidad que permiten transitar libremente entre el mundo marshalliano y el hicksiano (Mas-Colell et al., 1995):

1. `$e\bigl(p, v(p, W)\bigr) = W$` (el gasto mínimo para lograr la máxima utilidad que da `$W$` es `$W$` en este caso).
2. `$v\bigl(p, e(p, \bar{U})\bigr) = \bar{U}$` (la máxima utilidad que da el gasto mínimo para `$\bar{U}$` es `$\bar{U}$` en este caso).
3. `$x_i^*(p, W) = x_i^h\bigl(p, v(p, W)\bigr)$`.
4. `$x_i^h(p, \bar{U}) = x_i^*\bigl(p, e(p, \bar{U})\bigr)$`.

> **Error común:** Confundir la Identidad de Roy con el Lema de Shephard. La Identidad de Roy deriva la utilidad indirecta `$v(p, W)$` (con signo negativo y dividiendo por `$\partial v/\partial W$` en este caso) para obtener demandas marshallianas; el Lema de Shephard deriva directamente la función de gasto `$e(p, \bar{U})$` sin cociente ni signo menos para obtener demandas hicksianas.

## Mini-glosario

- **Utilidad indirecta:** Función que indica el máximo nivel de utilidad alcanzable por un consumidor dados los precios de mercado y su ingreso nominal.
- **Demanda hicksiana:** Cantidad demandada que minimiza el gasto requerido para alcanzar un nivel fijo de utilidad ante los precios vigentes.
- **Función de gasto:** Mínimo desembolso monetario necesario para alcanzar un nivel objetivo de utilidad a unos precios dados.

> **Siguiente clase:** En la Clase 9 analizaremos la relación entre demanda e ingreso (curvas de Engel), la agregación de demandas individuales al mercado y el sistema completo de elasticidades.
