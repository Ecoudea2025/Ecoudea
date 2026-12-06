---
title: "Práctica 01: Parcial 1 —Newton, Análisis Gráfico y Optimización—"
course: "matematicas-ii"
order: 10
classType: "practica"
math: true
description: "Simulacro guiado del Parcial 1: método de Newton-Raphson, criterio de primera y segunda derivada, trazado completo y optimización económica."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-ii-3"
exam_patterns:
  - "Iteración de Newton-Raphson para hallar puntos de equilibrio no lineales"
  - "Reconstrucción gráfica a partir de tablas de signos de f' y f''"
  - "Optimización económica con restricción de dominio y prueba de segunda derivada"
interactive: true
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre la **Unidad 1, temas 1 a 6** —20%, Semana 4—: repaso de derivación, método de Newton, extremos, monotonía, concavidad, optimización económica y gráficas mediante cálculo.

### Ejercicio Modelo Resuelto (Lectura de Signos y Curva de Beneficio)

Una firma enfrenta demanda `$p(q) = 24 - 0.5q$` y costo total `$C(q) = \frac{1}{6}q^3 - 3q^2 + 20q + 15$` para `$q \in [0, 20]$`. Halle el nivel de producción que maximiza el beneficio `$\pi(q)$` y clasifique su concavidad.

1. **Función objetivo**: `$\pi(q) = (24 - 0.5q)q - \left(\frac{1}{6}q^3 - 3q^2 + 20q + 15\right) = -\frac{1}{6}q^3 + 2.5q^2 + 4q - 15$`.
2. **Condición de primer orden**: `$\pi'(q) = -0.5q^2 + 5q + 4 = 0 \implies q^2 - 10q - 8 = 0$`. La raíz positiva es `$q^* = 5 + \sqrt{33} \approx 10.74$`.
3. **Condición de segundo orden**: `$\pi''(q) = -q + 5$`. En `$q^* \approx 10.74$`, `$\pi''(10.74) = -5.74 < 0$`, luego `$q^*$` es un máximo estricto. Además, el punto de inflexión ocurre en `$q = 5$`, donde `$\pi$` pasa de rendimientos marginales crecientes a decrecientes.

> **Exam tip:** Verifica siempre los extremos del intervalo cerrado `$[a, b]$` en problemas de optimización económica. Si la raíz crítica cae fuera de `$[a, b]$`, el óptimo ocurre en una frontera.

## Problemas Propuestos

Resuelve cada ejercicio justificando todos los pasos analíticos y verificando las condiciones de existencia antes de consultar el solucionario.

### Problema 1: Método de Newton en Equilibrio de Mercado

La oferta y demanda de un bien cumplen `$S(p) = p^3 + p$` y `$D(p) = 20 - 2e^{0.2p}$`. Formule `$f(p) = p^3 + p + 2e^{0.2p} - 20 = 0$` y ejecute dos iteraciones del método de Newton comenzando en `$p_0 = 2$`.

> **Espacio para gráfica 1:** Gráfica en `style.py` basada en Zill & Wright, Fig. 4.10.1. Mostrar `$f(p)$` en `azul` sobre `$p \in [1.5, 3.0]$`, la recta tangente en `$p_0 = 2$` en `naranja` intersectando el eje horizontal en `$p_1$`, y la segunda recta tangente en `$p_1$` en `verde` acercándose a la raíz real `$p^* \approx 2.38$`.

### Problema 2: Reconstrucción Gráfica desde `$f'$` y `$f''$`

Bosqueje una curva continua `$f(x)$` en `$\mathbb{R}$` que satisfaga: `$f(0) = 2$`, `$f(2) = -2$`, `$f'(x) > 0$` en `$(-\infty, 0) \cup (2, \infty)$`, `$f'(x) < 0$` en `$(0, 2)$`, `$f''(x) < 0$` en `$(-\infty, 1)$` y `$f''(x) > 0$` en `$(1, \infty)$`, con `$\lim_{x\to -\infty} f(x) = -3$`.

> **Espacio para gráfica 2:** Gráfica en `style.py` mostrando el bosquejo completo de `$f(x)$` en `azul`, destacando el máximo local en `$(0, 2)$` en `verde`, el punto de inflexión en `$(1, 0)$` en `naranja`, el mínimo local en `$(2, -2)$` en `rojo`, y la asíntota horizontal `$y = -3$` discontinua a la izquierda.

### Problema 3: Incidencia de Impuesto Específico en Monopolio

Un monopolista enfrenta demanda `$p = 100 - 2q$` y costo `$C(q) = 20q + 150$`. El gobierno impone un impuesto de `$\$t$` por unidad producida. Determine la cantidad óptima `$q^*(t)$`, el precio `$p^*(t)$` y qué porcentaje del impuesto se traslada al consumidor.

### Problema 4: Análisis Completo de Función Racional con Asíntota Oblicua

Para `$f(x) = \frac{x^2 + 4}{x - 1}$`, determine dominio, asíntotas vertical y oblicua, intervalos de monotonía, extremos relativos y concavidad.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: `$f'(p) = 3p^2 + 1 + 0.4e^{0.2p}$`. En `$p_0 = 2$`: `$f(2) = 8 + 2 + 2e^{0.4} - 20 \approx -7.0164$` y `$f'(2) = 13 + 0.4e^{0.4} \approx 13.5967$`. Así, `$p_1 = 2 - \frac{-7.0164}{13.5967} \approx 2.5160$`. En la segunda iteración: `$f(2.5160) \approx 1.7510$` y `$f'(2.5160) \approx 20.652$`, dando `$p_2 \approx 2.4312$`.
- **Problema 2**: La función crece hasta un máximo relativo en `$(0, 2)$` con concavidad hacia abajo, cambia a concavidad hacia arriba en el punto de inflexión `$(1, 0)$`, alcanza un mínimo relativo en `$(2, -2)$` y vuelve a crecer indefinidamente; hacia `$-\infty$` se aplana por encima de `$y = -3$`.
- **Problema 3**: El beneficio con impuesto es `$\pi(q) = (100 - 2q)q - (20q + 150 + tq) = -2q^2 + (80 - t)q - 150$`. De `$\pi'(q) = -4q + 80 - t = 0$` se obtiene `$q^*(t) = 20 - \frac{t}{4}$` y `$p^*(t) = 60 + \frac{t}{2}$`. Dado que `$\frac{dp^*}{dt} = 0.5$`, el monopolista traslada exactamente el `50%` del impuesto al consumidor.
- **Problema 4**: Dominio `$x \neq 1$`. Dividiendo polinomios, `$f(x) = x + 1 + \frac{5}{x - 1}$`, luego tiene asíntota vertical `$x = 1$` y asíntota oblicua `$y = x + 1$`. Derivando: `$f'(x) = \frac{x^2 - 2x - 4}{(x - 1)^2} = 0$` en `$x = 1 \pm \sqrt{5}$`. Máximo relativo en `$x = 1 - \sqrt{5} \approx -1.24$` y mínimo relativo en `$x = 1 + \sqrt{5} \approx 3.24$`. Además, `$f''(x) = \frac{10}{(x - 1)^3}$`, cóncava hacia abajo en `$(-\infty, 1)$` y hacia arriba en `$(1, \infty)$`.

> **Errores frecuentes:** Confundir puntos donde `$f'(x) = 0$` con extremos cuando el signo de `$f'$` no cambia, o utilizar `$p_0$` en la fórmula de Newton donde `$f'(p_0) = 0$` provocando división por cero.

## Rúbrica de autoevaluación

| Criterio | Nivel Esperado |
| :--- | :--- |
| Newton-Raphson | Plantea `$f(x)=0$`, calcula `$f'(x)$` sin errores y ejecuta iteraciones estables |
| Análisis gráfico | Distingue correctamente intervalos de `$f'$` vs. `$f''$` y asíntotas oblicuas |
| Optimización económica | Verifica CPO, CSO y evalúa sensibilidad ante impuestos |


### Laboratorio de Práctica: Newton-Raphson

Verifica tus iteraciones de Newton-Raphson de forma interactiva:

<eco-lab model="newton-raphson" layout="3"></eco-lab>
