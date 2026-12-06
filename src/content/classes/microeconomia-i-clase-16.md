---
title: "Clase 16: Curvas de Costos a Corto y Largo Plazo y la Envolvente"
course: "microeconomia-i"
order: 17
classType: "clase"
description: "Costos fijos, variables, medios y marginales a corto plazo, área bajo el costo marginal, relación con rendimientos a escala y envolvente de largo plazo."
unit: "Unidad 3: Teoría del Productor"
math: true
conceptos: ["Costo Fijo Medio", "Costo Variable Medio", "Costo Medio Total", "Costo Marginal", "Rendimientos constantes a escala"]
---

Una vez que la empresa conoce cómo minimizar costos, el siguiente paso es expresar el costo total exclusivamente como función de la cantidad producida `$q$`, manteniendo dados los precios de los factores `$(w, r)$` (Varian, 2014). La geometría de estas curvas gobierna la oferta de la empresa y el equilibrio de la industria.

## Estructura de costos a corto plazo

En el corto plazo el capital está fijo en `$\bar{K}$`, generando un **Costo Fijo** , `$CF = r \bar{K}$`, independiente de `$q$`. El trabajo necesario para producir `$q$` unidades viene dado por la inversa de la función de producción `$L(q, \bar{K})$`, dando origen al **Costo Variable** , `$CV(q) = w L(q, \bar{K})$`. Así, el costo total a corto plazo es:

$$
\begin{align*}
CT_{CP}(q) &= CF + CV(q)
\end{align*}
$$

Dividiendo por `$q$` y derivando respecto a `$q$` se obtienen cuatro curvas unitarias clave (Nicholson y Snyder, 2018):
- **Costo Fijo Medio:** `$CFMe(q) = \frac{CF}{q}$` (monótonamente decreciente hacia cero).
- **Costo Variable Medio:** `$CVMe(q) = \frac{CV(q)}{q} = \frac{w}{PMe_L}$`.
- **Costo Medio Total:** `$CMe_{CP}(q) = \frac{CT_{CP}(q)}{q} = CFMe(q) + CVMe(q)$`.
- **Costo Marginal:** `$CMg_{CP}(q) = \frac{d CT_{CP}(q)}{dq} = \frac{d CV(q)}{dq} = \frac{w}{PMg_L}$`.

Obsérvese la dualidad inversa entre productividad y costos: donde `$PMg_L$` alcanza su máximo, `$CMg_{CP}$` alcanza su mínimo; donde `$PMe_L$` alcanza su máximo, `$CVMe$` alcanza su mínimo. Asimismo, por la misma lógica aritmética de promedios y marginales, `$CMg_{CP}$` corta exactamente por sus respectivos puntos mínimos tanto a `$CVMe$` como a `$CMe_{CP}$`. Finalmente, por el Teorema Fundamental del Cálculo, el área bajo la curva `$CMg_{CP}$` entre `$(0, q)$` recupera exactamente el Costo Variable:

$$
\begin{align*}
\int_{0}^{q} CMg_{CP}(z) \, dz &= CV(q)
\end{align*}
$$

## Costos a largo plazo y rendimientos a escala

En el largo plazo no existen costos fijos , `$CT_{LP}(0) = 0$`. La forma de la curva de **Costo Medio de Largo Plazo , `$CMe_{LP}(q) = C(w, r, q)/q$`,** refleja directamente los rendimientos a escala de la tecnología (Varian, 2014):
- **Rendimientos constantes a escala:** `$C(w, r, q)$` es lineal en `$q$`, por lo que `$CMe_{LP}$` y `$CMg_{LP}$` son constantes e iguales entre sí (línea horizontal).
- **Rendimientos crecientes a escala (economías de escala):** Los costos crecen menos que proporcionalmente que `$q$`, de modo que `$CMe_{LP}$` es decreciente y `$CMg_{LP} < CMe_{LP}$`.
- **Rendimientos decrecientes a escala (deseconomías de escala):** Los costos crecen más que proporcionalmente que `$q$`, por lo que `$CMe_{LP}$` es creciente y `$CMg_{LP} > CMe_{LP}$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-20-costos-cp-y-envolvente-lp-light.svg" alt="Curvas de costos a corto plazo y la envolvente de costos medios de largo plazo" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-20-costos-cp-y-envolvente-lp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: curvas de costos a corto plazo y la envolvente de costos medios de largo plazo.</figcaption>
</figure>

## La envolvente de corto y largo plazo

Dado que en el largo plazo la empresa puede elegir el tamaño de planta `$K^*(q)$` óptimo para cada nivel de producción `$q$`, el costo total de largo plazo nunca puede superar al costo total de corto plazo de ninguna planta fija: `$CT_{LP}(q) \le CT_{CP}(q, K)$`, con igualdad exacta cuando `$K = K^*(q)$`. En consecuencia, `$CMe_{LP}(q)$` es la **curva envolvente inferior** de todas las curvas `$CMe_{CP}$` posibles (Nicholson y Snyder, 2018).

En el punto de tangencia `$q_0$` donde la planta `$\bar{K} = K^*(q_0)$` es óptima:
1. `$CMe_{LP}(q_0) = CMe_{CP}(q_0, \bar{K})$`.
2. Las pendientes de ambas curvas coinciden (por el Teorema de la Envolvente), lo que implica también que `$CMg_{LP}(q_0) = CMg_{CP}(q_0, \bar{K})$`.
3. En el tramo de economías de escala (siendo `$CMe_{LP}$` decreciente), la tangencia ocurre a la izquierda del mínimo de `$CMe_{CP}$`; en el mínimo de `$CMe_{LP}$` (escala mínima eficiente), coinciden los mínimos de ambas curvas.

Si la empresa posee **dos plantas** con costos marginales distintos `$CMg_1(q_1)$` y `$CMg_2(q_2)$`, la asignación eficiente de producción `$Q = q_1 + q_2$` exige igualar los costos marginales entre plantas , `$CMg_1(q_1) = CMg_2(q_2)$`, lo que equivale geométricamente a la **suma horizontal** de las curvas de costo marginal (Varian, 2014).

> **Error común:** Pensar que la envolvente `$CMe_{LP}$` une los puntos mínimos de todas las curvas `$CMe_{CP}$`. Solo coincide con el mínimo de `$CMe_{CP}$` en el mínimo global de `$CMe_{LP}$`; en la zona decreciente es tangente al tramo descendente de `$CMe_{CP}$` y en la zona creciente al tramo ascendente.

## Mini-glosario

- **Costo hundido:** Gasto pasado irreversible que no varía con las decisiones presentes ni futuras y carece de costo de oportunidad.
- **Costo marginal:** Incremento en el costo total ocasionado por producir una unidad adicional del bien o servicio.
- **Envolvente de costos:** Curva de costo medio de largo plazo formada por el contorno inferior tangente a la familia de curvas de costo medio de corto plazo.

> **Siguiente clase:** En la Clase 17 estudiaremos cómo la empresa elige simultáneamente insumos y nivel de producción para maximizar el beneficio económico, derivando el Lema de Hotelling, las demandas no condicionadas y la regla del inverso de la elasticidad.
