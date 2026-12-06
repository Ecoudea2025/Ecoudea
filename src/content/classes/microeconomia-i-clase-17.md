---
title: "Clase 17: Maximización del Beneficio, Hotelling y Demanda de Factores"
course: "microeconomia-i"
order: 18
classType: "clase"
description: "Maximización del beneficio a corto y largo plazo, rectas isobeneficio, Lema de Hotelling, Excedente del Productor y descomposición de la demanda de factores."
unit: "Unidad 3: Teoría del Productor"
math: true
conceptos: ["Isobeneficio", "Lema de Hotelling", "Excedente del productor"]
---

Mientras la minimización de costos resuelve cómo producir eficientemente una cantidad dada `$q$`, la **maximización del beneficio** determina qué cantidad `$q^*$` y qué nivel de factores `$(L^*, K^*)$` maximizan las ganancias netas de la empresa dado el precio del producto `$p$` (Varian, 2014).

## Maximización del beneficio en insumos: CPO, CSO e isobeneficio

Para una empresa competitiva tomadora de precios `$(p, w, r)$`, el beneficio económico es la diferencia entre ingresos totales y costos económicos totales:

$$
\begin{align*}
\max_{L, K \ge 0} \; \Pi(L, K) &= p f(K, L) - w L - r K
\end{align*}
$$

Las condiciones de primer orden (CPO) interiores igualan el **valor del producto marginal** de cada insumo con su precio de mercado:

$$
\begin{align*}
\frac{\partial \Pi}{\partial L} &= p \cdot PMg_L - w = 0 \implies p \cdot PMg_L = w \\
\frac{\partial \Pi}{\partial K} &= p \cdot PMg_K - r = 0 \implies p \cdot PMg_K = r
\end{align*}
$$

Las condiciones suficientes de segundo orden (CSO) requieren concavidad estricta de la función de producción: `$f_{LL} < 0$`, `$f_{KK} < 0$` y `$f_{KK} f_{LL} - f_{KL}^2 > 0$` (Nicholson y Snyder, 2018). Con rendimientos constantes a escala , `$f_{KK} f_{LL} - f_{KL}^2 = 0$`, el beneficio máximo en competencia es cero y el tamaño óptimo de una empresa individual queda indeterminado.

En el **corto plazo** , `$K = \bar{K}$`, podemos visualizar la elección trazando **rectas isobeneficio** en el plano `$(L, q)$`:

$$
\begin{align*}
q &= \frac{\Pi + r \bar{K}}{p} + \frac{w}{p} L
\end{align*}
$$

La empresa busca la recta isobeneficio con mayor intercepto vertical posible que toque la frontera de producción `$q = f(\bar{K}, L)$`, alcanzando la tangencia donde `$PMg_L = w/p$` (Varian, 2014).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-21-maximizacion-beneficio-cp-light.svg" alt="Maximización del beneficio a corto plazo mediante rectas isobeneficio" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-21-maximizacion-beneficio-cp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: maximización del beneficio a corto plazo mediante rectas isobeneficio.</figcaption>
</figure>

## Demandas no condicionadas, Lema de Hotelling y Excedente del Productor

Resolviendo las CPO de maximización del beneficio se obtienen las **demandas no condicionadas (o marshallianas) de factores** `$L(p, w, r)$` y `$K(p, w, r)$`, y la oferta óptima `$q(p, w, r)$`. Al sustituirlas en `$\Pi$` se define la **función de beneficios** `$\Pi(p, w, r)$`, la cual es homogénea de grado 1 en `$(p, w, r)$`, no decreciente en `$p$`, no creciente en `$(w, r)$` y **convexa** en todos los precios (Mas-Colell et al., 1995).

Aplicando el Teorema de la Envolvente a `$\Pi(p, w, r)$` se obtiene el **Lema de Hotelling**:

$$
\begin{align*}
\frac{\partial \Pi(p, w, r)}{\partial p} &= q(p, w, r), \qquad \frac{\partial \Pi(p, w, r)}{\partial w} = -L(p, w, r), \qquad \frac{\partial \Pi(p, w, r)}{\partial r} = -K(p, w, r)
\end{align*}
$$

De la convexidad de `$\Pi$` (siendo `$\partial^2 \Pi / \partial p^2 \ge 0$`, `$\partial^2 \Pi / \partial w^2 \ge 0$` en este caso) se demuestra sin supuestos adicionales que la curva de oferta de la empresa tiene pendiente no negativa , `$\partial q / \partial p \ge 0$`, y que las demandas no condicionadas de factores tienen pendiente no positiva , `$\partial L / \partial w \le 0$`: **no existe paradoja de Giffen para factores** en la teoría de la firma.

En el corto plazo, el **Excedente del Productor , `$EP$`,** mide la ganancia por encima de los costos variables de operación:

$$
\begin{align*}
EP &= p q - CV(q) = \Pi + CF
\end{align*}
$$

## Descomposición de demanda de factores y regla de elasticidad

Cuando cae el salario `$w$`, la demanda total de trabajo `$L(p, w, r)$` aumenta por dos canales (Nicholson y Snyder, 2018):
1. **Efecto sustitución técnico , `$\partial L^c / \partial w \le 0$`:** Al nivel de producción inicial `$q_0$`, la empresa sustituye capital por trabajo más barato.
2. **Efecto producción o escala , `$\frac{\partial L^c}{\partial q}\frac{\partial q}{\partial w}$`:** La caída de `$w$` reduce el costo marginal, lo que induce a la empresa a expandir su nivel de producción , `$q_1 > q_0$`, elevando adicionalmente la contratación de factores normales.

$$
\begin{align*}
\frac{\partial L(p, w, r)}{\partial w} &= \left.\frac{\partial L^c}{\partial w}\right|_{q_0} + \frac{\partial L^c}{\partial q}\frac{\partial q}{\partial w} \le 0
\end{align*}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-22-descomposicion-demanda-factor-light.svg" alt="Efecto sustitución técnico y efecto producción en la demanda de factores" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-22-descomposicion-demanda-factor-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: efecto sustitución técnico y efecto producción en la demanda de factores.</figcaption>
</figure>

Finalmente, si la empresa enfrenta una curva de demanda con pendiente negativa (poder de mercado), maximizar `$p(q)q - C(q)$` exige igualar el ingreso marginal con el costo marginal , `$IMg = CMg$`, conduciendo a la **regla del inverso de la elasticidad** (índice de Lerner):

$$
\begin{align*}
\frac{p - CMg}{p} &= -\frac{1}{\epsilon_{q, p}}
\end{align*}
$$

En competencia perfecta, la empresa enfrenta una demanda infinitamente elástica , `$\epsilon_{q,p} \to -\infty$`, por lo que el margen se anula y resulta `$p = CMg$`.

> **Error común:** Confundir el beneficio económico , `$\Pi = pq - CV - CF$`, con el Excedente del Productor , `$EP = pq - CV$`. El excedente del productor supera al beneficio económico exactamente en la cuantía del costo fijo , `$EP = \Pi + CF$`; solo en el largo plazo, cuando `$CF = 0$`, ambos conceptos coinciden numéricamente.

## Mini-glosario

- **Isobeneficio:** Recta en el espacio insumo-producto que agrupa todas las combinaciones de factor y producción que generan un mismo nivel de ganancia.
- **Lema de Hotelling:** Resultado dual según el cual las derivadas de la función de beneficios respecto a los precios del producto y de los factores recuperan la oferta óptima y las demandas de insumos con signo negativo.
- **Excedente del productor:** Diferencia entre el ingreso total de la empresa y sus costos variables totales (equivalente al área entre el precio y la curva de oferta).

> **Siguiente clase:** Antes de iniciar la Unidad 4 (Clase 18), resolveremos en la Práctica 02 una selección integral de ejercicios de producción, costos y maximización de beneficios.
