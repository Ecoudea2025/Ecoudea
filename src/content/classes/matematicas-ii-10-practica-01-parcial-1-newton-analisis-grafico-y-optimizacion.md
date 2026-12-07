---
title: "Práctica 01: Parcial 1 (Newton, Análisis Gráfico y Optimización)"
course: "matematicas-ii"
order: 14
classType: "practica"
math: true
description: "Simulacro guiado del Parcial 1: método de Newton-Raphson, criterio de primera y segunda derivada, trazado completo y optimización económica."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-ii-04a"
exam_patterns:
  - "Iteración de Newton-Raphson para hallar puntos de equilibrio no lineales"
  - "Reconstrucción gráfica a partir de tablas de signos de f' y f''"
  - "Optimización económica con restricción de dominio y prueba de segunda derivada"
interactive: true
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre la **Unidad 1 (Clases 01 a 04A)** (20%, Semana 4): repaso de derivación, método de Newton, extremos, monotonía, concavidad, optimización económica, trazado de curvas y antiderivadas.

### Ejercicio Modelo Resuelto (Lectura de Signos y Curva de Beneficio)

Una firma enfrenta demanda `$p(q) = 24 - 0.5q$` y costo total `$C(q) = \frac{1}{6}q^3 - 3q^2 + 20q + 15$` para `$q \in [0, 20]$`. Halle el nivel de producción que maximiza el beneficio `$\pi(q)$` y clasifique su concavidad.

1. **Función objetivo**: `$\pi(q) = (24 - 0.5q)q - \left(\frac{1}{6}q^3 - 3q^2 + 20q + 15\right) = -\frac{1}{6}q^3 + 2.5q^2 + 4q - 15$`.
2. **Condición de primer orden**: `$\pi'(q) = -0.5q^2 + 5q + 4 = 0 \implies q^2 - 10q - 8 = 0$`. La raíz positiva es `$q^* = 5 + \sqrt{33} \approx 10.74$`.
3. **Condición de segundo orden**: `$\pi''(q) = -q + 5$`. En `$q^* \approx 10.74$`, `$\pi''(10.74) = -5.74 < 0$`, luego `$q^*$` es un máximo estricto. Además, el punto de inflexión ocurre en `$q = 5$`, donde `$\pi$` pasa de rendimientos marginales crecientes a decrecientes.

> **Consejo de parcial:** Verifica siempre los extremos del intervalo cerrado `$[a, b]$` en problemas de optimización económica. Si la raíz crítica cae fuera de `$[a, b]$`, el óptimo ocurre en una frontera.

## Problemas Propuestos

Resuelve cada ejercicio justificando todos los pasos analíticos y verificando las condiciones de existencia antes de consultar el solucionario.

### Problema 1: Método de Newton en Equilibrio de Mercado

La oferta y demanda de un bien cumplen `$S(p) = p^3 + p$` y `$D(p) = 20 - 2e^{0.2p}$`. Formule `$f(p) = p^3 + p + 2e^{0.2p} - 20 = 0$` y ejecute dos iteraciones del método de Newton comenzando en `$p_0 = 2$`.

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 4.10.1). Mostrar `$f(p)$` en azul sobre `$p \in [1.5, 3.0]$`, la recta tangente en `$p_0 = 2$` en naranja intersectando el eje horizontal en `$p_1$`, y la segunda recta tangente en `$p_1$` en verde acercándose a la raíz real `$p^* \approx 2.38$`.

### Problema 2: Reconstrucción Gráfica desde `$f'$` y `$f''$`

Bosqueje una curva continua `$f(x)$` en `$\mathbb{R}$` que satisfaga: `$f(0) = 2$`, `$f(2) = -2$`, `$f'(x) > 0$` en `$(-\infty, 0) \cup (2, \infty)$`, `$f'(x) < 0$` en `$(0, 2)$`, `$f''(x) < 0$` en `$(-\infty, 1)$` y `$f''(x) > 0$` en `$(1, \infty)$`, con `$\lim_{x\to -\infty} f(x) = -3$`.

> **Espacio para gráfica 2:** Bosquejo completo de `$f(x)$` en azul, destacando el máximo local en `$(0, 2)$` en verde, el punto de inflexión en `$(1, 0)$` en naranja, el mínimo local en `$(2, -2)$` en rojo, y la asíntota horizontal `$y = -3$` discontinua a la izquierda.

### Problema 3: Incidencia de Impuesto Específico en Monopolio

Un monopolista enfrenta demanda `$p = 100 - 2q$` y costo `$C(q) = 20q + 150$`. El gobierno impone un impuesto de `$\$t$` por unidad producida. Determine la cantidad óptima `$q^*(t)$`, el precio `$p^*(t)$` y qué porcentaje del impuesto se traslada al consumidor.

### Problema 4: Análisis Completo de Función Racional con Asíntota Oblicua

Para `$f(x) = \frac{x^2 + 4}{x - 1}$`, determine dominio, asíntotas vertical y oblicua, intervalos de monotonía, extremos relativos y concavidad.

### Problema 5: Verdadero, Falso o Incierto (V/F/I) con Justificación

Indique si cada afirmación es verdadera, falsa o incierta y justifique brevemente:
1. Si `$f''(c) = 0$`, entonces `$(c, f(c))$` es necesariamente un punto de inflexión.
2. Si `$f$` tiene un único número crítico `$c$` en `$(0, \infty)$` donde `$f'(c) = 0$` y `$f''(c) > 0$`, entonces `$f(c)$` es el mínimo absoluto de `$f$` en `$(0, \infty)$`.

### Problema 6: Problema de Valor Inicial en Costo Marginal

El costo marginal de una planta es `$C'(q) = 0.09q^2 - 1.6q + 12$` y sus costos fijos son `$C(0) = 150$`. Halle la función de costo total `$C(q)$` y el costo de producir `$q = 10$` unidades.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: `$f'(p) = 3p^2 + 1 + 0.4e^{0.2p}$`. En `$p_0 = 2$`: `$f(2) = 8 + 2 + 2e^{0.4} - 20 \approx -7.0164$` y `$f'(2) = 13 + 0.4e^{0.4} \approx 13.5967$`. Así, `$p_1 = 2 - \frac{-7.0164}{13.5967} \approx 2.5160$`. En la segunda iteración: `$f(2.5160) \approx 1.7510$` y `$f'(2.5160) \approx 20.652$`, dando `$p_2 \approx 2.4312$`.
- **Problema 2**: La función crece hasta un máximo relativo en `$(0, 2)$` con concavidad hacia abajo, cambia a concavidad hacia arriba en el punto de inflexión `$(1, 0)$`, alcanza un mínimo relativo en `$(2, -2)$` y vuelve a crecer indefinidamente; hacia `$-\infty$` se aplana por encima de `$y = -3$`.
- **Problema 3**: El beneficio con impuesto es `$\pi(q) = (100 - 2q)q - (20q + 150 + tq) = -2q^2 + (80 - t)q - 150$`. De `$\pi'(q) = -4q + 80 - t = 0$` se obtiene `$q^*(t) = 20 - \frac{t}{4}$` y `$p^*(t) = 60 + \frac{t}{2}$`. Dado que `$\frac{dp^*}{dt} = 0.5$`, el monopolista traslada exactamente el `50%` del impuesto al consumidor.
- **Problema 4**: Dominio `$x \neq 1$`. Dividiendo polinomios, `$f(x) = x + 1 + \frac{5}{x - 1}$`, luego tiene asíntota vertical `$x = 1$` y asíntota oblicua `$y = x + 1$`. Derivando: `$f'(x) = \frac{x^2 - 2x - 4}{(x - 1)^2} = 0$` en `$x = 1 \pm \sqrt{5}$`. Máximo relativo en `$x = 1 - \sqrt{5} \approx -1.24$` y mínimo relativo en `$x = 1 + \sqrt{5} \approx 3.24$`. Además, `$f''(x) = \frac{10}{(x - 1)^3}$`, cóncava hacia abajo en `$(-\infty, 1)$` y hacia arriba en `$(1, \infty)$`.
- **Problema 5**: (1) **Falso**: en `$f(x) = x^4$`, `$f''(0) = 0$`, pero `$f''(x) = 12x^2 \ge 0$` no cambia de signo; `$(0, 0)$` es un mínimo absoluto. (2) **Verdadero**: por el Teorema del Único Número Crítico, un mínimo local único en un intervalo abierto es mínimo absoluto.
- **Problema 6**: Integrando `$C(q) = 0.03q^3 - 0.8q^2 + 12q + K$`. Con `$C(0) = 150$` obtenemos `$K = 150$`. Así, `$C(10) = 30 - 80 + 120 + 150 = 220$`.

> **Error común:** Confundir puntos donde `$f'(x) = 0$` con extremos cuando el signo de `$f'$` no cambia, o utilizar `$p_0$` en la fórmula de Newton donde `$f'(p_0) = 0$` provocando división por cero.

## Ejercicios Reto Adicionales

### Reto 1: Minimización de Costo Medio y Verificación de Corto Plazo

Una firma tiene función de costo total `$C(q) = 0.1q^3 - 3q^2 + 40q + 250$` para `$q > 0$`. Determine la cantidad `$q^*$` que minimiza el costo medio `$C_{\text{med}}(q)$` y verifique que en `$q^*$` se cumple `$C'(q^*) = C_{\text{med}}(q^*)$`.

### Reto 2: Falla de Newton-Raphson y Elección de Semilla

Para `$f(x) = x^3 - 3x + 3$`, explique por qué elegir `$x_0 = 1$` hace fallar el método de Newton y ejecute dos iteraciones partiendo de `$x_0 = -2$`.

### Solucionario de los Retos

- **Reto 1**: `$C_{\text{med}}(q) = 0.1q^2 - 3q + 40 + \frac{250}{q}$`. Su derivada es `$C_{\text{med}}'(q) = 0.2q - 3 - \frac{250}{q^2} = 0 \implies 0.2q^3 - 3q^2 - 250 = 0$`. Probando `$q = 10$` no anula (`$200 - 300 - 250 < 0$`), mientras que para `$q \approx 17.5$` se alcanza la raíz única por Newton-Raphson (o graficando). En dicho punto `$q^*$`, como `$C_{\text{med}}'(q^*) = \frac{q^* C'(q^*) - C(q^*)}{(q^*)^2} = 0$`, se cumple exactamente `$C'(q^*) = C_{\text{med}}(q^*)$`.
- **Reto 2**: `$f'(x) = 3x^2 - 3$`, luego `$f'(1) = 0$` (tangente horizontal sin corte con el eje `$x$`). Partiendo de `$x_0 = -2$`: `$f(-2) = -8 + 6 + 3 = 1$` y `$f'(-2) = 9$`, dando `$x_1 = -2 - \frac{1}{9} \approx -2.1111$`. En el segundo paso: `$f(-2.1111) \approx -0.0754$` y `$f'(-2.1111) \approx 10.3704$`, obteniendo `$x_2 \approx -2.1038$`.


### Laboratorio de Práctica: Newton-Raphson

Verifica tus iteraciones de Newton-Raphson de forma interactiva:

<eco-lab model="newton-raphson" layout="3"></eco-lab>
