---
title: "Práctica 04: Parcial 4 —Taylor, Binomial e Integrales Dobles—"
course: "matematicas-iii"
order: 19
classType: "practica"
math: true
description: "Simulacro del Parcial 4: series de Taylor y Maclaurin, serie binomial, integrales iteradas, inversión de orden, polares, probabilidad y economía."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-iii-10"
exam_patterns:
  - "Aproximación de funciones e integrales no elementales con Taylor y cota de Lagrange"
  - "Inversión del orden de integración en regiones Tipo I y Tipo II"
  - "Cambio a coordenadas polares y cálculo de probabilidades conjuntas"
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre desde **Unidad 3, temas 9 y 10 hasta Unidad 4 completa** —30%, Semana 16—: series de Taylor y Maclaurin, serie binomial, integrales iteradas, integrales dobles, coordenadas polares y aplicaciones a probabilidad y economía.

### Ejercicio Modelo Resuelto (Probabilidad Conjunta sobre Región Triangular)

Sea `$f(x, y) = k(x + y)$` una densidad conjunta sobre `$R = \{(x, y) : 0 \le x \le 1, \; 0 \le y \le x\}$`. Halle `$k$` y `$P(Y \le 0.5)$`.

1. **Normalización**: `$\int_0^1 \int_0^x k(x + y)\,dy\,dx = k\int_0^1 \frac{3}{2}x^2\,dx = \frac{k}{2} = 1 \implies k = 2$`.
2. **Probabilidad `$P(Y \le 0.5)$`**: conviene integrar en Tipo II —primero `$x$` desde `$y$` hasta `$1$`, luego `$y$` de `$0$` a `$0.5$`—:

$$
P(Y \le 0.5) = \int_0^{0.5} \int_y^1 2(x + y)\,dx\,dy = \int_0^{0.5} (1 + 2y - 3y^2)\,dy = \big[y + y^2 - y^3\big]_0^{0.5} = 0.625.
$$

> **Consejo de parcial:** En integrales dobles sobre regiones con fronteras rectas y curvas, dibuja siempre `$R$` antes de fijar límites; elegir Tipo II o polares suele eliminar raíces cuadradas y particiones innecesarias.

## Problemas Propuestos

Resuelve cada ejercicio verificando el radio de convergencia de las series y dibujando las regiones de integración doble antes de consultar el solucionario.

### Problema 1: Polinomio de Taylor, Residuo de Lagrange y Serie Binomial

Halle los primeros cuatro términos no nulos de la serie de Maclaurin de `$f(x) = \frac{1}{\sqrt{1 + 2x}}$` mediante la serie binomial e indique su radio de convergencia. Además, aproxime `$\int_0^{0.5} e^{-x^2}\,dx$` con tres cifras decimales exactas.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p04-binomial-taylor-light.svg" alt="Serie binomial (1+2x)^(-1/2) comparada con P1(x) y P3(x)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p04-binomial-taylor-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: aproximación de (1 + 2x)^(−1/2) mediante los polinomios de Taylor P₁(x) y P₃(x) dentro de |x| < 0.5.</figcaption>
</figure>

### Problema 2: Inversión del Orden de Integración

Dibuje la región de integración y evalúe `$\int_0^1 \int_x^1 \sin(y^2)\,dy\,dx$` invirtiendo el orden de integración.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p04-triangulo-fubini-light.svg" alt="Triángulo R acotado por y = x, x = 0 y y = 1 para inversión de límites." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p04-triangulo-fubini-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: región triangular R y barrido horizontal 0 ≤ x ≤ y tras invertir el orden de integración.</figcaption>
</figure>

### Problema 3: Integral Doble en Coordenadas Polares

Evalúe `$\int_0^3 \int_0^{\sqrt{9 - x^2}} \sqrt{x^2 + y^2}\,dy\,dx$` cambiando a coordenadas polares.

### Problema 4: Aplicación Económica (Densidad Urbana y Valor Promedio)

Una ciudad circular de radio `$R = 4$` km tiene densidad poblacional `$D(r) = 1000 e^{-0.5r}$` habitantes por `$\text{km}^2$`. Calcule la población total `$P = \iint_C D(r)\,dA$` y la densidad promedio en la ciudad.

### Problema 5: Probabilidad Conjunta en Región Triangular

Sea `$f_{X,Y}(x, y) = k(x + y)$` sobre el cuadrado unitario `$[0, 1] \times [0, 1]$`. Halle `$k$` y calcule `$P(X + Y \le 1)$`.

### Problema 6: Regla del 70 y Polinomio de Taylor con Cota de Lagrange

Aproxime `$\ln(1 + 0.1)$` con el polinomio de Maclaurin de grado `2` y acote el error cometido mediante el residuo de Lagrange `$\lvert R_2(0.1) \rvert$`.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: Usando `$(1 + u)^{-1/2} = 1 - \frac{1}{2}u + \frac{3}{8}u^2 - \frac{5}{16}u^3 + \cdots$` con `$u = 2x$`: `$f(x) = 1 - x + \frac{3}{2}x^2 - \frac{5}{2}x^3 + \cdots$`, convergente para `$\lvert 2x \rvert < 1 \implies R = \frac{1}{2}$`. Para la integral: `$\int_0^{0.5} \left(1 - x^2 + \frac{x^4}{2!} - \frac{x^6}{3!}\right)dx = \left[x - \frac{x^3}{3} + \frac{x^5}{10} - \frac{x^7}{42}\right]_0^{0.5} \approx 0.5 - 0.0417 + 0.0031 - 0.0002 = 0.4612$`.
- **Problema 2**: La región `$0 \le x \le 1, \; x \le y \le 1$` equivale a `$0 \le y \le 1, \; 0 \le x \le y$`. Invirtiendo: `$\int_0^1 \int_0^y \sin(y^2)\,dx\,dy = \int_0^1 y \sin(y^2)\,dy = \left[-\frac{1}{2}\cos(y^2)\right]_0^1 = \frac{1 - \cos 1}{2} \approx 0.2298$`.
- **Problema 3**: La región corresponde al cuarto de disco en el primer cuadrante `$0 \le r \le 3$`, `$0 \le \theta \le \frac{\pi}{2}$`. Cambiando a polares: `$\int_0^{\pi/2} \int_0^3 r \cdot r\,dr\,d\theta = \frac{\pi}{2}\left[\frac{r^3}{3}\right]_0^3 = \frac{9\pi}{2}$`.
- **Problema 4**: En polares: `$P = \int_0^{2\pi} \int_0^4 1000 e^{-0.5r} r\,dr\,d\theta = 2000\pi \big[-2(r + 2)e^{-0.5r}\big]_0^4 = 2000\pi(4 - 12e^{-2}) \approx 14\,929$` habitantes. Dividiendo entre el área `$\pi R^2 = 16\pi$`, la densidad promedio es `$\frac{2000\pi(4 - 12e^{-2})}{16\pi} = 125(4 - 12e^{-2}) \approx 297$` hab/`$\text{km}^2$`.
- **Problema 5**: `$\int_0^1 \int_0^1 (x + y)\,dy\,dx = \int_0^1 (x + \frac{1}{2})\,dx = 1 \implies k = 1$`. Luego `$P(X + Y \le 1) = \int_0^1 \int_0^{1-x} (x + y)\,dy\,dx = \int_0^1 \left[x(1-x) + \frac{(1-x)^2}{2}\right]dx = \frac{1}{3}$`.
- **Problema 6**: `$P_2(x) = x - \frac{x^2}{2} \implies P_2(0.1) = 0.1 - 0.005 = 0.095$`. Con `$f'''(c) = \frac{2}{(1+c)^3} \le 2$` en `$[0, 0.1]$`: `$\lvert R_2(0.1) \rvert \le \frac{2}{3!}(0.1)^3 = \frac{1}{3000} \approx 3.33 \times 10^{-4}$`.

> **Errores frecuentes:** Olvidar el factor jacobiano `$r$` al pasar de `$dy\,dx$` a `$r\,dr\,d\theta$`, u omitir la factorización previa al aplicar la serie binomial con coeficiente distinto de `1`.

## Ejercicios Reto Adicionales

### Reto 1: Volumen entre Dos Superficies
Halle el volumen del sólido acotado por abajo por el paraboloide `$z = x^2 + y^2$` y por arriba por `$z = 8 - x^2 - y^2$` usando coordenadas polares.

### Reto 2: Límite de Integrales vía Taylor
Use series de Maclaurin para evaluar `$\lim_{x\to 0} \frac{e^{x^2} - 1 - x^2}{x^4}$` sin aplicar cuatro veces L'Hôpital.

### Solucionario de Retos
- **Reto 1**: Intersección: `$x^2 + y^2 = 8 - x^2 - y^2 \implies r^2 = 4 \implies r = 2$`. Volumen: `$\int_0^{2\pi}\int_0^2 (8 - 2r^2)r\,dr\,d\theta = 2\pi\big[4r^2 - \frac{r^4}{2}\big]_0^2 = 2\pi(16 - 8) = 16\pi$`.
- **Reto 2**: `$e^{x^2} = 1 + x^2 + \frac{x^4}{2} + \frac{x^6}{6} + \cdots$`, luego `$\frac{e^{x^2} - 1 - x^2}{x^4} = \frac{1}{2} + \frac{x^2}{6} + \cdots \to \frac{1}{2}$`.
