---
title: "Clase 04A: Antiderivadas e Integración Indefinida"
course: "matematicas-ii"
order: 4
classType: "clase"
description: "Definición de antiderivada, familia de soluciones, tabla básica de integración indefinida y problemas de valor inicial en economía."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-3"
math: true
interactive: true
unit: "Unidad 1: Aplicaciones a la Derivada"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras dominar la optimización y el Teorema del Valor Medio en la [Clase 03](/cursos/matematicas-ii/matematicas-ii-03-clase-03-optimizacion-economica-y-teorema-valor-medio), iniciamos el estudio del cálculo integral respondiendo el problema inverso de la derivación: reconstruir una función total a partir de su razón de cambio marginal (Zill y Wright, Sec. 5.1).

En el análisis económico cotidiano, las empresas suelen estimar primero sus funciones marginales: el costo marginal `$C'(q)$`, el ingreso marginal `$I'(q)$` o la propensión marginal a consumir `$C'(Y)$`. Sin embargo, para evaluar la rentabilidad total o el costo medio unitario se necesita recuperar la función total `$C(q)$` o `$I(q)$`. La antiderivación resuelve exactamente este paso de regreso.

## Definición de Variables y Supuestos

- `$F(x)$`: **antiderivada** (o primitiva) de `$f$` sobre un intervalo `$I$` si `$F'(x) = f(x)$` para todo `$x \in I$`.
- `$C \in \mathbb{R}$`: constante arbitraria de integración en la integral indefinida `$\int f(x)\,dx = F(x) + C$`.
- `$(x_0, y_0)$`: **condición inicial** que fija una única solución particular dentro de la familia de antiderivadas.

## Desarrollo Analítico y Visual

### Paso 1: ¿Por qué dos antiderivadas solo difieren en una constante?

Si `$F(x)$` y `$G(x)$` son ambas antiderivadas de `$f(x)$` en un intervalo `$I$`, entonces `$(G - F)'(x) = f(x) - f(x) = 0$`. Por un corolario directo del Teorema del Valor Medio, toda función con derivada nula en un intervalo es constante, luego `$G(x) = F(x) + C$`. Geométricamente, todas las antiderivadas de `$f$` son copias idénticas desplazadas verticalmente y comparten exactamente la misma pendiente en cada abscisa `$x$`.

$$
\int f(x)\,dx = F(x) + C \quad \iff \quad F'(x) = f(x) \tag{m2-04a-1}
$$

| Familia de funciones | Regla de integración indefinida | Condición de validez |
| :--- | :--- | :--- |
| Potencia | `$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C$` | `$n \neq -1$` |
| Recíproca | `$\int \frac{1}{x}\,dx = \ln\lvert x \rvert + C$` | `$x \neq 0$` |
| Exponencial natural | `$\int e^{kx}\,dx = \frac{1}{k}e^{kx} + C$` | `$k \neq 0$` |
| Trigonométricas básicas | `$\int \cos x\,dx = \sin x + C, \quad \int \sin x\,dx = -\cos x + C$` | `$x \in \mathbb{R}$` |

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 5.1.1 y 5.1.2). Familia de curvas cúbicas `$y = x^3 - 3x + C$` para `$C \in \{-2, 0, 2, 4, 6\}$` en trazos suaves paralelos verticalmente, destacando en trazo resaltado la única solución particular `$y = x^3 - 3x + 4$` que pasa por el punto de condición inicial `$(1, 2)$`.

### Paso 2: Problemas de Valor Inicial (PVI) en Economía

Un **problema de valor inicial** consiste en hallar la única antiderivada que satisface una condición dada `$y(x_0) = y_0$`. En microeconomía, esta condición suele ser el **costo fijo** `$C(0) = CF$` o el hecho de que el ingreso total con ventas nulas es cero, `$I(0) = 0$`.

**Ejemplo resuelto paso a paso (recuperación del costo total y costo medio):**
Una firma manufacturera estima que su costo marginal (en miles de pesos por unidad) es `$C'(q) = 0.06q^2 - 1.2q + 18$` y que sus costos fijos ascienden a `$C(0) = 120$`. Hallemos el costo total `$C(q)$` y el costo de producir `$q = 20$` unidades.

1. **Integramos término a término** usando la linealidad de la integral indefinida y la regla de la potencia:
   $$
   C(q) = \int (0.06q^2 - 1.2q + 18)\,dq = 0.06\frac{q^3}{3} - 1.2\frac{q^2}{2} + 18q + K = 0.02q^3 - 0.6q^2 + 18q + K \tag{m2-04a-2}
   $$

2. **Aplicamos la condición inicial** `$C(0) = 120$` para determinar `$K$`:
   $$
   C(0) = 0.02(0)^3 - 0.6(0)^2 + 18(0) + K = 120 \implies K = 120.
   $$

3. **Evaluamos en `$q = 20$`**:
   $$
   C(20) = 0.02(8\,000) - 0.6(400) + 18(20) + 120 = 160 - 240 + 360 + 120 = 400 \text{ mil pesos.}
   $$

> **Intuición económica:** La constante de integración `$K$` en `$\int C'(q)\,dq$` representa exactamente el **costo fijo** `$CF = C(0)$` que la firma asume aun sin producir una sola unidad. En cambio, al integrar el ingreso marginal `$I'(q)$`, la condición natural `$I(0) = 0$` fija casi siempre la constante en cero.

> **Error común:** Olvidar escribir la constante `$+ C$` al calcular una integral indefinida o suponer que siempre vale igual al término independiente dado sin evaluar en `$x_0$`. Por ejemplo, si la condición inicial es `$C(10) = 250$` o si el integrando incluye `$e^{kx}$` (donde `$e^0 = 1 \neq 0$`), evaluar en `$x_0$` es indispensable para no errar `$K$`.

> **Espacio para gráfica 2:** Panel doble económico. Panel izquierdo: curva de costo marginal cuadrático `$C'(q) = 0.06q^2 - 1.2q + 18$` con mínimo en `$q = 10$`. Panel derecho: familia de curvas de costo total `$C(q) = 0.02q^3 - 0.6q^2 + 18q + K$` para `$K \in \{60, 120, 180\}$`, resaltando la trayectoria con `$C(0) = 120$` y el punto `$(20, 400)$`.

### Simulador Interactivo: Antiderivadas y Optimización de Costos

Explora la relación entre el costo marginal, el costo medio y la función de beneficio en función de los parámetros económicos:

<eco-lab model="optimizacion-monopolio-impuesto" layout="3"></eco-lab>

## Mini-glosario

- **Antiderivada:** Función `$F$` cuya derivada coincide con `$f$` en todo el intervalo de estudio.
- **Integral indefinida:** Notación `$\int f(x)\,dx = F(x) + C$` que representa la familia completa de antiderivadas de `$f$`.
- **Problema de valor inicial:** Búsqueda de la única antiderivada que pasa por una condición conocida `$(x_0, y_0)$`.

> **Siguiente paso:** En la [Clase 04B: Notación Sigma, Área y Sumas de Riemann](/cursos/matematicas-ii/matematicas-ii-04b-clase-05-notacion-sigma-area-y-riemann) definimos la integral definida como límite de sumas rectangulares y estudiamos el área neta con signo.
