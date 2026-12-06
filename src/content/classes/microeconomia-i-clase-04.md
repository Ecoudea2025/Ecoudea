---
title: "Clase 04: Restricciones No Lineales, Impuestos, Subsidios y Tarifas"
course: "microeconomia-i"
order: 4
classType: "clase"
description: "Análisis de restricciones presupuestarias quebradas y no lineales: impuestos, subsidios, racionamiento, cupones de alimentos y tarifas por bloques."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Racionamiento", "Subsidio en especie", "Impuesto específico"]
---

En las economías reales, los consumidores no siempre enfrentan un único precio lineal por cada unidad adquirida. La intervención estatal mediante impuestos, transferencias condicionadas o racionamiento, así como las estrategias comerciales de descuentos por volumen y tarifas escalonadas en servicios públicos, quiebran la linealidad de la recta presupuestaria (Varian, 2014).

## Impuestos y subsidios sobre precios y rentas

Las políticas fiscales alteran el conjunto presupuestario por dos vías principales: modificando el ingreso disponible o modificando el precio efectivo de un bien.

1. **Impuesto sobre la cantidad (específico) `$t > 0$`:** Obliga al consumidor a pagar `$t$` unidades monetarias por cada unidad de `$x_1$`. El precio efectivo sube a `$p_1 + t$`, rotando la recta presupuestaria hacia adentro con pendiente `$-(p_1 + t)/p_2$`.
2. **Impuesto sobre el valor (*ad valorem*, como el IVA) `$\tau \in (0, 1)$`:** Grava un porcentaje del precio, elevando el costo por unidad a `$(1 + \tau)p_1$`. La nueva recta es `$(1 + \tau)p_1 x_1 + p_2 x_2 = W$`.
3. **Impuesto de suma fija `$T > 0$`:** Retira un monto fijo independientemente del consumo, desplazando la recta paralelamente hacia adentro a `$p_1 x_1 + p_2 x_2 = W - T$`.
4. **Subsidios:** Operan con signo inverso. Un subsidio por unidad `$s$` reduce el precio efectivo a `$p_1 - s$` (rotación hacia afuera), mientras una transferencia monetaria fija aumenta el ingreso a `$W + S$` (desplazamiento paralelo hacia afuera).

> **Intuición económica:** A diferencia de un impuesto específico o *ad valorem*, un impuesto de suma fija no distorsiona el precio relativo entre los bienes , `$p_1/p_2$`, razón por la cual constituye la referencia de eficiencia en la teoría de la imposición óptima.

## Racionamiento y subsidios en especie (cupones)

Cuando el Estado impone una cuota máxima de consumo `$\bar{x}_1$` (racionamiento), ninguna cesta con `$x_1 > \bar{x}_1$` es factible aunque el consumidor tenga dinero suficiente. Geométricamente, el conjunto presupuestario sufre un corte vertical en `$x_1 = \bar{x}_1$`.

Por otro lado, un **subsidio en especie** o programa de cupones (como los *Food Stamps*) entrega gratuitamente al hogar `$\bar{x}_1$` unidades del bien 1 que no pueden revenderse por dinero en efectivo (Varian, 2014). Hasta alcanzar `$\bar{x}_1$`, el consumidor no gasta ingreso monetario en el bien 1 y conserva todo su presupuesto `$W$` para adquirir `$W/p_2$` unidades del bien 2. A partir de `$x_1 > \bar{x}_1$`, cada unidad adicional cuesta `$p_1$`. La restricción resultante presenta un tramo horizontal seguido de un quiebre en `$\left(\bar{x}_1, W/p_2\right)$`:

$$
\begin{align*}
x_2 &= \begin{cases}
\dfrac{W}{p_2}, & \text{si } 0 \le x_1 \le \bar{x}_1 \\
\dfrac{W + p_1 \bar{x}_1}{p_2} - \dfrac{p_1}{p_2} x_1, & \text{si } x_1 > \bar{x}_1
\end{cases}
\end{align*}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-04-restricciones-no-lineales-light.svg" alt="Restricciones presupuestarias no lineales: racionamiento, cupones y tarifas por bloques" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-04-restricciones-no-lineales-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: restricciones presupuestarias no lineales: racionamiento, cupones y tarifas por bloques.</figcaption>
</figure>

## Tarifas por tramos y descuentos por volumen

Numerosos servicios públicos (energía eléctrica, agua potable, telefonía) cobran precios marginales crecientes o decrecientes según el nivel de consumo. Si la tarifa eléctrica cobra `$p_1$` por los primeros `$\bar{x}_1$` kilovatios y un recargo `$p_1' > p_1$` por el consumo excedente, la recta presenta un quiebre cóncavo (pendiente más empinada después de `$\bar{x}_1$` en este caso):

$$
\begin{align*}
p_1 \bar{x}_1 + p_1' (x_1 - \bar{x}_1) + p_2 x_2 &= W \qquad \text{para } x_1 > \bar{x}_1
\end{align*}
$$

En contraste, cuando una empresa ofrece descuentos por volumen (siendo `$p_1' < p_1$` después de `$\bar{x}_1$` en este caso) o un plan con cargo fijo `$F$` que incluye un bloque gratuito de unidades, la pendiente se aplana tras el umbral, generando un conjunto presupuestario no convexo. Esta distinción es crucial porque en conjuntos no convexos pueden existir múltiples puntos de tangencia local con las curvas de indiferencia.

> **Error común:** Evaluar el gasto en tarifas escalonadas multiplicando el consumo total `$x_1$` por el precio del último tramo. Si un consumidor supera `$\bar{x}_1$`, las primeras `$\bar{x}_1$` unidades se facturan al precio base `$p_1$` y únicamente el excedente `$(x_1 - \bar{x}_1)$` paga el precio marginal del segundo tramo `$p_1'$`.

## Mini-glosario

- **Racionamiento:** Límite físico máximo impuesto sobre la cantidad de un bien que un agente puede adquirir, independientemente de su ingreso.
- **Subsidio en especie:** Transferencia de una cantidad fija de un bien específico no canjeable por dinero, que genera un tramo horizontal en la frontera presupuestaria.
- **Impuesto específico:** Gravamen de cuantía monetaria fija por cada unidad física comprada o vendida de un bien.

> **Siguiente clase:** En la Clase 5 modelaremos el lado subjetivo del consumidor: las relaciones de preferencia, los axiomas de racionalidad, las curvas de indiferencia y la tasa marginal de sustitución.
