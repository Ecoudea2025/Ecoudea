---
title: "Clase 12: Elección Intertemporal y Medidas de Bienestar (EC, VC, VE)"
course: "microeconomia-i"
order: 12
classType: "clase"
description: "Consumo intertemporal, tasa real e inflación, prestamistas vs. prestatarios, valor presente y comparación entre EC, VC y VE."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Valor presente", "Variación compensatoria", "Variación equivalente"]
---

La teoría del consumidor se extiende de forma natural a decisiones que involucran distintos periodos del tiempo —ahorro, endeudamiento e inversión— y proporciona herramientas exactas para traducir variaciones de precios en ganancias o pérdidas monetarias de bienestar (Varian, 2014; Nicholson y Snyder, 2018).

## Elección intertemporal: prestamistas, prestatarios e inflación

Considérese un consumidor que vive dos periodos, presente , `$1$`, y futuro , `$2$`, con dotaciones de ingreso `$(m_1, m_2)$` y niveles de consumo `$(c_1, c_2)$`. Si puede prestar o pedir prestado a una tasa de interés nominal `$r$`, su restricción presupuestaria intertemporal expresada en **valor presente** es:

$$
\begin{align*}
c_1 + \frac{c_2}{1 + r} &= m_1 + \frac{m_2}{1 + r}
\end{align*}
$$

Y expresada en **valor futuro** equivale a `$c_1(1 + r) + c_2 = m_1(1 + r) + m_2$` (Varian, 2014). La pendiente de la recta es `$-(1+r)$` y pasa siempre por la dotación `$(m_1, m_2)$`:
- Si en el óptimo `$c_1^* < m_1$`, el individuo ahorra , `$m_1 - c_1^* > 0$`, y es un **prestamista**.
- Si `$c_1^* > m_1$`, el individuo se endeuda , `$c_1^* - m_1 > 0$`, y es un **prestatario**.

Por el argumento de preferencias reveladas, si un individuo es prestamista y la tasa de interés `$r$` aumenta, su bienestar mejora y necesariamente seguirá siendo prestamista (aunque el efecto sobre `$c_1$` es ambiguo por efectos sustitución e ingreso opuestos). Si es prestatario y `$r$` baja, mejora; si `$r$` sube, empeora y puede permanecer prestatario o cambiar a prestamista si el aumento es suficientemente alto.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-15-eleccion-intertemporal-light.svg" alt="Elección intertemporal: dotación, prestamistas, prestatarios y cambio en la tasa de interés" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-15-eleccion-intertemporal-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: elección intertemporal: dotación, prestamistas, prestatarios y cambio en la tasa de interés.</figcaption>
</figure>

Cuando existe inflación a tasa `$\pi$` (los precios del periodo 2 son `$(1+\pi)$` veces los del periodo 1), la tasa de interés real `$\rho$` que mide el retorno en poder adquisitivo satisface la ecuación exacta de Fisher:

$$
\begin{align*}
1 + \rho &= \frac{1 + r}{1 + \pi} \implies \rho = \frac{r - \pi}{1 + \pi} \approx r - \pi
\end{align*}
$$

Asimismo, en horizontes de `$T$` periodos, un flujo de ingresos `$(M_0, M_1, \dots, M_T)$` se evalúa mediante su **Valor Actual Neto (VAN)** `$VAN = \sum_{t=0}^{T} \frac{M_t}{(1+r)^t}$`, y un bono a perpetuidad que paga un cupón fijo `$C$` cada periodo tiene valor presente exacto igual a `$VP = C / r$` (Varian, 2014).

## Excedente del Consumidor, Variación Compensatoria y Variación Equivalente

Para medir en dinero cuánto gana o pierde un consumidor cuando el precio de un bien cambia de `$p_1^0$` a `$p_1^1$` (manteniendo `$p_2$` y `$W$` fijos, con utilidad inicial `$U_0 = v(p^0, W)$` y final `$U_1 = v(p^1, W)$` en este caso), se emplean tres medidas monetarias (Mas-Colell et al., 1995; Varian, 2014):

1. **Excedente del Consumidor , `$\Delta EC$`:** Es el área situada a la izquierda de la curva de demanda marshalliana entre `$p_1^0$` y `$p_1^1$`. Para una demanda lineal, se calcula exactamente mediante el área del trapecio correspondiente.
2. **Variación Compensatoria , `$VC$`:** Cantidad de dinero que habría que quitarle (o darle) al consumidor *después* del cambio de precio para devolverlo exactamente a su nivel de utilidad inicial `$U_0$`:
   $$
   \begin{align*}
   VC &= e(p^0, U_0) - e(p^1, U_0) = W - e(p^1, U_0)
   \end{align*}
   $$
   Geométricamente, corresponde al área a la izquierda de la demanda hicksiana evaluada en `$U_0$`.
3. **Variación Equivalente , `$VE$`:** Cantidad de dinero que habría que darle (o quitarle) al consumidor *antes* del cambio de precio para que alcance el nuevo nivel de utilidad `$U_1$` sin que cambien los precios:
   $$
   \begin{align*}
   VE &= e(p^0, U_1) - e(p^0, U_0) = e(p^0, U_1) - W
   \end{align*}
   $$
   Geométricamente, corresponde al área a la izquierda de la demanda hicksiana evaluada en `$U_1$`.

> **Intuición económica:** Cuando el precio cae , `$p_1^1 < p_1^0$`, y el bien es normal, la demanda marshalliana es más sensible que la hicksiana en `$U_0$` y menos que la hicksiana en `$U_1$`, por lo que siempre se cumple el ordenamiento estricto `$|VC| < |\Delta EC| < |VE|$`. Cuando el precio sube , `$p_1^1 > p_1^0$`, el ordenamiento de magnitudes se invierte , `$|VE| < |\Delta EC| < |VC|$`. Si las preferencias son **cuasilineales**, el efecto ingreso es nulo, las dos curvas hicksianas coinciden con la marshalliana y se cumple `$VC = \Delta EC = VE$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-16-excedente-vc-ve-light.svg" alt="Comparación geométrica de VC, Excedente del Consumidor y VE ante caída de precio" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-16-excedente-vc-ve-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comparación geométrica de VC, Excedente del Consumidor y VE ante caída de precio.</figcaption>
</figure>

> **Error común:** Calcular `$\Delta EC$` como si el consumidor siempre mantuviera constante su utilidad a lo largo de la demanda marshalliana. La demanda marshalliana mezcla sustitución e ingreso; únicamente las curvas hicksianas mantienen la utilidad constante y miden cambios de bienestar exactos (siendo `$VC$` y `$VE$` en este caso).

## Mini-glosario

- **Valor presente:** Equivalente monetario hoy de un flujo de ingresos o pagos futuros descontados por el factor `$(1+r)^t$`.
- **Variación compensatoria:** Ajuste monetario requerido tras un cambio de precios para restituir al consumidor su nivel de utilidad original.
- **Variación equivalente:** Ajuste monetario hipotético a los precios originales que produciría el mismo cambio de utilidad que la variación de precios.

> **Siguiente clase:** Antes de iniciar la Unidad 3 (Clase 13), consolidaremos toda la Teoría del Consumidor en la Práctica 01 con ejercicios resueltos paso a paso del programa oficial.
