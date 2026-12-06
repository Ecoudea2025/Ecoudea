---
title: "Clase 03: Restricción Presupuestaria y Estática de Precios y Renta"
course: "microeconomia-i"
order: 3
classType: "clase"
description: "Análisis formal del conjunto de consumo, la recta presupuestaria, el bien compuesto, el numerario y los efectos de cambios en precios e ingreso."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Restricción presupuestaria", "Bien compuesto", "Numerario"]
---

La teoría del consumidor explica cómo un individuo elige la mejor cesta de bienes que puede pagar (Varian, 2014). Antes de modelar lo que el consumidor desea (sus preferencias), es indispensable delimitar con exactitud matemática aquello que le resulta asequible dado su ingreso y los precios de mercado.

## El conjunto de consumo y la recta presupuestaria

Supóngase una economía con dos bienes divisibles, `$x_1$` y `$x_2$`. El espacio de cestas de consumo posibles es `$X = \mathbb{R}_+^2$`, un conjunto no vacío, cerrado y convexo. Cuando se estudia un bien específico `$x_1$` frente a todo el resto de la economía, se define `$x_2$` como un bien compuesto que representa el gasto monetario en todos los demás bienes, fijando su precio en `$p_2 = 1$` (Varian, 2014).

Si el consumidor enfrenta precios unitarios dados `$(p_1, p_2) \gg 0$` (supuesto de consumidor precio-aceptante) y dispone de un ingreso o riqueza exógena `$W \ge 0$`, una cesta `$(x_1, x_2)$` es asequible si el gasto total no supera el ingreso:

$$
\begin{align*}
p_1 x_1 + p_2 x_2 &\le W, \qquad x_1 \ge 0,\; x_2 \ge 0
\end{align*}
$$

El conjunto de todas las cestas que satisfacen esta desigualdad constituye el **conjunto presupuestario** `$B(p_1, p_2, W)$`. Su frontera superior, donde se agota todo el ingreso, es la **recta presupuestaria**:

$$
\begin{align*}
p_1 x_1 + p_2 x_2 &= W \iff x_2 = \frac{W}{p_2} - \frac{p_1}{p_2} x_1
\end{align*}
$$

De esta ecuación explícita se extraen tres magnitudes geométricas esenciales:
- El intercepto vertical `$W/p_2$` indica el ingreso real medido en unidades del bien 2.
- El intercepto horizontal `$W/p_1$` indica el ingreso real medido en unidades del bien 1.
- La pendiente `$-p_1/p_2$` mide la tasa a la que el mercado permite intercambiar el bien 2 por el bien 1, es decir, el **costo de oportunidad** de consumir una unidad adicional de `$x_1$` en términos de unidades sacrificadas de `$x_2$` (Nicholson y Snyder, 2018).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-03-restriccion-presupuestaria-light.svg" alt="Conjunto presupuestario y estática comparativa de precios e ingreso" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-03-restriccion-presupuestaria-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: conjunto presupuestario y estática comparativa de precios e ingreso.</figcaption>
</figure>

## El bien numerario y ausencia de ilusión monetaria

Una propiedad fundamental de la restricción presupuestaria es que resulta invariante ante multiplicaciones proporcionales de todos los precios y del ingreso por cualquier constante positiva `$t > 0$`:

$$
\begin{align*}
(t p_1) x_1 + (t p_2) x_2 \le t W &\iff p_1 x_1 + p_2 x_2 \le W
\end{align*}
$$

Esto implica que duplicar todos los precios y el ingreso simultáneamente deja intacto el conjunto de oportunidades reales del consumidor (ausencia de ilusión monetaria). Como consecuencia algebraica directa, siempre es posible normalizar la restricción dividiendo por uno de los precios, convirtiendo a ese bien en **numerario** , `$p_2 = 1$`:

$$
\begin{align*}
\left(\frac{p_1}{p_2}\right) x_1 + x_2 &= \frac{W}{p_2}
\end{align*}
$$

> **Intuición económica:** El dinero en este modelo actúa únicamente como unidad de cuenta. Lo que restringe las posibilidades reales de consumo no son los precios nominales aislados, sino los precios relativos , `$p_1/p_2$`, y el poder adquisitivo real , `$W/p_2$`.


En términos empíricos, esta propiedad garantiza que las elecciones reales de los hogares no dependen de la unidad monetaria en la que se expresen los precios —pesos, dólares o centavos— ni de inflaciones puramente nominales donde todos los salarios y precios crecen exactamente al mismo ritmo. Al fijar el precio del bien compuesto en la unidad, el estudiante simplifica drásticamente el álgebra de la restricción presupuestaria y concentra toda la atención en el verdadero costo de oportunidad relativo entre bienes.

## Estática comparativa: cinco variaciones fundamentales

Analizar cómo cambia la recta presupuestaria ante perturbaciones exógenas permite anticipar los desplazamientos de la demanda:

1. **Aumento del ingreso , `$W' > W$`:** La pendiente `$-p_1/p_2$` permanece intacta, mientras ambos interceptos aumentan en igual proporción. La recta se desplaza paralelamente hacia afuera, ampliando el conjunto presupuestario.
2. **Disminución del ingreso , `$W' < W$`:** La recta se desplaza paralelamente hacia adentro sin cambiar su pendiente, reduciendo las cestas asequibles.
3. **Aumento del precio `$p_1$` , `$p_1' > p_1$`:** El intercepto vertical `$W/p_2$` no cambia, pero el intercepto horizontal `$W/p_1$` cae y la pendiente se vuelve más empinada. La recta pivota hacia adentro alrededor del intercepto vertical.
4. **Disminución del precio `$p_1$` , `$p_1' < p_1$`:** La recta pivota hacia afuera alrededor de `$W/p_2$`, abaratando relativamente el bien 1 y ampliando el poder de compra.
5. **Variación simultánea e idéntica de `$p_1$` y `$p_2$` en factor `$\alpha > 0$`:** Equivale exactamente a dividir el ingreso real por `$\alpha$`, provocando un desplazamiento paralelo puro sin alterar los precios relativos.

> **Error común:** Suponer que cuando sube `$p_1$` el consumidor pierde poder adquisitivo en ambos interceptos. Si el consumidor decide destinar todo su ingreso al bien 2 , `$x_1 = 0$`, sigue pudiendo comprar exactamente `$W/p_2$` unidades, por lo que el intercepto vertical permanece anclado.

## Mini-glosario

- **Restricción presupuestaria:** Ecuación o desigualdad que delimita las cestas de bienes que un consumidor puede adquirir dados los precios y su ingreso.
- **Bien compuesto:** Variable agregada que representa el gasto monetario en todos los bienes distintos al bien de interés, con precio normalizado a la unidad.
- **Numerario:** Bien cuyo precio se fija igual a 1 para expresar el ingreso y los demás precios en unidades relativas de dicho bien.

> **Siguiente clase:** En la Clase 4 extenderemos este marco hacia restricciones presupuestarias no lineales: impuestos específicos y ad valorem, subsidios en especie, cupones, racionamiento y tarifas eléctricas o telefónicas por tramos.
