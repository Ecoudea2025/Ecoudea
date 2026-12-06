---
title: "Clase 15: Minimización de Costos, Senda de Expansión y Dualidad"
course: "microeconomia-i"
order: 16
classType: "clase"
description: "Costos económicos vs. contables, rectas isocosto, minimización de costos, senda de expansión, demandas condicionadas de factores y Lema de Shephard."
unit: "Unidad 3: Teoría del Productor"
math: true
conceptos: ["Isocosto", "Demanda condicionada", "Senda de expansión"]
---

Conocida la tecnología, la empresa debe elegir la combinación de factores que permita producir un nivel objetivo `$q$` al menor costo económico posible (Varian, 2014). Este problema constituye el análogo exacto del Problema de Minimización del Gasto del consumidor.

## Costo económico, costo de oportunidad y rectas isocosto

La economía mide los costos mediante el **costo de oportunidad**: el valor de la mejor alternativa sacrificada al asignar un recurso a su uso actual (Nicholson y Snyder, 2018). A diferencia del costo contable (que solo registra desembolsos explícitos y depreciación histórica), el **costo económico** incluye el costo implícito del capital propio y del tiempo del empresario, y excluye los **costos hundidos** (desembolsos pasados irrecuperables que nunca deben influir en decisiones marginales presentes).

Si la empresa contrata trabajo a salario `$w$` y capital a costo de alquiler `$r$` en mercados competitivos de factores, el costo total es `$C = w L + r K$`. Despejando `$K$` se obtiene la ecuación de la **recta isocosto** para un nivel de gasto `$C_0$`:

$$
\begin{align*}
K &= \frac{C_0}{r} - \frac{w}{r} L
\end{align*}
$$

Su pendiente es `$-w/r$`, el precio relativo del trabajo frente al capital.


Esta distinción explica por qué dos empresas con idénticos registros contables pueden enfrentar decisiones de cierre o permanencia completamente distintas: una firma que utiliza un local propio sacrifica el canon de arrendamiento que podría cobrar en el mercado, costo implícito que el análisis económico computa íntegramente. Por el contrario, una inversión especializada ya ejecutada y sin valor de reventa constituye un costo hundido que no altera el costo marginal futuro ni la elección óptima de factores.

## Problema de minimización de costos y demandas condicionadas

El problema de minimización de costos de largo plazo para una meta de producción `$q$` es:

$$
\begin{align*}
\min_{L, K \ge 0} \; w L + r K \qquad \text{sujeto a} \qquad f(K, L) = q
\end{align*}
$$

Formulando el lagrangiano `$\mathcal{L}(L, K, \lambda) = w L + r K + \lambda\bigl(q - f(K, L)\bigr)$`, las condiciones de primer orden interiores exigen:

$$
\begin{align*}
\frac{\partial \mathcal{L}}{\partial L} &= w - \lambda PMg_L = 0 \implies \frac{PMg_L}{w} = \frac{1}{\lambda} \\
\frac{\partial \mathcal{L}}{\partial K} &= r - \lambda PMg_K = 0 \implies \frac{PMg_K}{r} = \frac{1}{\lambda} \\
\frac{\partial \mathcal{L}}{\partial \lambda} &= q - f(K, L) = 0
\end{align*}
$$

Dividiendo ambas ecuaciones se obtiene la condición de tangencia entre la isocuanta `$q$` y la isocosto más baja posible:

$$
\begin{align*}
TMST_{L,K} &= \frac{PMg_L}{PMg_K} = \frac{w}{r} \iff \frac{PMg_L}{w} = \frac{PMg_K}{r}
\end{align*}
$$

> **Intuición económica:** En el óptimo, el último peso invertido en trabajo debe generar exactamente la misma producción adicional que el último peso invertido en capital. Además, el multiplicador de Lagrange `$\lambda^*$` coincide con el **costo marginal , `$CMg$`,** de expandir la producción en una unidad adicional.

Resolviendo este sistema se obtienen las **demandas condicionadas de factores** `$L^c(w, r, q)$` y `$K^c(w, r, q)$`. Para una función Cobb-Douglas `$q = A K^{\alpha} L^{\beta}$`:
- De `$\frac{\beta K}{\alpha L} = \frac{w}{r}$` despejamos `$K = \frac{\alpha w}{\beta r} L$`.
- Sustituimos en `$q = A \left(\frac{\alpha w}{\beta r} L\right)^{\alpha} L^{\beta}$` y despejamos `$L^c$` y `$K^c$`:

$$
\begin{align*}
L^c(w, r, q) &= \left(\frac{q}{A}\right)^{\frac{1}{\alpha+\beta}} \left(\frac{\beta r}{\alpha w}\right)^{\frac{\alpha}{\alpha+\beta}}, \qquad K^c(w, r, q) = \left(\frac{q}{A}\right)^{\frac{1}{\alpha+\beta}} \left(\frac{\alpha w}{\beta r}\right)^{\frac{\beta}{\alpha+\beta}}
\end{align*}
$$

Al mantener `$(w, r)$` fijos y variar `$q$`, los puntos de tangencia trazan la **senda de expansión** de la empresa. Si ambos factores crecen con `$q$`, son factores normales; si el uso de algún insumo cae al expandirse la producción (como maquinaria obsoleta reemplazada por automatización), se trata de un **factor inferior**.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-19-minimizacion-costos-senda-light.svg" alt="Minimización de costos mediante tangencia isocuanta-isocosto y senda de expansión" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-19-minimizacion-costos-senda-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: minimización de costos mediante tangencia isocuanta-isocosto y senda de expansión.</figcaption>
</figure>

## Función de costo mínimo y Lema de Shephard

Sustituyendo las demandas condicionadas en el gasto total se obtiene la **función de costo mínimo** `$C(w, r, q) = w L^c(w, r, q) + r K^c(w, r, q)$` (Mas-Colell et al., 1995). Esta función cumple propiedades duales simétricas a `$e(p, \bar{U})$`: es no decreciente en `$(w, r, q)$`, homogénea de grado 1 en `$(w, r)$` y **cóncava** en `$(w, r)$`. Por el Teorema de la Envolvente (**Lema de Shephard del productor**):

$$
\begin{align*}
\frac{\partial C(w, r, q)}{\partial w} &= L^c(w, r, q), \qquad \frac{\partial C(w, r, q)}{\partial r} = K^c(w, r, q)
\end{align*}
$$

La concavidad en precios de factores garantiza además que `$\frac{\partial L^c}{\partial w} = \frac{\partial^2 C}{\partial w^2} \le 0$`: las demandas condicionadas de factores nunca tienen pendiente positiva respecto a su propio precio. Por último, la **minimización revelada del costo** establece que si la empresa elige `$(L^1, K^1)$` a precios `$(w^1, r^1)$` y `$(L^2, K^2)$` a precios `$(w^2, r^2)$` para el mismo `$q$`, entonces `$\Delta w \Delta L + \Delta r \Delta K \le 0$`.

> **Error común:** Multiplicar la producción por los precios de factores cuando la tecnología es Leontief buscando una tangencia con derivadas. Al igual que en el consumidor, con `$q = \min\{aK, bL\}$` la elección mínima de costos ocurre directamente en el vértice `$aK = bL$`, lo que arroja `$C(w, r, q) = \left(\frac{w}{b} + \frac{r}{a}\right) q$`.

## Mini-glosario

- **Isocosto:** Recta que representa todas las combinaciones de capital y trabajo que implican exactamente un mismo desembolso total de dinero.
- **Demanda condicionada:** Cantidad óptima de un factor que minimiza el costo total para un nivel fijo de producción dados los precios de los insumos.
- **Senda de expansión:** Lugar geométrico de las combinaciones óptimas de factores a medida que aumenta el nivel de producción manteniendo constantes los precios de los insumos.

> **Siguiente clase:** En la Clase 16 derivaremos y graficaremos las curvas de costos medios, variables medios y marginales a corto y largo plazo, demostrando cómo `$CMe_{LP}$` envuelve a las curvas de corto plazo.
