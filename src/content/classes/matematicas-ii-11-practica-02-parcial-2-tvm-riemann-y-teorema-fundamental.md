---
title: "Práctica 02: Parcial 2 (TVM, Riemann y Teorema Fundamental)"
course: "matematicas-ii"
order: 15
classType: "practica"
math: true
description: "Simulacro guiado del Parcial 2: Teorema de Rolle y TVM, antiderivadas, sumas de Riemann, TFC I y II, TVM integral e integración por sustitución."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-ii-05a"
exam_patterns:
  - "Verificación de hipótesis y cálculo de c en Rolle y TVM"
  - "Límites de sumas de Riemann y cálculo de área neta con signo"
  - "Derivación de integrales con límites variables usando TFC II y regla de la cadena"
interactive: true
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre desde **Unidad 1 (Clase 03) hasta Unidad 2 (Clase 05A)** (20%, Semana 8): Rolle y TVM, antiderivadas, notación sigma, sumas de Riemann, TFC I y II, TVM para integrales y sustitución `$u$`.

### Ejercicio Modelo Resuelto (TFC II con Límites Variables)

Calcule `$g'(x)$` para `$g(x) = \int_{x}^{x^2} \sqrt{1 + t^3}\,dt$`.

1. **Separar el intervalo**: elegimos una constante auxiliar `$a = 0$` y aplicamos aditividad: `$g(x) = -\int_0^x \sqrt{1 + t^3}\,dt + \int_0^{x^2} \sqrt{1 + t^3}\,dt$`.
2. **Aplicar TFC II y regla de la cadena**:

$$
g'(x) = -\sqrt{1 + x^3} + \sqrt{1 + (x^2)^3}\cdot(2x) = 2x\sqrt{1 + x^6} - \sqrt{1 + x^3}.
$$

> **Consejo de parcial:** Nunca intentes integrar `$\sqrt{1 + t^3}$` cuando te piden derivar una integral definida; no tiene antiderivada elemental y el TFC II resuelve el problema en dos líneas.

## Problemas Propuestos

Resuelve cada ejercicio justificando todos los pasos analíticos y verificando las condiciones de existencia antes de consultar el solucionario.

### Problema 1: Teorema del Valor Medio y Velocidad Promedio

Sea `$f(x) = x - \frac{4}{x}$` en `$[1, 4]$`. Verifique las hipótesis del Teorema del Valor Medio, halle el valor `$c \in (1, 4)$` garantizado por el teorema y explique su significado geométrico.

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 4.4.7). Mostrar `$f(x) = x - 4/x$` en azul sobre `$[0.8, 4.3]$`, la recta secante uniendo `$(1, -3)$` y `$(4, 3)$` en naranja discontinuo con pendiente `$2$`, y la recta tangente paralela en `$c = 2$` en verde sólido.

### Problema 2: Suma de Riemann por Puntos Extremos Derechos

Exprese y evalúe mediante límite de sumas de Riemann la integral definida `$\int_0^3 (x^2 - 2x)\,dx$`. Interprete el signo del resultado comparando las regiones por encima y por debajo del eje `$x$`.

> **Espacio para gráfica 2:** (Basada en Zill y Wright, Fig. 5.4.12). Mostrar `$f(x) = x^2 - 2x$` sobre `$[0, 3]$` con `$n = 6$` rectángulos de Riemann por extremo derecho: los rectángulos bajo el eje en `$[0, 2]$` sombreados en rojo suave (área negativa `$-\frac{4}{3}$`) y los rectángulos sobre el eje en `$[2, 3]$` sombreados en azul suave (área positiva `$+\frac{4}{3}$`).

### Problema 3: Problema de Valor Inicial en Costo Marginal

El costo marginal de una planta es `$C'(q) = 3q^2 - 12q + 15$` dólares por unidad y los costos fijos ascienden a `$\$400$`. Encuentre la función de costo total `$C(q)$` y el valor promedio del costo marginal en `$q \in [0, 4]$`.

### Problema 4: Integración Definida por Sustitución `$u$`

Evalúe `$\int_0^1 \frac{x}{\sqrt{1 + 3x^2}}\,dx$` actualizando explícitamente los límites de integración al cambiar de variable.

### Problema 5: Verdadero, Falso o Incierto (V/F/I) con Justificación

Indique si cada enunciado es verdadero, falso o incierto y justifique:
1. Si `$f(x)$` es una función impar continua en `$[-5, 5]$`, entonces `$\int_{-5}^5 (x^3 + \sin x)\,dx = 0$`.
2. Para `$f(x) = \lvert x \rvert$` en `$[-1, 1]$`, existe `$c \in (-1, 1)$` tal que `$f'(c) = 0$` por el Teorema de Rolle.

### Problema 6: Valor Promedio de Ingreso por TVM Integral

El flujo de ingresos de una firma viene dado por `$I'(t) = 12t\sqrt{t^2 + 9}$` (en miles de pesos por mes) durante `$t \in [0, 4]$`. Calcule el ingreso promedio mensual en dicho periodo.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: `$f$` es continua en `$[1, 4]$` y diferenciable en `$(1, 4)$` porque la única discontinuidad está en `$x = 0 \notin [1, 4]$`. La pendiente secante es `$\frac{f(4) - f(1)}{4 - 1} = \frac{3 - (-3)}{3} = 2$`. Como `$f'(x) = 1 + \frac{4}{x^2}$`, igualamos `$1 + \frac{4}{c^2} = 2 \implies c^2 = 4 \implies c = 2 \in (1, 4)$`.
- **Problema 2**: Con `$\Delta x = \frac{3}{n}$` y `$x_k^* = \frac{3k}{n}$`, la suma es `$\sum_{k=1}^n \left(\frac{9k^2}{n^2} - \frac{6k}{n}\right)\frac{3}{n} = \frac{27}{n^3}\frac{n(n+1)(2n+1)}{6} - \frac{18}{n^2}\frac{n(n+1)}{2}$`. Tomando `$n \to \infty$` resulta `$\frac{27\cdot 2}{6} - \frac{18}{2} = 9 - 9 = 0$`. El área neta con signo es cero porque el área bajo el eje en `$[0, 2]$` (`$\frac{4}{3}$`) cancela exactamente al área sobre el eje en `$[2, 3]$` (`$\frac{4}{3}$`).
- **Problema 3**: Integrando `$C'(q)$` obtenemos `$C(q) = q^3 - 6q^2 + 15q + C_0$`. Como `$C(0) = 400$`, `$C_0 = 400$`. El costo marginal promedio en `$[0, 4]$` es `$\frac{1}{4}\int_0^4 (3q^2 - 12q + 15)\,dq = \frac{C(4) - C(0)}{4} = \frac{28}{4} = 7$` dólares por unidad.
- **Problema 4**: Sea `$u = 1 + 3x^2$`, entonces `$du = 6x\,dx \implies x\,dx = \frac{1}{6}\,du$`. Para `$x = 0$`, `$u = 1$`; para `$x = 1$`, `$u = 4$`. Luego `$\int_1^4 \frac{1}{6}u^{-1/2}\,du = \frac{1}{6}\big[2\sqrt{u}\big]_1^4 = \frac{1}{3}(2 - 1) = \frac{1}{3}$`.
- **Problema 5**: (1) **Verdadero**: la suma de funciones impares es impar y su integral sobre un intervalo simétrico `[-a, a]` se anula por simetría de áreas. (2) **Falso**: `$f(x) = \lvert x \rvert$` no es diferenciable en `$x = 0 \in (-1, 1)$`, por lo que no cumple la hipótesis de diferenciabilidad de Rolle.
- **Problema 6**: Con `$u = t^2 + 9$`, `$du = 2t\,dt$` (`$t = 0 \implies u = 9$`, `$t = 4 \implies u = 25$`). El ingreso promedio es `$\frac{1}{4}\int_9^{25} 6u^{1/2}\,du = \frac{1}{4}\big[4u^{3/2}\big]_9^{25} = 125 - 27 = 98$` mil pesos/mes.

> **Error común:** Olvidar cambiar los límites de integración al aplicar sustitución `$u$` y evaluar la antiderivada en `$u$` con los límites originales de `$x$`.

## Ejercicios Reto Adicionales

### Reto 1: Función Acumulación y Puntos Críticos

Sea `$g(x) = \int_1^x \frac{t^2 - 4}{1 + t^4}\,dt$`. Determine los intervalos donde `$g$` es creciente y los puntos donde `$g$` alcanza extremos relativos.

### Reto 2: Límite de Suma de Riemann con Cubos

Evalúe `$\lim_{n\to\infty} \sum_{k=1}^n \frac{k^3}{n^4}$` reconociéndola como una integral definida sobre `$[0, 1]$`.

### Solucionario de los Retos

- **Reto 1**: Por el Segundo TFC, `$g'(x) = \frac{x^2 - 4}{1 + x^4}$`. Como `$1 + x^4 > 0$` siempre, el signo de `$g'(x)$` depende de `$x^2 - 4 = (x - 2)(x + 2)$`. Así, `$g$` crece en `$(-\infty, -2) \cup (2, \infty)$` y decrece en `$(-2, 2)$`, con máximo relativo en `$x = -2$` y mínimo relativo en `$x = 2$`.
- **Reto 2**: Reescribimos `$\sum_{k=1}^n \left(\frac{k}{n}\right)^3 \frac{1}{n}$`, que corresponde a la suma de Riemann de `$f(x) = x^3$` en `$[0, 1]$` con `$\Delta x = \frac{1}{n}$` y `$x_k^* = \frac{k}{n}$`. Por tanto, el límite es `$\int_0^1 x^3\,dx = \left[\frac{x^4}{4}\right]_0^1 = \frac{1}{4}$`.


### Laboratorio de Práctica: Riemann y TFC

Experimenta con el número de particiones $n$ y el límite $b$:

<eco-lab model="riemann-tfc-excedentes" layout="3"></eco-lab>
