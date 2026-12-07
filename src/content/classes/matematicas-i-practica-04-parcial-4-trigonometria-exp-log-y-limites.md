---
title: "Práctica 04 (Parcial 4): Trascendentes, Límites y Continuidad"
course: "matematicas-i"
order: 18
classType: "practica"
description: "Práctica del Parcial 4 (U3.5 a U4.5) con funciones trascendentes, límites trigonométricos, asíntotas y continuidad."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 4: Trigonométricas y Límites"]
---

## Lista de ejercicios

Prepara el **Parcial 4** (desde Funciones trigonométricas hasta Límites infinitos y al infinito) integrando las gráficas de Zill Cap. 1 y Cap. 2.

### Bloque 1: Trigonometría, Inversas, Exponenciales y Logaritmos

> **Consejo de parcial:** Al evaluar `$\arctan(\tan \theta)$` o `$\arcsin(\sin \theta)$`, verifica primero si `$\theta$` cae dentro del rango principal de la función inversa.

1. **(Ejemplo resuelto — Composición trigonométrica inversa):** Evalúe `$\tan(\arcsin(1/4))$` y `$\arctan(\tan(3\pi/4))$` (Zill & Wright, 2011).
2. **(Problema independiente — Ecuación logarítmica y crecimiento):**
   a) Resuelva `$\ln 2 + \ln(4x - 1) = \ln(2x + 5)$`.
   b) Un cultivo bacteriano `$P(t) = P_0 e^{kt}$` se duplica en `$2$` horas. Halle el tiempo necesario para que crezca `$20$` veces su tamaño inicial.

### Bloque 2: Límites, Emparedado, Asíntotas y Continuidad

> **Consejo de parcial:** Cuando un límite al infinito contiene `$\sqrt{x^2 + c}$` y `$x \to -\infty$`, sustituye `$\sqrt{x^2} = |x| = -x$` para no errar el signo.

3. **(Ejemplo resuelto — Asíntotas horizontales duales):** Halle las asíntotas horizontales de `$f(x) = \frac{5x}{\sqrt{x^2 + 4}}$` (Zill & Wright, 2011).
4. **(Ejercicio guiado — Continuidad por tramos y TVI):**
   a) Determine `$k$` para que `$f(x) = kx + 1$` si `$x \le 3$` y `$f(x) = 2 - kx$` si `$x > 3$` sea continua en `$x = 3$`.
   b) Demuestre que `$x^5 + 3x - 1 = 0$` tiene al menos una raíz en `$[-1, 1]$`.
   *Pista: Evalúa en los extremos y aplica el Teorema del Valor Intermedio.*
5. **(Verdadero, Falso o Incierto — Justificación sobre límites):** Indique si cada afirmación es verdadera o falsa y justifique:
   a) Si $\lim_{x \to a} f(x)$ existe, entonces $f(a)$ está definido.
   b) $\ln(A + B) = \ln A + \ln B$ para todo $A, B > 0$.
6. **(Aplicación financiera — Capitalización continua):** ¿A qué tasa nominal anual $r$ con capitalización continua se triplica un capital en $11$ años? (Use $\ln 3 \approx 1.0986$).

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
a) `$\ln(8x - 2) = \ln(2x + 5) \implies 8x - 2 = 2x + 5 \implies x = \frac{7}{6}$` (válido pues `$4(7/6) - 1 > 0$`).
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
b) `$g(x) = x^5 + 3x - 1$` es polinomial (continua en `$[-1, 1]$`), `$g(-1) = -5 < 0$` y `$g(1) = 3 > 0$`. Por el Teorema del Valor Intermedio existe `$c \in (-1, 1)$` con `$g(c) = 0$`.

### Solución 5
a) **Falsa.** El límite solo depende del comportamiento en un entorno perforado $0 < |x - a| < \delta$. Por ejemplo, $\lim_{x \to 0} \frac{\sin x}{x} = 1$, aunque la función no está definida en $x = 0$.
b) **Falsa.** La identidad correcta es $\ln(AB) = \ln A + \ln B$. Contraejemplo: $\ln(1 + 1) = \ln 2 \ne \ln 1 + \ln 1 = 0$.

### Solución 6
Partimos de $3P = P e^{11r} \implies 3 = e^{11r}$. Tomando logaritmo natural:
$$
11r = \ln 3 \implies r = \frac{\ln 3}{11} \approx \frac{1.0986}{11} \approx 0.0999 \approx 10\% \text{ anual}
$$

## Ejercicios Reto Adicionales

1. **Reto 1 (Límite trigonométrico con cambio de variable):** Calcule $\lim_{x \to 0} \dfrac{1 - \cos(4x)}{x^2}$.
   - **Solución:** Multiplicamos numerador y denominador por el conjugado $1 + \cos(4x)$:
     $$
     \lim_{x \to 0} \frac{1 - \cos^2(4x)}{x^2\big(1 + \cos(4x)\big)} = \lim_{x \to 0} \frac{\sin^2(4x)}{x^2\big(1 + \cos(4x)\big)} = \lim_{x \to 0} 16\left(\frac{\sin(4x)}{4x}\right)^2 \frac{1}{1 + \cos(4x)} = 16(1)^2 \frac{1}{2} = 8
     $$

2. **Reto 2 (Demostración $\varepsilon$-$\delta$):** Demuestre formalmente que $\lim_{x \to 2} (4x - 3) = 5$.
   - **Solución:** Dado $\varepsilon > 0$, queremos $|(4x - 3) - 5| = |4x - 8| = 4|x - 2| < \varepsilon$. Elegimos $\delta = \frac{\varepsilon}{4} > 0$. Así, si $0 < |x - 2| < \delta$, entonces:
     $$
     |(4x - 3) - 5| = 4|x - 2| < 4\left(\frac{\varepsilon}{4}\right) = \varepsilon
     $$
     lo cual completa la prueba.
