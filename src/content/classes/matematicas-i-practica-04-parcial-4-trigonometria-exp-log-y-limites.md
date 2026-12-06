---
title: "Práctica 04 (Parcial 4): Trascendentes, Límites y Continuidad"
course: "matematicas-i"
order: 13
classType: "practica"
description: "Práctica del Parcial 4 (U3.5 a U4.5) con funciones trascendentes, límites trigonométricos, asíntotas y continuidad."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 4: Trigonométricas y Límites"]
---

## Lista de ejercicios

Prepara el **Parcial 4** (desde Funciones trigonométricas hasta Límites infinitos y al infinito) integrando las gráficas de Zill Cap. 1 y Cap. 2.

### Bloque 1: Trigonometría, Inversas, Exponenciales y Logaritmos

> **Exam tip:** Al evaluar `$\arctan(\tan \theta)$` o `$\arcsin(\sin \theta)$`, verifica primero si `$\theta$` cae dentro del rango principal de la función inversa.

1. **(Ejemplo resuelto — Composición trigonométrica inversa, Zill Sec. 1.5):** Evalúe `$\tan(\arcsin(1/4))$` y `$\arctan(\tan(3\pi/4))$`.
2. **(Problema independiente — Ecuación logarítmica y crecimiento):**
   a) Resuelva `$\ln 2 + \ln(4x - 1) = \ln(2x + 5)$`.
   b) Un cultivo bacteriano `$P(t) = P_0 e^{kt}$` se duplica en `$2$` horas. Halle el tiempo necesario para que crezca `$20$` veces su tamaño inicial.

### Bloque 2: Límites, Emparedado, Asíntotas y Continuidad

> **Exam tip:** Cuando un límite al infinito contiene `$\sqrt{x^2 + c}$` y `$x \to -\infty$`, sustituye `$\sqrt{x^2} = |x| = -x$` para no errar el signo.

3. **(Ejemplo resuelto — Asíntotas horizontales duales, Zill Sec. 2.5):** Halle las asíntotas horizontales de `$f(x) = \frac{5x}{\sqrt{x^2 + 4}}$`.
4. **(Ejercicio guiado — Continuidad por tramos y TVI):**
   a) Determine `$k$` para que `$f(x) = kx + 1$` si `$x \le 3$` y `$f(x) = 2 - kx$` si `$x > 3$` sea continua en `$x = 3$`.
   b) Demuestre que `$x^5 + 3x - 1 = 0$` tiene al menos una raíz en `$[-1, 1]$`.
   *Pista: Evalúa en los extremos y aplica el Teorema del Valor Intermedio.*

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/emparedado-asintotas-light.svg" alt="Panel doble: x²·sen(1/x) comprimida entre ±x² y asíntotas horizontales y = ±5." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/emparedado-asintotas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: gráficas de referencia del Parcial 4 (emparedado y límites al infinito).</figcaption>
</figure>

## Solucionario y Guía Analítica Paso a Paso

Revisa cada demostración y el manejo exacto de dominios y signos.

### Solución 1
- Sea `$t = \arcsin(1/4) \in (0, \pi/2)$` con `$\sin t = 1/4$`. Por Pitágoras, `$\cos t = \frac{\sqrt{15}}{4}$`, luego `$\tan(\arcsin(1/4)) = \frac{1}{\sqrt{15}} = \frac{\sqrt{15}}{15}$`.
- Como `$3\pi/4 \notin (-\pi/2, \pi/2)$`, primero evaluamos `$\tan(3\pi/4) = -1$`, y luego `$\arctan(-1) = -\frac{\pi}{4}$`.

### Solución 2
a) `$\ln(8x - 2) = \ln(2x + 5) \implies 8x - 2 = 2x + 5 \implies x = \frac{7}{6}$` (válido pues `$4(7/6) - 1 > 0$`—.
b) `$2P_0 = P_0 e^{2k} \implies k = \frac{\ln 2}{2}$`. Para `$20P_0 = P_0 e^{kt}$`, se obtiene `$t = \frac{2\ln 20}{\ln 2} \approx 8.64$` horas.

### Solución 3
Dividiendo numerador y denominador por `$\sqrt{x^2} = |x|$`:

$$
\lim_{x \to \infty} \frac{5x}{x\sqrt{1 + 4/x^2}} = 5, \qquad \lim_{x \to -\infty} \frac{5x}{-x\sqrt{1 + 4/x^2}} = -5 \tag{M1-13.1}
$$

Así, `$y = 5$` y `$y = -5$` son las dos asíntotas horizontales.

> **Errores frecuentes:** Simplificar `$\sqrt{x^2} = x$` para todo real, perdiendo la asíntota `$y = -5$`.

### Solución 4
a) Igualando límites laterales en `$x = 3$`: `$3k + 1 = 2 - 3k \implies 6k = 1 \implies k = \frac{1}{6}$`.
b) `$g(x) = x^5 + 3x - 1$` es polinomial (continua en `$[-1, 1]$`—, `$g(-1) = -5 < 0$` y `$g(1) = 3 > 0$`. Por el Teorema del Valor Intermedio existe `$c \in (-1, 1)$` con `$g(c) = 0$`.

## Rúbrica de autoevaluación

| Criterio | Peso | Indicador de Logro Esperado |
| :--- | :--- | :--- |
| Funciones trascendentes | 30% | Respeta rangos principales de inversas y dominios logarítmicos |
| Límites y asíntotas | 35% | Maneja `$\sqrt{x^2} = \lvert x \rvert$` y límites trigonométricos |
| Continuidad y TVI | 20% | Verifica las tres condiciones de continuidad y aplica TVI |
| Presentación KaTeX | 15% | Pasos justificados y ordenados |
