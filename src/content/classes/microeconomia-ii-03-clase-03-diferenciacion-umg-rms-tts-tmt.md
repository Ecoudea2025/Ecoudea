---
title: "Clase 03: Diferenciación Conceptual I (Umg, RMS, TTS y TMT)"
course: "microeconomia-ii"
order: 3
classType: "clase"
description: "Clase dedicada a distinguir con rigor utilidad marginal, relación marginal de sustitución, tasa técnica de sustitución y tasa marginal de transformación."
math: true
unit: "Unidad 1: Equilibrio General"
bloom: [entender, analizar]
conceptos: ["Utilidad marginal", "RMS", "Tasa marginal de transformación"]
---

## Por qué se confunden estas cuatro tasas y cómo separarlas

> **Conexión previa:** En la [Clase 02](/cursos/microeconomia-ii/microeconomia-ii-02-clase-02-topologia-preferencias "Recorderis: Clase 02: Topología de Preferencias, Deseabilidad y Convexidad") estudiamos los conjuntos de contorno del consumidor y los conjuntos de producción. Antes de resolver problemas de equilibrio general con derivadas, necesitamos despejar la confusión conceptual más frecuente de toda la microeconomía intermedia.

En los parciales y talleres aparecen cuatro razones de cambio que parecen similares porque todas se calculan con derivadas parciales o cocientes de derivadas: la **utilidad marginal `$(Umg)$`**, la **relación marginal de sustitución `$(RMS)$`**, la **tasa técnica de sustitución `$(TTS)$`** y la **tasa marginal de transformación `$(TMT)$`**. Confundirlas conduce a igualar conceptos de consumo con conceptos de producción o a invertir los signos de las pendientes.

El secreto para no confundirlas jamás consiste en responder tres preguntas para cada concepto: en qué espacio vive, qué mantiene constante y qué unidades tiene su resultado.

| Concepto | Espacio geométrico | Qué mantiene constante | Fórmula formal | Unidades del resultado |
| :--- | :--- | :--- | :--- | :--- |
| `$Umg_x$` | Función `$U(x, y)$` | El otro bien `$y$` | `$\partial U / \partial x$` | Útiles por unidad de `$x$` |
| `$RMS_{x,y}$` | Curva de indiferencia `$(x, y)$` | El nivel de utilidad `$\bar{U}$` | `$Umg_x / Umg_y$` | Unidades de `$y$` por unidad de `$x$` |
| `$TTS_{L,K}$` | Isocuanta `$(L, K)$` | El nivel de producto `$\bar{Q}$` | `$PMg_L / PMg_K$` | Unidades de `$K$` por unidad de `$L$` |
| `$TMT_{x,y}$` | FPP `$(X, Y)$` | La dotación de factores `$\bar{L}$` | `$CMg_x / CMg_y$` | Unidades de `$Y$` por unidad de `$X$` |

## Utilidad marginal `$(Umg)$` frente a Relación Marginal de Sustitución `$(RMS)$`

La **utilidad marginal** de un bien `$x$` mide cuánto cambia el índice de utilidad al aumentar `$x$` en una unidad infinitesimal manteniendo constante `$y$`:

$$
\begin{aligned}
Umg_x = \frac{\partial U(x, y)}{\partial x}
\end{aligned}
$$

Su gran limitación es que es **ordinal y no invariante**: si transformas la función `$U(x, y) = x y$` en `$V(x, y) = 2(x y)^2$`, los valores numéricos de `$Umg_x$` cambian por completo, aunque las preferencias sigan siendo exactamente las mismas.

En cambio, la **relación marginal de sustitución `$(RMS_{x,y})$`** sí es invariante ante transformaciones monótonas crecientes. Para deducirla con calma, partimos de una curva de indiferencia donde `$U(x, y) = \bar{U}$` es constante y tomamos el diferencial total:

$$
\begin{aligned}
dU = \frac{\partial U}{\partial x} dx + \frac{\partial U}{\partial y} dy &= 0 \\
\frac{dy}{dx} \Big|_{U = \bar{U}} &= -\frac{\partial U / \partial x}{\partial U / \partial y} = -\frac{Umg_x}{Umg_y}
\end{aligned}
$$

Por convención estándar, la `$RMS_{x,y}$` se define como el valor absoluto de esa pendiente: `$RMS_{x,y} = Umg_x / Umg_y > 0$`. Representa cuántas unidades del bien `$y$` está dispuesto a sacrificar el consumidor para obtener una unidad adicional del bien `$x$` permaneciendo igual de satisfecho.

> **Intuición económica:** La `$Umg_x$` responde "¿cuántos útiles gano si recibo más `$x$`?". La `$RMS_{x,y}$` responde "¿a cuánto `$y$` renuncio voluntariamente por una unidad extra de `$x$`?". La primera depende de la escala arbitraria de la utilidad; la segunda mide una tasa de intercambio real entre bienes físicos.

## Tasa Técnica de Sustitución `$(TTS)$` frente a `$RMS$`

Muchos textos antiguos llaman también "tasa marginal de sustitución técnica" a la `$TTS$`, lo que agrava el enredo. Aunque la fórmula matemática luce casi idéntica, el fenómeno económico es completamente distinto:

- La `$RMS$` pertenece al **consumidor** y ocurre en el plano de bienes finales `$(x, y)$` manteniendo constante la utilidad `$\bar{U}$`.
- La **`$TTS_{L,K}$`** pertenece al **productor** y ocurre en el plano de factores productivos `$(L, K)$` manteniendo constante el nivel de producción `$\bar{Q}$` a lo largo de una isocuanta.

Tomando el diferencial total de la función de producción `$Q = F(L, K) = \bar{Q}$`:

$$
\begin{aligned}
dQ = \frac{\partial F}{\partial L} dL + \frac{\partial F}{\partial K} dK &= 0 \\
\left| \frac{dK}{dL} \right|_{Q = \bar{Q}} &= \frac{PMg_L}{PMg_K} = TTS_{L,K}
\end{aligned}
$$

Aquí `$TTS_{L,K}$` indica cuántas unidades de capital `$K$` puede retirar la empresa si contrata una unidad adicional de trabajo `$L$` manteniendo intacta su producción. En equilibrio de minimización de costos, la empresa iguala `$TTS_{L,K} = w / r$`, donde `$w$` es el salario y `$r$` el costo del capital.

## Tasa Marginal de Transformación `$(TMT)$` y la geometría comparada

Mientras que la `$RMS$` y la `$TTS$` viven sobre curvas **convexas** hacia el origen (indiferencias e isocuantas), la **tasa marginal de transformación `$(TMT_{x,y})$`** vive sobre la **Frontera de Posibilidades de Producción (FPP)**, que es típicamente **cóncava** hacia el origen por rendimientos marginales decrecientes o costos de oportunidad crecientes.

> **Espacio para gráfica 1:** La figura comparada muestra en un mismo plano la diferencia geométrica clave entre la convexidad de las curvas de indiferencia o isocuantas y la concavidad de la FPP.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/diferenciacion-rms-tts-tmt-light.svg" alt="Geometría comparada de RMS, TTS y TMT" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/diferenciacion-rms-tts-tmt-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Geometría comparada de RMS, TTS y TMT.</figcaption>
</figure>
¿Cómo se deduce la `$TMT$` con rigor? Supongamos que la economía tiene una dotación fija de trabajo `$\bar{L} = L_x + L_y$` y funciones de producción `$X = f(L_x)$` e `$Y = g(L_y)$`. Si movemos un poco de trabajo desde `$Y$` hacia `$X$`, entonces `$dL_x = -dL_y$`. Calculamos las variaciones de producto:

$$
\begin{aligned}
dX &= PMg_{Lx} \, dL_x \\
dY &= PMg_{Ly} \, dL_y = -PMg_{Ly} \, dL_x \\
TMT_{x,y} &= -\frac{dY}{dX} \Big|_{FPP} = \frac{PMg_{Ly}}{PMg_{Lx}} = \frac{w / PMg_{Lx}}{w / PMg_{Ly}} = \frac{CMg_x}{CMg_y}
\end{aligned}
$$

Observa ese resultado elegante: la `$TMT$` es exactamente el cociente de productividades marginales invertido `$(PMg_{Ly} / PMg_{Lx})$`, lo cual equivale al cociente de los costos marginales `$(CMg_x / CMg_y)$`. Mide cuántas unidades del bien `$Y$` debe dejar de producir la economía para liberar los recursos necesarios que permitan producir una unidad adicional del bien `$X$`.

## Ejemplo numérico completo: calculando las cuatro tasas sin confundirse

Supongamos un consumidor con utilidad `$U(x, y) = x^{0.5} y^{0.5}$` evaluado en `$(x, y) = (4, 16)$`, y una economía donde `$X = \frac{1}{2}\sqrt{L_x}$` y `$Y = \sqrt{L_y}$` con `$\bar{L} = 100$` evaluada en `$L_x = 36$`, `$L_y = 64$`.

1. **Utilidades marginales en `$(4, 16)$`:**
   `$Umg_x = 0.5(4)^{-0.5}(16)^{0.5} = 1.0$` útiles por `$x$`.
   `$Umg_y = 0.5(4)^{0.5}(16)^{-0.5} = 0.25$` útiles por `$y$`.
2. **Relación marginal de sustitución:**
   `$RMS_{x,y} = 1.0 / 0.25 = 4$` unidades de `$y$` por cada `$x$`.
3. **Productividades marginales en `$L_x = 36, L_y = 64$`:**
   `$X = 0.5\sqrt{36} = 3$` y `$Y = \sqrt{64} = 8$`.
   `$PMg_{Lx} = \frac{1}{4\sqrt{36}} = \frac{1}{24}$` y `$PMg_{Ly} = \frac{1}{2\sqrt{64}} = \frac{1}{16}$`.
4. **Tasa marginal de transformación:**
   `$TMT_{x,y} = \frac{PMg_{Ly}}{PMg_{Lx}} = \frac{1/16}{1/24} = \frac{24}{16} = 1.5$` unidades de `$Y$` sacrificadas por una unidad adicional de `$X$`.

> **Error común:** Escribir `$TMT = PMg_{Lx} / PMg_{Ly}$` por analogía mecánica con `$RMS = Umg_x / Umg_y$`. Recuerda siempre que al derivar la FPP, los insumos están en el denominador del costo marginal `$(CMg_x = w / PMg_{Lx})$`, por eso el cociente de productividades aparece invertido en la `$TMT$`.

> **Siguiente paso:** Con estas cuatro tasas perfectamente diferenciadas, en la [Clase 04](/cursos/microeconomia-ii/microeconomia-ii-04-clase-04-edgeworth-pareto "Recorderis: Clase 04: Caja de Edgeworth, Pareto y Curva de Contrato") entraremos a la Caja de Edgeworth para igualar las `$RMS$` de dos consumidores y deducir la curva de contrato.

## Mini-glosario

**Utilidad:** Medida ordinal del bienestar cuya derivada parcial respecto a un bien define la utilidad marginal.

**Equilibrio:** Situación donde las tasas subjetivas de intercambio `$(RMS)$` se igualan a los precios relativos y a la tasa tecnológica de transformación `$(TMT)$`.

**Convexidad:** Curvatura típica de curvas de indiferencia e isocuantas que hace decrecientes a la `$RMS$` y la `$TTS$`.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
