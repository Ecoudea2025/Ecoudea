---
title: "Clase 13: Tecnología y Producción a Corto Plazo"
course: "microeconomia-i"
order: 14
classType: "clase"
description: "Conjunto de producción, función de producción a corto plazo, producto total, medio y marginal, ley de rendimientos decrecientes y etapas de producción."
unit: "Unidad 3: Teoría del Productor"
math: true
conceptos: ["Etapa I , `$0 < L < L_{\\max PMe}$`", "Etapa II , `$L_{\\max PMe} \\le L \\le L_{\\max PT}$`", "Etapa III , `$L > L_{\\max PT}$`", "Función de producción", "Producto marginal"]
---

En la Unidad 3 trasladamos el análisis desde las decisiones de consumo hacia las decisiones de producción de la empresa (Varian, 2014). La firma actúa como una unidad organizativa que transforma insumos (factores productivos como trabajo `$L$`, capital `$K$`, tierra y materias primas) en bienes o servicios finales `$q$`, sujeta a las restricciones impuestas por la tecnología disponible.

## Conjunto de producción y función de producción

El **conjunto de producción** reúne todas las combinaciones técnicamente factibles de insumos y productos. Para dos factores , `$K, L$`, y un producto único , `$q$`, la frontera eficiente de ese conjunto se representa mediante la **función de producción** `$q = f(K, L)$`, que indica la máxima cantidad de producto obtenible a partir de cada combinación de capital y trabajo (Nicholson y Snyder, 2018).

La distinción entre **corto plazo** y **largo plazo** es tecnológica y operativa, no cronológica:
- En el **corto plazo**, al menos un factor permanece fijo (habitualmente el capital `$K = \bar{K}$` en este caso), de modo que la producción solo puede ajustarse variando el factor variable , `$L$`.
- En el **largo plazo**, todos los factores son plenamente variables y la empresa puede redimensionar su planta o tecnología.


Es importante subrayar que la función de producción `$q = f(K, L)$` presupone eficiencia técnica previa: de todas las maneras posibles de combinar capital y trabajo, la empresa ya descartó los métodos que desperdician insumos y retiene únicamente la frontera máxima de producto alcanzable. Cualquier mejora organizacional o innovación de ingeniería desplazará hacia arriba esta frontera, permitiendo obtener un mayor volumen de producto con exactamente la misma dotación de factores productivos.

## Producto Total, Producto Medio y Producto Marginal

Manteniendo el capital fijo en `$\bar{K}$`, la función `$PT(L) = f(\bar{K}, L)$` describe el **Producto Total**. A partir de ella se definen dos indicadores fundamentales de productividad (Nicholson y Snyder, 2018):

1. **Producto Medio del trabajo , `$PMe_L$`:** Producción promedio por trabajador empleado:
   $$
   \begin{align*}
   PMe_L &= \frac{f(\bar{K}, L)}{L}
   \end{align*}
   $$
   Geométricamente, equivale a la pendiente del rayo que une el origen con el punto correspondiente sobre la curva `$PT(L)$`.
2. **Producto Marginal del trabajo , `$PMg_L$`:** Variación del producto total ante una unidad adicional infinitesimal de trabajo:
   $$
   \begin{align*}
   PMg_L &= \frac{\partial f(\bar{K}, L)}{\partial L}
   \end{align*}
   $$
   Geométricamente, equivale a la pendiente de la recta tangente a la curva `$PT(L)$`.


Desde la perspectiva de la toma de decisiones empresariales, el producto medio mide el rendimiento promedio de la plantilla contratada, mientras que el producto marginal responde la pregunta económica crucial en el margen: cuánto producto adicional aporta el último trabajador incorporado al proceso. Como veremos de inmediato al conectar la tecnología con los costos de corto plazo, la evolución de ambas productividades determina directamente la forma en U de las curvas de costos medios y marginales.

## Ley de los rendimientos marginales decrecientes y etapas

La **Ley de los Rendimientos Marginales Decrecientes** (formulada originalmente en torno al análisis agrario de Malthus y Ricardo) establece que, si se mantiene fijo al menos un factor , `$\bar{K}$`, llega un punto a partir del cual incrementos sucesivos del factor variable , `$L$`, generan aumentos cada vez menores en el producto total , `$\partial PMg_L / \partial L < 0$`, (Ricardo, 1817; Varian, 2014).

La relación matemática entre `$PMg_L$` y `$PMe_L$` se obtiene derivando `$PMe_L$` respecto a `$L$`:

$$
\begin{align*}
\frac{\partial PMe_L}{\partial L} &= \frac{L \cdot PMg_L - PT(L)}{L^2} = \frac{1}{L}\bigl(PMg_L - PMe_L\bigr)
\end{align*}
$$

De esta identidad se deducen tres reglas exactas:
- Cuando `$PMg_L > PMe_L$`, el producto medio es creciente , `$\partial PMe_L / \partial L > 0$`.
- Cuando `$PMg_L < PMe_L$`, el producto medio es decreciente , `$\partial PMe_L / \partial L < 0$`.
- El `$PMg_L$` corta al `$PMe_L$` exactamente en el **máximo** del producto medio , `$PMg_L = PMe_L$`.

> **Intuición económica:** Si cada nuevo trabajador contratado aporta más que el promedio del equipo actual , `$PMg_L > PMe_L$`, inevitablemente eleva el promedio; si aporta menos que el promedio, lo arrastra hacia abajo.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-17-produccion-corto-plazo-light.svg" alt="Producto Total, Medio, Marginal y las tres etapas de producción a corto plazo" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-17-produccion-corto-plazo-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: producto Total, Medio, Marginal y las tres etapas de producción a corto plazo.</figcaption>
</figure>

Estas relaciones dividen el corto plazo en tres **etapas de producción**:
- **Etapa I , `$0 < L < L_{\max PMe}$`:** `$PMe_L$` es creciente y el capital fijo está subutilizado respecto al trabajo.
- **Etapa II , `$L_{\max PMe} \le L \le L_{\max PT}$`:** Tanto `$PMe_L$` como `$PMg_L$` son positivos pero decrecientes. Toda empresa racional que maximiza beneficios opera dentro de esta región eficiente.
- **Etapa III , `$L > L_{\max PT}$`:** `$PMg_L < 0$`, de modo que contratar más trabajo reduce la producción total por congestión.

> **Error común:** Confundir los rendimientos marginales decrecientes (que ocurren en el corto plazo manteniendo un factor fijo) con los rendimientos decrecientes a escala (que ocurren en el largo plazo cuando todos los factores aumentan simultáneamente en igual proporción).

## Mini-glosario

- **Función de producción:** Relación matemática que especifica el máximo nivel de producto obtenible para cada combinación de insumos dada la tecnología.
- **Producto marginal:** Incremento en la producción total derivado de emplear una unidad adicional de un factor, manteniendo constantes los demás insumos.
- **Corto plazo:** Horizonte operativo en el cual al menos un factor de producción permanece fijo y restringe el ajuste técnico de la firma.

> **Siguiente clase:** En la Clase 14 pasaremos al largo plazo para estudiar las isocuantas, la Tasa Marginal de Sustitución Técnica , `$TMST$`, la elasticidad de sustitución , `$\sigma$`, los rendimientos a escala y el progreso tecnológico.
