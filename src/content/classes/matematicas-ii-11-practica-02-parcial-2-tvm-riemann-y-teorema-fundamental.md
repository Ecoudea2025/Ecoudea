---
title: "Práctica 02: Parcial 2 —TVM, Riemann y Teorema Fundamental—"
course: "matematicas-ii"
order: 11
classType: "practica"
math: true
description: "Simulacro guiado del Parcial 2: Teorema de Rolle y TVM, antiderivadas, sumas de Riemann, TFC I y II, TVM integral e integración por sustitución."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-ii-5"
exam_patterns:
  - "Verificación de hipótesis y cálculo de c en Rolle y TVM"
  - "Límites de sumas de Riemann y cálculo de área neta con signo"
  - "Derivación de integrales con límites variables usando TFC II y regla de la cadena"
interactive: true
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre desde **Unidad 1, temas 7 y 8 hasta Unidad 2, tema 4** —20%, Semana 8—: Rolle y TVM, antiderivadas, introducción al área, sumas de Riemann, TFC I y II, TVM para integrales y sustitución `$u$`.

### Ejercicio Modelo Resuelto (TFC II con Límites Variables)

Calcule `$g'(x)$` para `$g(x) = \int_{x}^{x^2} \sqrt{1 + t^3}\,dt$`.

1. **Separar el intervalo**: elegimos una constante auxiliar `$a = 0$` y aplicamos aditividad: `$g(x) = -\int_0^x \sqrt{1 + t^3}\,dt + \int_0^{x^2} \sqrt{1 + t^3}\,dt$`.
2. **Aplicar TFC II y regla de la cadena**:

$$
g'(x) = -\sqrt{1 + x^3} + \sqrt{1 + (x^2)^3}\cdot(2x) = 2x\sqrt{1 + x^6} - \sqrt{1 + x^3}.
$$

> **Exam tip:** Nunca intentes integrar `$\sqrt{1 + t^3}$` cuando te piden derivar una integral definida; no tiene antiderivada elemental y el TFC II resuelve el problema en dos líneas.

## Problemas Propuestos

Resuelve cada ejercicio justificando todos los pasos analíticos y verificando las condiciones de existencia antes de consultar el solucionario.

### Problema 1: Teorema del Valor Medio y Velocidad Promedio

Sea `$f(x) = x - \frac{4}{x}$` en `$[1, 4]$`. Verifique las hipótesis del Teorema del Valor Medio, halle el valor `$c \in (1, 4)$` garantizado por el teorema y explique su significado geométrico.

> **Espacio para gráfica 1:** Gráfica en `style.py` basada en Zill & Wright, Fig. 4.4.7. Mostrar `$f(x) = x - 4/x$` en `azul` sobre `$[0.8, 4.3]$`, la recta secante uniendo `$(1, -3)$` y `$(4, 3)$` en `naranja` discontinuo con pendiente `$2$`, y la recta tangente paralela en `$c = 2$` en `verde` sólido.

### Problema 2: Suma de Riemann por Puntos Extremos Derechos

Exprese y evalúe mediante límite de sumas de Riemann la integral definida `$\int_0^3 (x^2 - 2x)\,dx$`. Interprete el signo del resultado comparando las regiones por encima y por debajo del eje `$x$`.

> **Espacio para gráfica 2:** Gráfica en `style.py` basada en Zill & Wright, Fig. 5.4.12. Mostrar `$f(x) = x^2 - 2x$` sobre `$[0, 3]$` con `$n = 6$` rectángulos de Riemann por extremo derecho: los rectángulos bajo el eje en `$[0, 2]$` sombreados en `rojo` suave —área negativa `$-\frac{4}{3}$`— y los rectángulos sobre el eje en `$[2, 3]$` sombreados en `azul` suave —área positiva `$+\frac{4}{3}$`—.

### Problema 3: Problema de Valor Inicial en Costo Marginal

El costo marginal de una planta es `$C'(q) = 3q^2 - 12q + 15$` dólares por unidad y los costos fijos ascienden a `$\$400$`. Encuentre la función de costo total `$C(q)$` y el valor promedio del costo marginal en `$q \in [0, 4]$`.

### Problema 4: Integración Definida por Sustitución `$u$`

Evalúe `$\int_0^1 \frac{x}{\sqrt{1 + 3x^2}}\,dx$` actualizando explícitamente los límites de integración al cambiar de variable.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: `$f$` es continua en `$[1, 4]$` y diferenciable en `$(1, 4)$` porque la única discontinuidad está en `$x = 0 \notin [1, 4]$`. La pendiente secante es `$\frac{f(4) - f(1)}{4 - 1} = \frac{3 - (-3)}{3} = 2$`. Como `$f'(x) = 1 + \frac{4}{x^2}$`, igualamos `$1 + \frac{4}{c^2} = 2 \implies c^2 = 4 \implies c = 2 \in (1, 4)$`.
- **Problema 2**: Con `$\Delta x = \frac{3}{n}$` y `$x_k^* = \frac{3k}{n}$`, la suma es `$\sum_{k=1}^n \left(\frac{9k^2}{n^2} - \frac{6k}{n}\right)\frac{3}{n} = \frac{27}{n^3}\frac{n(n+1)(2n+1)}{6} - \frac{18}{n^2}\frac{n(n+1)}{2}$`. Tomando `$n \to \infty$` resulta `$\frac{27\cdot 2}{6} - \frac{18}{2} = 9 - 9 = 0$`. El área neta con signo es cero porque el área bajo el eje en `$[0, 2]$` (`$\frac{4}{3}$`) cancela exactamente al área sobre el eje en `$[2, 3]$` (`$\frac{4}{3}$`).
- **Problema 3**: Integrando `$C'(q)$` obtenemos `$C(q) = q^3 - 6q^2 + 15q + C_0$`. Como `$C(0) = 400$`, `$C_0 = 400$`. El costo marginal promedio en `$[0, 4]$` es `$\frac{1}{4}\int_0^4 (3q^2 - 12q + 15)\,dq = \frac{C(4) - C(0)}{4} = \frac{28}{4} = 7$` dólares por unidad.
- **Problema 4**: Sea `$u = 1 + 3x^2$`, entonces `$du = 6x\,dx \implies x\,dx = \frac{1}{6}\,du$`. Para `$x = 0$`, `$u = 1$`; para `$x = 1$`, `$u = 4$`. Luego `$\int_1^4 \frac{1}{6}u^{-1/2}\,du = \frac{1}{6}\big[2\sqrt{u}\big]_1^4 = \frac{1}{3}(2 - 1) = \frac{1}{3}$`.

> **Errores frecuentes:** Olvidar cambiar los límites de integración al aplicar sustitución `$u$` y evaluar la antiderivada en `$u$` con los límites originales de `$x$`.

## Rúbrica de autoevaluación

| Criterio | Nivel Esperado |
| :--- | :--- |
| TVM y Rolle | Comprueba continuidad en `$[a, b]$` y diferenciabilidad en `$(a, b)$` antes de derivar |
| Sumas de Riemann | Plantea `$\Delta x$`, `$x_k^*$` y aplica correctamente las identidades de suma |
| TFC y sustitución | Aplica regla de la cadena en TFC II y actualiza límites en `$u$` |


### Laboratorio de Práctica: Riemann y TFC

Experimenta con el número de particiones $n$ y el límite $b$:

<eco-lab model="riemann-tfc-excedentes" layout="3"></eco-lab>
