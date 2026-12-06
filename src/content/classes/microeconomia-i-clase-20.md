---
title: "Clase 20: Controles de Precios, Cuotas e Incidencia de Impuestos"
course: "microeconomia-i"
order: 22
classType: "clase"
description: "Intervención estatal en mercados competitivos: precios máximos y mínimos, cuotas de producción, incidencia fiscal y pérdida de eficiencia."
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
math: true
conceptos: ["Incidencia fiscal", "Pérdida Irrecuperable de Eficiencia (PIE)", "Precio máximo"]
interactive: true
---

Cuando el Estado interviene en un mercado competitivo fijando topes de precios, cuotas o impuestos indirectos, impide que el precio ajuste libremente la oferta y la demanda (Pindyck y Rubinfeld, 2013; Varian, 2014). El análisis microeconómico cuantifica exactamente quién gana, quién pierde y cuál es la **Pérdida Irrecuperable de Eficiencia , `$PIE$`,** o triángulo de Harberger.

## Controles de precios y cuotas de producción

Las regulaciones directas sobre precios o cantidades generan desequilibrios persistentes cuando son vinculantes:
1. **Precio máximo efectivo , `$P_{\max} < P^*$`,**: Como el precio no puede subir hasta `$P^*$`, los productores solo ofrecen `$Q_s(P_{\max}) < Q^*$` mientras los consumidores demandan `$Q_d(P_{\max}) > Q^*$`, generando una **escasez** de magnitud `$Q_d - Q_s$`. Aunque los consumidores que logran comprar pagan menos, se pierden intercambios mutuamente beneficiosos entre `$Q_s$` y `$Q^*$`, originando una `$PIE$` triangular (a la que se suman costos de filas o mercados negros).
2. **Precio mínimo o salario mínimo efectivo , `$P_{\min} > P^*$`,**: Los oferentes desean vender `$Q_s(P_{\min}) > Q^*$`, pero los compradores solo adquieren `$Q_d(P_{\min}) < Q^*$`, creando un **excedente** de oferta (o desempleo involuntario en el mercado laboral). La cantidad transada se contrae a `$Q_d$` y surge nuevamente una `$PIE$` por las unidades no realizadas entre `$Q_d$` y `$Q^*$`.
3. **Cuotas de producción , `$\bar{Q} < Q^*$`,**: Al limitar legalmente la oferta máxima a `$\bar{Q}$`, el precio sube hasta `$P_D(\bar{Q})$`, transfiriendo excedente de los consumidores hacia los titulares de las cuotas y generando una `$PIE$` equivalente (Pindyck y Rubinfeld, 2013).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-26-controles-precios-y-cuotas-light.svg" alt="Efectos de bienestar y pérdida de eficiencia bajo precios máximos y mínimos" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-26-controles-precios-y-cuotas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: efectos de bienestar y pérdida de eficiencia bajo precios máximos y mínimos.</figcaption>
</figure>

## Incidencia y traslación de impuestos: específico vs. *ad valorem*

Considérese un **impuesto específico** `$t$` por unidad transada. La cuña fiscal separa el precio pagado por el comprador , `$P_D$`, del precio neto recibido por el vendedor , `$P_O$`:

$$
\begin{align*}
P_D - P_O &= t, \qquad Q^d(P_D) = Q^s(P_O) = Q_t
\end{align*}
$$

Una propiedad fundamental de la incidencia fiscal es su **invariancia legal**: la distribución económica de la carga tributaria entre compradores , `$P_D - P^*$`, y vendedores , `$P^* - P_O$`, es exactamente la misma sin importar si la ley obliga a recaudar el impuesto al consumidor o al productor (Varian, 2014). En un impuesto *ad valorem* de tasa `$\tau$`, la cuña satisface `$P_D = (1 + \tau) P_O$`.

Diferenciando el equilibrio con impuesto respecto a `$t$` se obtiene la fórmula exacta de **traslación fiscal** en términos de elasticidades:

$$
\begin{align*}
\frac{d P_D}{dt} &= \frac{e_{S, P}}{e_{S, P} - e_{D, P}}, \qquad \frac{d P_O}{dt} = \frac{e_{D, P}}{e_{S, P} - e_{D, P}}
\end{align*}
$$

> **Intuición económica:** La carga del impuesto recae en mayor proporción sobre el lado del mercado más **inelástico** (menos sensible al precio, que tiene menos sustitutos o menor flexibilidad para escapar del mercado), mientras que el lado más **elástico** logra trasladar el impuesto a su contraparte.

## Pérdida Irrecuperable de Eficiencia (PIE) y largo plazo

Con un impuesto `$t$`, el Estado recauda `$T = t \cdot Q_t$`, pero la reducción en las transacciones de `$Q^*$` a `$Q_t$` destruye el triángulo de bienestar:

$$
\begin{align*}
PIE &= \frac{1}{2} (P_D - P_O)(Q^* - Q_t) = \frac{1}{2} t \, \Delta Q
\end{align*}
$$

Aproximando `$\Delta Q$` linealmente, la `$PIE$` crece con el **cuadrado de la tasa impositiva , `$t^2$`,** y aumenta cuanto más elásticas son la oferta y la demanda (Nicholson y Snyder, 2018). Por esta razón, en una industria de **costos constantes a largo plazo** (donde `$S_{LP}$` es perfectamente elástica, `$e_{S,P} \to \infty$` en este caso), el impuesto se traslada al 100% al consumidor (siendo `$dP_D / dt = 1$` y `$dP_O / dt = 0$` en este caso).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-27-incidencia-impuestos-pie-light.svg" alt="Incidencia fiscal, recaudación y triángulo de Harberger de pérdida irrecuperable" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-27-incidencia-impuestos-pie-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: incidencia fiscal, recaudación y triángulo de Harberger de pérdida irrecuperable.</figcaption>
</figure>

> **Error común:** Pensar que gravar legalmente a las empresas protege automáticamente a los consumidores. Si la demanda del bien es muy inelástica (como medicamentos esenciales o combustibles) y la oferta es elástica, las empresas trasladarán casi la totalidad del impuesto al precio final al consumidor.

## Exploración Interactiva en Vivo

Explora en vivo cómo la alícuota $t$ y las pendientes de demanda y oferta reparten la carga fiscal y determinan la pérdida irrecuperable de eficiencia (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=equilibrio-impuestos)):

<eco-lab model="equilibrio-impuestos" layout="3"></eco-lab>

## Mini-glosario

- **Incidencia fiscal:** Distribución económica efectiva de la carga de un impuesto entre compradores y vendedores, determinada por sus elasticidades relativas y no por quién entrega el dinero al fisco.
- **Pérdida Irrecuperable de Eficiencia (PIE):** Reducción neta del excedente total (no capturada ni por consumidores, ni por productores, ni por el Estado) provocada por una distorsión que impide transacciones mutuamente beneficiosas.
- **Precio máximo:** Tope legal por encima del cual está prohibido vender un bien; genera escasez persistente cuando se fija por debajo del precio de equilibrio competitivo.

> **Siguiente clase:** Cerraremos el curso en la Práctica 03 resolviendo los cinco ejercicios integrados de competencia perfecta, subsidios, equilibrio parcial e impuestos del taller oficial.
