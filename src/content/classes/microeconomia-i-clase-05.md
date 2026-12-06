---
title: "Clase 05: Preferencias, Axiomas, Curvas de Indiferencia y TMS"
course: "microeconomia-i"
order: 5
classType: "clase"
description: "Fundamentos axiomáticos de la elección del consumidor: completitud, reflexividad, transitividad, monotonicidad, convexidad y tasa marginal de sustitución."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Preferencia estricta , `$\\succ$`", "Indiferencia , `$\\sim$`", "Bien neutral", "Males", "Punto de saciedad"]
---

Una vez delimitado el conjunto de cestas asequibles, la teoría microeconómica formaliza cómo el consumidor ordena cualquier par de cestas `$x = (x_1, x_2)$` e `$y = (y_1, y_2)$` pertenecientes al espacio de consumo `$X = \mathbb{R}_+^2$` (Mas-Colell et al., 1995). El objetivo no es medir psicológicamente el placer, sino establecer reglas lógicas mínimas de consistencia sobre las elecciones.

## La relación de preferencia y sus relaciones derivadas

El bloque primitivo de la teoría es la relación binaria de **preferencia débil** `$\succsim$`: la expresión `$x \succsim y$` se lee como "la cesta `$x$` es al menos tan buena como la cesta `$y$`". A partir de ella se definen dos relaciones derivadas (Varian, 2014):

- **Preferencia estricta , `$\succ$`:** `$x \succ y$` si y solo si `$x \succsim y$` y no ocurre que `$y \succsim x$` ("`$x$` es estrictamente preferida a `$y$`").
- **Indiferencia , `$\sim$`:** `$x \sim y$` si y solo si `$x \succsim y$` y `$y \succsim x$` ("el consumidor es indiferente entre `$x$` e `$y$`").


Desde el punto de vista metodológico, trabajar con la relación primitiva `$\succsim$` ofrece una ventaja decisiva sobre cualquier medida psicológica de satisfacción: únicamente exige observar qué cestas elige o declara preferir un agente frente a otras alternativas disponibles. Dos cestas cualesquiera en el cuadrante positivo quedan así ordenadas de manera coherente, preparando el terreno para los axiomas de racionalidad y la representación gráfica mediante curvas de indiferencia.

## Axiomas de racionalidad y supuestos de regularidad

Para que el ordenamiento de preferencias permita tomar decisiones coherentes y representarse gráficamente mediante mapas suaves, se introducen los siguientes axiomas (Mas-Colell et al., 1995; Varian, 2014):

1. **Completitud:** Para todo par `$x, y \in X$`, se cumple `$x \succsim y$` o `$y \succsim x$` (o ambas). El consumidor siempre es capaz de comparar y emitir un juicio entre dos cestas.
2. **Reflexividad:** Para toda cesta `$x \in X$`, se cumple `$x \succsim x$`. Toda cesta es al menos tan buena como ella misma.
3. **Transitividad:** Si `$x \succsim y$` y `$y \succsim z$`, entonces `$x \succsim z$`. Este axioma prohíbe los ciclos de elección intransitivos, los cuales convertirían al agente en víctima de una "bomba de dinero". Completitud y transitividad definen conjuntamente la **racionalidad** de las preferencias.
4. **Monotonicidad fuerte (más es mejor):** Si `$x \ge y$` y `$x \neq y$`, entonces `$x \succ y$`. Un supuesto más débil, la **no saciedad local**, exige únicamente que en cualquier vecindad arbitrariamente pequeña de `$x$` exista al menos una cesta `$y$` estrictamente preferida.
5. **Convexidad estricta:** Si `$x \sim y$` con `$x \neq y$`, entonces cualquier combinación convexa `$t x + (1-t) y \succ x$` para todo `$t \in (0, 1)$`. Económicamente significa que el consumidor prefiere las cestas balanceadas o medias a las cestas extremas (Varian, 2014).

## Curvas de indiferencia y conjuntos de contorno

Dado un punto de referencia `$x \in X$`, la **curva de indiferencia** que pasa por `$x$` reúne todas las cestas que proporcionan exactamente el mismo nivel de bienestar: `$I(x) = \{y \in X : y \sim x\}$`. Esta curva divide el espacio en el **conjunto contorno superior** `$\{y \in X : y \succsim x\}$` y el **conjunto contorno inferior** `$\{y \in X : x \succsim y\}$`.

De los axiomas anteriores se deducen tres propiedades geométricas universales para bienes deseables:
- Las curvas de indiferencia tienen pendiente negativa (por monotonicidad).
- Dos curvas de indiferencia distintas nunca pueden cortarse (de lo contrario se violaría la transitividad junto con la monotonicidad).
- Las curvas son convexas hacia el origen (los conjuntos contorno superior son convexos).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-05-curvas-indiferencia-tms-light.svg" alt="Curvas de indiferencia convexas, conjunto contorno superior y TMS decreciente" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-05-curvas-indiferencia-tms-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: curvas de indiferencia convexas, conjunto contorno superior y TMS decreciente.</figcaption>
</figure>

## La Tasa Marginal de Sustitución (TMS)

La **Tasa Marginal de Sustitución** , `$TMS_{1,2}$`, mide la cantidad de unidades del bien 2 a la que el consumidor está dispuesto a renunciar para obtener una unidad adicional del bien 1, manteniéndose sobre la misma curva de indiferencia (Nicholson y Snyder, 2018):

$$
\begin{align*}
TMS_{1,2} &= -\left.\frac{dx_2}{dx_1}\right|_{I(x)}
\end{align*}
$$

Bajo convexidad estricta, la `$TMS$` es decreciente a medida que aumenta `$x_1$`: cuando el consumidor posee mucho del bien 2 y poco del bien 1, está dispuesto a sacrificar varias unidades de `$x_2$` por una unidad extra de `$x_1$`; pero a medida que `$x_1$` se vuelve abundante, su valoración relativa cae y exige sacrificar menos de `$x_2$`.

> **Intuición económica:** La `$TMS$` representa la valoración subjetiva o disposición marginal a pagar por el bien 1 medida en unidades del bien 2. Mientras el precio relativo `$p_1/p_2$` refleja la tasa de intercambio objetiva del mercado, la `$TMS$` refleja la tasa de intercambio subjetiva del individuo.

## Casos especiales de preferencias

No todo objeto en economía es un bien deseable estándar; el modelo acomoda preferencias especiales alterando la geometría de las curvas de indiferencia (Varian, 2014):

- **Bien neutral:** Un bien cuyo consumo no afecta el bienestar genera curvas de indiferencia verticales (si `$x_2$` es neutral) u horizontales (si `$x_1$` es neutral).
- **Males:** Un producto que reduce el bienestar (como la contaminación o el ruido) genera curvas de indiferencia con pendiente positiva: para tolerar más unidades del mal, el consumidor exige ser compensado con más unidades del bien deseable.
- **Punto de saciedad:** Si existe una cesta ideal `$(x_1^s, x_2^s)$`, las curvas de indiferencia forman contornos concéntricos alrededor de dicho punto, y la utilidad crece conforme el consumidor se aproxima al centro.
- **Bienes discretos y efectos de umbral:** Cuando un bien solo se adquiere en cantidades enteras (como automóviles) o requiere un consumo mínimo para generar satisfacción (como el enfoque de características de Lancaster), las curvas de indiferencia se reducen a puntos aislados o exhiben discontinuidades.

> **Error común:** Afirmar que la monotonicidad prohíbe los "males". En realidad, todo mal `$m$` puede redefinirse matemáticamente como el bien "ausencia de mal" , `$-m$`, restaurando la pendiente negativa cuando se grafica en el eje correspondiente.

## Mini-glosario

- **Transitividad:** Axioma de consistencia lógica según el cual si una cesta es al menos tan buena como una segunda, y esta como una tercera, la primera debe ser al menos tan buena como la tercera.
- **Convexidad:** Propiedad que refleja la preferencia por la diversidad y garantiza que el conjunto contorno superior no presente hendiduras hacia afuera.
- **Tasa Marginal de Sustitución (TMS):** Valor absoluto de la pendiente de una curva de indiferencia en un punto dado, equivalente a la disposición marginal a sustituir un bien por otro.

> **Siguiente clase:** En la Clase 6 pasaremos de las relaciones ordinales de preferencia a las funciones de utilidad y estudiaremos las cinco familias funcionales fundamentales de la microeconomía.
