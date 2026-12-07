---
title: "Práctica 05 (Parcial 5): Derivadas y Aplicaciones"
course: "matematicas-i"
order: 19
classType: "practica"
description: "Taller integrador tipo parcial UdeA con ejemplos resueltos, problemas guiados, solucionario completo y ejercicios reto."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 5: Derivadas y Optimización"]
---

## Lista de ejercicios

Resuelve cada bloque avanzando desde el ejemplo resuelto hacia el ejercicio guiado y el problema independiente.

### Bloque 1: Límites, Indeterminaciones y Continuidad

> **Consejo de parcial:** Antes de factorizar o aplicar L'Hôpital, evalúa mentalmente el cociente para confirmar si realmente es `$0/0$` o `$\infty/\infty$`. Si el numerador es distinto de cero y el denominador es cero, el límite no existe.

1. **(Ejemplo resuelto — Racionalización y hueco):** Evalúe `$\lim_{x \to 4} \frac{\sqrt{x} - 2}{x^2 - 16}$` e identifique el tipo de discontinuidad en `$x = 4$`.

2. **(Ejercicio guiado — Continuidad por tramos):** Determine los valores de `$a$` y `$b$` para que la función sea continua en todo `$\mathbb{R}$`:
   *Pista: Iguala los límites laterales en `$x = 1$` y en `$x = 3$`.*

   $$
   f(x) = \begin{cases} x + 4, & x \le 1 \\ ax + b, & 1 < x \le 3 \\ 3x - 8, & x > 3 \end{cases} \tag{M1-14.1}
   $$

3. **(Problema independiente — Límites trigonométricos y al infinito):** Calcule:
   a) `$\lim_{x \to 0} \frac{\sin(5x)}{3x}$`
   b) `$\lim_{x \to -\infty} \frac{4x + 1}{\sqrt{x^2 + 1}}$`

### Bloque 2: La Derivada y Reglas de Derivación

> **Consejo de parcial:** En derivación implícita, marca cada término que contenga `$y$` antes de derivar para no olvidar multiplicar por `$\frac{dy}{dx}$`.

4. **(Ejemplo resuelto — Recta tangente):** Encuentre la ecuación de la recta tangente a `$f(x) = \sqrt{x - 1}$` en `$x = 5$`.

5. **(Ejercicio guiado — Derivación implícita):** Halle `$\frac{dy}{dx}$` para la curva `$x^3 + y^3 = 3xy$` y evalúe la pendiente en el punto `$\left(\frac{3}{2}, \frac{3}{2}\right)$`.
   *Pista: Aplica regla del producto en el término `$3xy$`.*

6. **(Problema independiente — Regla de la cadena y logarítmica):** Derive y simplifique:
   a) `$y = \ln\left(x\sqrt{4x - 1}\right)$`
   b) `$y = x^{\sqrt{x}}$` para `$x > 0$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/descartes-cubica-light.svg" alt="Panel doble: Hoja de Descartes x³+y³=3xy con tangente en (3/2, 3/2) y función cúbica con máximo, inflexión y mínimo." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/descartes-cubica-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: derivación implícita en la Hoja de Descartes y análisis completo de la cúbica.</figcaption>
</figure>

### Bloque 3: Análisis Gráfico, L'Hôpital y Optimización

> **Consejo de parcial:** En optimización económica sobre intervalos abiertos como `$(0, \infty)$`, verifica siempre la condición de segundo orden `$(f''(c))$` o el cambio de signo de `$f'$` para garantizar que el punto crítico es un máximo o mínimo real.

7. **(Ejemplo resuelto — L'Hôpital $1^\infty$):** Calcule `$\lim_{x \to \infty} \left(1 - \frac{3}{x}\right)^{2x}$`.

8. **(Ejercicio guiado — Análisis completo con primera y segunda derivada):** Para `$f(x) = x^3 - 3x^2 - 9x + 2$`, halle los números críticos, los intervalos de crecimiento y decrecimiento, la concavidad y el punto de inflexión.
   *Pista: Factoriza `$f'(x) = 3(x + 1)(x - 3)$` y resuelve `$f''(x) = 0$`.*

9. **(Problema independiente — Optimización económica y física):**
   a) Un granjero desea cercar un terreno rectangular de `$1500\text{ m}^2$` y dividirlo en dos partes iguales mediante una cerca paralela a dos lados. Halle las dimensiones que minimizan la cantidad total de cerca.
   b) Una firma enfrenta la demanda inversa `$p(q) = 120 - 2q$` y costo total `$C(q) = 100 + 20q + 0.5q^2$`. Determine el nivel de producción `$q^*$` que maximiza el beneficio y compruebe que `$I'(q^*) = C'(q^*)$`.

### Bloque 4: Diferenciales y Método de Newton

10. **(Problema independiente):**
    a) Use la linealización de `$f(x) = \sqrt{x + 1}$` en `$a = 3$` para aproximar `$\sqrt{3.95}$`.
    b) Aplique dos iteraciones del método de Newton a `$f(x) = x^3 - x + 1$` partiendo de `$x_0 = -1.5$`.

## Solucionario y Guía Analítica Paso a Paso

A continuación se presenta el desarrollo algebraico completo de los diez puntos propuestos junto con las alertas sobre errores frecuentes.

### Solución 1

Al sustituir `$x = 4$` resulta `$0/0$`. Multiplicando por el conjugado `$\sqrt{x} + 2$` y factorizando `$x^2 - 16 = (x - 4)(x + 4)$`:

$$
\begin{align*} \lim_{x \to 4} \frac{\sqrt{x} - 2}{x^2 - 16} &= \lim_{x \to 4} \frac{(\sqrt{x} - 2)(\sqrt{x} + 2)}{(x - 4)(x + 4)(\sqrt{x} + 2)} \\ &= \lim_{x \to 4} \frac{x - 4}{(x - 4)(x + 4)(\sqrt{x} + 2)} = \frac{1}{8 \cdot 4} = \frac{1}{32} \end{align*} \tag{M1-14.2}
$$

Como el límite existe finito pero `$f(4)$` no está definido, `$f$` presenta una **discontinuidad removible (hueco)** en `$\left(4, \frac{1}{32}\right)$`.

### Solución 2

Para continuidad en `$x = 1$` se exige `$\lim_{x \to 1^-} f(x) = \lim_{x \to 1^+} f(x)$`, esto es `$1 + 4 = a(1) + b \implies a + b = 5$`. Para continuidad en `$x = 3$` se exige `$a(3) + b = 3(3) - 8 \implies 3a + b = 1$`. Restando ambas ecuaciones: `$2a = -4 \implies a = -2$`, de donde `$b = 7$`.

> **Errores frecuentes:** Olvidar verificar la segunda frontera `$(x = 3)$` o invertir el signo al restar las dos ecuaciones lineales.

### Solución 3

a) Mediante el cambio `$t = 5x$` y factorizando `$\frac{5}{3}$`, el límite se reduce a `$\frac{5}{3} \lim_{t \to 0} \frac{\sin t}{t} = \frac{5}{3}$`.
b) Para `$x < 0$`, `$\sqrt{x^2} = |x| = -x$`:

$$
\lim_{x \to -\infty} \frac{4x + 1}{\sqrt{x^2 + 1}} = \lim_{x \to -\infty} \frac{4x + 1}{-x\sqrt{1 + 1/x^2}} = \lim_{x \to -\infty} \frac{-4 - 1/x}{\sqrt{1 + 1/x^2}} = -4 \tag{M1-14.3}
$$

> **Errores frecuentes:** Escribir `$\sqrt{x^2} = x$` cuando `$x \to -\infty$`, obteniendo equivocadamente `$+4$` en lugar de `$-4$`.

### Solución 4

El punto de tangencia es `$(5, f(5)) = (5, 2)$`. La derivada es `$f'(x) = \frac{1}{2\sqrt{x - 1}}$`, de modo que `$m_{\text{tan}} = f'(5) = \frac{1}{4}$`. Por punto-pendiente: `$y - 2 = \frac{1}{4}(x - 5)$`, es decir `$y = \frac{1}{4}x + \frac{3}{4}$`.

### Solución 5

Derivando ambos lados respecto a `$x$`:

$$
\begin{align*} 3x^2 + 3y^2 \frac{dy}{dx} &= 3y + 3x \frac{dy}{dx} \\ \left(3y^2 - 3x\right)\frac{dy}{dx} &= 3y - 3x^2 \implies \frac{dy}{dx} = \frac{y - x^2}{y^2 - x} \end{align*} \tag{M1-14.4}
$$

Evaluando en `$\left(\frac{3}{2}, \frac{3}{2}\right)$`: `$\frac{3/2 - 9/4}{9/4 - 3/2} = \frac{-3/4}{3/4} = -1$`.

### Solución 6

a) Expandiendo con logaritmos antes de derivar `$(x > 1/4)$`: `$y = \ln x + \frac{1}{2}\ln(4x - 1)$`, luego `$y' = \frac{1}{x} + \frac{2}{4x - 1}$`.
b) Por derivación logarítmica, `$\ln y = \sqrt{x}\ln x$`. Derivando respecto a `$x$`, obtenemos `$\frac{y'}{y} = \frac{\ln x}{2\sqrt{x}} + \frac{1}{\sqrt{x}}$`, de donde:

$$
\frac{dy}{dx} = \frac{1}{2}x^{\sqrt{x} - \frac{1}{2}}(2 + \ln x) \tag{M1-14.5}
$$

### Solución 7

Sea `$y = (1 - 3/x)^{2x}$`. Al tomar logaritmo natural, `$\ln y = \frac{2\ln(1 - 3/x)}{1/x}$`, que tiene forma `$0/0$` cuando `$x \to \infty$`. Aplicando L'Hôpital:

$$
\lim_{x \to \infty} \ln y = \lim_{x \to \infty} \frac{2 \cdot \frac{3/x^2}{1 - 3/x}}{-1/x^2} = \lim_{x \to \infty} \frac{-6}{1 - 3/x} = -6 \tag{M1-14.6}
$$

Por continuidad de la exponencial, el límite buscado es `$e^{-6}$`.

### Solución 8

Derivamos: `$f'(x) = 3x^2 - 6x - 9 = 3(x + 1)(x - 3)$` y `$f''(x) = 6x - 6 = 6(x - 1)$`.

* **Números críticos:** `$x = -1$` y `$x = 3$`.

* **Monotonía:** `$f'(x) > 0$` en `$(-\infty, -1) \cup (3, \infty)$` (creciente) y `$f'(x) < 0$` en `$(-1, 3)$` (decreciente). Luego `$f(-1) = 7$` es máximo relativo y `$f(3) = -25$` es mínimo relativo.

* **Concavidad e inflexión:** `$f''(x) < 0$` en `$(-\infty, 1)$` (cóncava hacia abajo) y `$f''(x) > 0$` en `$(1, \infty)$` (cóncava hacia arriba). El punto de inflexión es `$(1, -9)$`.

### Solución 9

a) Sea `$x$` la longitud horizontal y `$y$` el ancho con tres cercas verticales: `$L = 2x + 3y$` sujeto a `$xy = 1500$`. Sustituyendo `$y = 1500/x$` resulta `$L(x) = 2x + \frac{4500}{x}$` en `$(0, \infty)$`. Igualando `$L'(x) = 2 - \frac{4500}{x^2} = 0$` se obtiene `$x = 15\sqrt{10}\text{ m}$` y `$y = 10\sqrt{10}\text{ m}$`. Como `$L''(x) = \frac{9000}{x^3} > 0$`, corresponde al mínimo absoluto `$(L_{\min} = 60\sqrt{10}\text{ m})$`.
b) El beneficio es `$\Pi(q) = I(q) - C(q) = -2.5q^2 + 100q - 100$`. La C.P.O. `$\Pi'(q) = -5q + 100 = 0$` entrega `$q^* = 20$` unidades. En efecto, `$I'(20) = 120 - 4(20) = 40$` coincide con `$C'(20) = 20 + 20 = 40$`, y `$\Pi''(20) = -5 < 0$` confirma el máximo.

### Solución 10

a) Con `$f(3) = 2$` y `$f'(3) = \frac{1}{2\sqrt{4}} = \frac{1}{4}$`, la linealización es `$L(x) = 2 + \frac{1}{4}(x - 3)$`. Evaluando en `$x = 3.95$` `$(\Delta x = -0.05)$`: `$\sqrt{3.95} \approx 2 - \frac{0.05}{4} = 1.9875$`.
b) La fórmula iterativa simplificada es `$x_{n+1} = \frac{2x_n^3 - 1}{3x_n^2 - 1}$`. Partiendo de `$x_0 = -1.5$` se obtiene `$x_1 = \frac{-7.75}{5.75} \approx -1.3478$` y, en la segunda iteración, `$x_2 \approx -1.3252$`.

## Ejercicios Reto Adicionales

1. **Reto 1 (Elasticidad precio de la demanda):** Dada la función de demanda $q(p) = 500 e^{-0.02p}$, calcule la elasticidad precio $\eta(p) = \dfrac{p}{q}\dfrac{dq}{dp}$ y determine el precio $p^*$ donde la demanda es de elasticidad unitaria ($|\eta| = 1$), es decir, donde se maximiza el ingreso total $I(p) = p \cdot q(p)$.
   - **Solución:** Derivamos $q'(p) = 500(-0.02)e^{-0.02p} = -0.02\,q(p)$. Sustituyendo en la fórmula de elasticidad:
     $$
     \eta(p) = \frac{p}{q(p)}\big(-0.02\,q(p)\big) = -0.02\,p
     $$
     La elasticidad es unitaria cuando $|-0.02\,p| = 1 \implies p^* = \frac{1}{0.02} = 50$. En ese punto, $I'(50) = q(50) + 50\,q'(50) = 0$.

2. **Reto 2 (Indeterminación $0 \cdot \infty$ y $0^0$ con L'Hôpital):** Calcule $\lim_{x \to 0^+} x^x$.
   - **Solución:** Sea $y = x^x$ ($0^0$). Tomando logaritmo natural: $\ln y = x \ln x = \frac{\ln x}{1/x}$, que tiene forma $\frac{-\infty}{\infty}$ cuando $x \to 0^+$. Aplicamos L'Hôpital:
     $$
     \lim_{x \to 0^+} \ln y = \lim_{x \to 0^+} \frac{1/x}{-1/x^2} = \lim_{x \to 0^+} (-x) = 0
     $$
     Por continuidad de la función exponencial, $\lim_{x \to 0^+} x^x = e^0 = 1$.
