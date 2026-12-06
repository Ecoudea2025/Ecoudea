---
title: "Práctica 02: Parcial 2 —L'Hôpital, Impropias y EDOs—"
course: "matematicas-iii"
order: 12
classType: "practica"
math: true
description: "Simulacro del Parcial 2: formas indeterminadas, regla de L'Hôpital, integrales impropias, EDOs separables, logística, lineales, campos direccionales y Euler."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-iii-5"
exam_patterns:
  - "Límites exponenciales indeterminados tipo 1^infinito y 0^0 vía logaritmos"
  - "Integrales impropias con discontinuidad interior o límites infinitos dobles"
  - "Resolución de EDO lineales, logística, retrato de fase y pasos de Euler"
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre desde **Unidad 1, temas 6 y 7 hasta Unidad 2 completa** —20%, Semana 7—: L'Hôpital, integrales impropias, EDOs separables, ecuación logística, EDOs lineales, campos direccionales y método de Euler.

### Ejercicio Modelo Resuelto (Integral Impropia con Discontinuidad Interior)

Determine si `$\int_0^3 \frac{dx}{(x - 1)^{2/3}}$` converge o diverge.

1. **Detectar asíntota interior**: en `$x = 1 \in (0, 3)$` el integrando diverge, luego debemos partir la integral en `$x = 1$`.
2. **Evaluar ambos límites**:

$$
\lim_{t\to 1^-} \int_0^t (x - 1)^{-2/3}\,dx + \lim_{s\to 1^+} \int_s^3 (x - 1)^{-2/3}\,dx = 3(0 - (-1)) + 3(2^{1/3} - 0) = 3 + 3\sqrt[3]{2}.
$$

Como ambos límites son finitos, la integral **converge** a `$3 + 3\sqrt[3]{2}$`.

> **Exam tip:** Nunca evalúes `$\big[F(x)\big]_a^b$` de forma directa si hay una asíntota vertical dentro de `$(a, b)$`. Partir en la discontinuidad es obligatorio para detectar divergencias ocultas.

## Problemas Propuestos

Resuelve cada problema detallando los límites laterales o factores integrantes antes de revisar el solucionario.

### Problema 1: L'Hôpital en Capitalización Continua y Límites

Calcule `$\lim_{x\to 0^+} (1 + 3x)^{2/x}$` y `$\lim_{x\to \infty} x \ln\left(1 + \frac{r}{x}\right)$`.

### Problema 2: Integral Impropia de Cola Larga y Valor Presente Perpetuo

Evalúe `$\int_0^\infty (t + 2)e^{-0.5t}\,dt$` usando integración por partes y regla de L'Hôpital en el límite superior.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p02-impropia-lhopital-light.svg" alt="Integral impropia convergente de (t+2)e^(-0.5t) con área total I = 8." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p02-impropia-lhopital-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: función (t + 2)e^(−0.5t) sobre [0, ∞) cuya integral impropia converge exactamente a I = 8.</figcaption>
</figure>

### Problema 3: EDO Lineal con Término Transitorio

Resuelva el problema con valor inicial `$x \frac{dy}{dx} + 2y = 3$`, `$y(1) = 4$` para `$x > 0$`, e identifique el comportamiento cuando `$x \to \infty$`.

### Problema 4: Retrato de Fase, Logística y Método de Euler

Considere la EDO autónoma `$\frac{dy}{dx} = y(4 - y)$`. Trace su retrato de fase, clasifique los puntos críticos y use dos pasos del método de Euler con `$h = 0.2$` para aproximar `$y(0.4)$` partiendo de `$y(0) = 1$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p02-logistica-euler-light.svg" alt="Ecuación logística dy/dx = y(4-y) comparando solución exacta y Euler h = 0.2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p02-logistica-euler-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: campo de direcciones de dy/dx = y(4 − y), solución exacta con atractor y = 4 y poligonal de Euler para h = 0.2.</figcaption>
</figure>

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: Para `$L_1 = \lim_{x\to 0^+} \frac{2\ln(1+3x)}{x}$`, por L'Hôpital resulta `$\lim_{x\to 0^+} \frac{6}{1+3x} = 6$`, luego el límite original es `$e^6$`. Para `$L_2$`, reescribiendo como `$\lim_{x\to\infty} \frac{\ln(1+r/x)}{1/x}$` y derivando ambos términos respecto a `$x$` se obtiene `$r$`.
- **Problema 2**: Una antiderivada de `$(t + 2)e^{-0.5t}$` es `$-2(t + 4)e^{-0.5t}$`. Evaluando entre `$0$` y `$b$`: `$\lim_{b\to\infty} \big[-2(b + 4)e^{-0.5b} + 8\big] = 8$`, pues por L'Hôpital `$\lim_{b\to\infty} \frac{b+4}{e^{0.5b}} = 0$`.
- **Problema 3**: Dividiendo entre `$x$` resulta `$y' + \frac{2}{x}y = \frac{3}{x}$`. El factor integrante es `$\mu(x) = e^{\int \frac{2}{x}dx} = x^2$`. Multiplicando: `$\frac{d}{dx}[x^2 y] = 3x \implies x^2 y = \frac{3}{2}x^2 + C \implies y(x) = \frac{3}{2} + \frac{C}{x^2}$`. Con `$y(1) = 4$` queda `$C = \frac{5}{2}$`, y cuando `$x \to \infty$`, el término transitorio `$\frac{5}{2x^2} \to 0$` dejando `$y \to \frac{3}{2}$`.
- **Problema 4**: Los puntos críticos son `$y = 0$` —repelente, pues `$y' < 0$` para `$y < 0$` y `$y' > 0$` en `$(0, 4)$`— y `$y = 4$` —atractor, pues `$y' > 0$` en `$(0, 4)$` y `$y' < 0$` para `$y > 4$`—. Con Euler: `$y_1 = 1 + 0.2\big(1(4 - 1)\big) = 1.6$`; `$y_2 = 1.6 + 0.2\big(1.6(4 - 1.6)\big) = 1.6 + 0.768 = 2.368$`.

> **Errores frecuentes:** Olvidar normalizar el coeficiente de `$y'$` a `1` antes de calcular el factor integrante `$\mu(x) = e^{\int P(x)\,dx}$`, o usar `$\lim_{b\to\infty}$` sin comprobar si una discontinuidad interior invalida la integral.

## Rúbrica de autoevaluación

| Criterio | Nivel Esperado |
| :--- | :--- |
| L'Hôpital e impropias | Reduce formas exponenciales con `$\ln$` y parte integrales en asíntotas interiores |
| EDO lineales y logística | Normaliza `$y' + P(x)y = f(x)$`, aplica factor integrante y halla `$C$` |
| Análisis cualitativo y Euler | Clasifica atractores/repelentes y ejecuta iteraciones `$y_{n+1} = y_n + hF(x_n, y_n)$` |
