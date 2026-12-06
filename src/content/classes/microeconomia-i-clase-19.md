---
title: "Clase 19: Equilibrio Parcial, Estática Comparativa y Telaraña"
course: "microeconomia-i"
order: 21
classType: "clase"
description: "Equilibrio de mercado en muy corto, corto y largo plazo, estática comparativa en derivadas y elasticidades, teorema de la telaraña y eficiencia paretiana."
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
math: true
conceptos: ["Equilibrio estable (telaraña convergente)", "Ciclo perpetuo", "Equilibrio inestable (telaraña explosiva)", "Equilibrio parcial", "Teorema de la telaraña"]
---

Un mercado aislado alcanza el **equilibrio parcial** cuando existe un precio `$P^*$` al cual los planes agregados de consumo y de producción coinciden exactamente: `$Q^d(P^*) = Q^s(P^*)$` (Marshall, 1890; Nicholson y Snyder, 2018). Este análisis distingue tres horizontes de ajuste: el **muy corto plazo** (oferta completamente rígida o vertical), el **corto plazo** (capacidad instalada fija con oferta creciente) y el **largo plazo** (ajuste completo de escala y libre entrada).

## Estática comparativa diferencial y en elasticidades

Supóngase que la demanda depende del precio y de un parámetro exógeno `$a$` (como el ingreso o el precio de un sustituto), `$Q^d = D(P, a)$`, mientras la oferta es `$Q^s = S(P)$`. En el equilibrio `$D(P^*(a), a) = S(P^*(a))$`. Diferenciando totalmente respecto a `$a$` se obtiene la fórmula general de estática comparativa (Nicholson y Snyder, 2018):

$$
\begin{align*}
D_P \frac{dP^*}{da} + D_a &= S_P \frac{dP^*}{da} \implies \frac{dP^*}{da} = \frac{D_a}{S_P - D_P}
\end{align*}
$$

Dado que la demanda tiene pendiente negativa , `$D_P < 0$`, y la oferta tiene pendiente positiva , `$S_P > 0$`, el denominador `$S_P - D_P$` es estrictamente positivo, garantizando que todo choque positivo de demanda , `$D_a > 0$`, eleva el precio de equilibrio. Expresando la misma derivada en términos de elasticidades (siendo `$e_{Q,a}$`, `$e_{S,P}$`, `$e_{D,P}$` en este caso) resulta:

$$
\begin{align*}
\frac{d \ln P^*}{d \ln a} &= \frac{e_{Q, a}}{e_{S, P} - e_{D, P}}
\end{align*}
$$

> **Intuición económica:** Cuanto más inelástica es la oferta (siendo `$e_{S,P}$` cercano a cero) y más inelástica es la demanda (siendo `$|e_{D,P}|$` cercano a cero), mayor será el impacto sobre el precio ante una misma perturbación de demanda.

## Dinámica del equilibrio: el Teorema de la Telaraña

Cuando las decisiones de producción requieren tiempo de maduración (como en cultivos agrícolas donde se siembra en `$t-1$` observando el precio `$P_{t-1}$`, pero la cosecha sale al mercado en `$t$` en este caso), la oferta responde con rezago: `$Q_t^s = c + d P_{t-1}$` , `$d > 0$`, mientras la demanda responde al precio contemporáneo: `$Q_t^d = a - b P_t$` , `$b > 0$`, (Nicholson y Snyder, 2018).

Igualando `$Q_t^d = Q_t^s$` se obtiene la ecuación en diferencias de primer orden para el precio:

$$
\begin{align*}
P_t &= \frac{a - c}{b} - \frac{d}{b} P_{t-1}
\end{align*}
$$

La trayectoria temporal del precio oscila alrededor del equilibrio estacionario `$P^* = \frac{a - c}{b + d}$` con un factor de amortiguamiento gobernado por el cociente de pendientes `$d / b = |S_p^{-1}|^{-1} / |D_p^{-1}|^{-1}$`:
- **Equilibrio estable (telaraña convergente):** Si `$d < b$` (la curva de oferta en el plano `$(Q, P)$` es más empinada que la demanda en valor absoluto), las oscilaciones se amortiguan y convergen hacia `$P^*$`.
- **Ciclo perpetuo:** Si `$d = b$`, los precios oscilan indefinidamente entre dos valores sin converger ni explotar.
- **Equilibrio inestable (telaraña explosiva):** Si `$d > b$` (oferta más plana que la demanda), las fluctuaciones se amplifican periodo a periodo.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-25-equilibrio-parcial-y-telarana-light.svg" alt="Equilibrio competitivo con bienestar total y dinámica convergente de la telaraña" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-25-equilibrio-parcial-y-telarana-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio competitivo con bienestar total y dinámica convergente de la telaraña.</figcaption>
</figure>

## Eficiencia paretiana y maximización del bienestar social

El equilibrio competitivo `$(P^*, Q^*)$` posee una propiedad normativa sobresaliente: maximiza la suma del **Excedente del Consumidor , `$EC$`,** y el **Excedente del Productor , `$EP$`,**, es decir, el bienestar total `$W = EC + EP$` (Pindyck y Rubinfeld, 2013; Varian, 2014).

Para toda unidad `$\tilde{Q} < Q^*$`, la disposición marginal a pagar del consumidor (altura de la demanda `$P_D(\tilde{Q})$` en este caso) supera estrictamente el costo marginal de producción , `$CMg(\tilde{Q})$`, por lo que producirla genera un excedente neto positivo. Para toda unidad `$\tilde{Q} > Q^*$`, el costo marginal supera la valoración del consumidor , `$CMg(\tilde{Q}) > P_D(\tilde{Q})$`, destruyendo bienestar neto si se produjera. En consecuencia, la asignación competitiva es **eficiente en el sentido de Pareto**.

> **Error común:** Suponer que una cantidad mayor que `$Q^*$` mejora el bienestar porque hay más bienes disponibles. Producir más allá de `$Q^*$` asigna recursos escasos a unidades cuyo costo de oportunidad supera el valor que los consumidores les atribuyen, generando una pérdida neta de bienestar social.

## Mini-glosario

- **Equilibrio parcial:** Situación de vaciado en un mercado individual en la cual la cantidad demandada iguala la cantidad ofrecida manteniendo constantes los precios de otros mercados.
- **Teorema de la telaraña:** Modelo dinámico de ajuste de precios en mercados con rezagos de producción cuya convergencia depende de la relación de pendientes entre oferta y demanda.
- **Excedente total:** Suma del excedente del consumidor y del excedente del productor generados por los intercambios en un mercado.

> **Siguiente clase:** En la Clase 20 evaluaremos cómo las intervenciones estatales —precios máximos, salarios mínimos, cuotas de producción e impuestos específicos y *ad valorem*— alteran el equilibrio, distribuyen cargas e introducen pérdidas irrecuperables de eficiencia.
