---
title: "Práctica 03 (Parcial 3): Geometría Analítica y Funciones"
course: "matematicas-i"
order: 12
classType: "practica"
description: "Práctica del Parcial 3 (U2.12 a U3.4) con rectas tangentes a círculos, desigualdades, transformaciones y gráficas de Zill."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 3: Geometría y Funciones"]
---

## Lista de ejercicios

Prepara el **Parcial 3** (Plano cartesiano hasta Operaciones con funciones) explotando la lectura gráfica de Zill.

### Bloque 1: Rectas, Circunferencias y Desigualdades

> **Exam tip:** La recta tangente a una circunferencia en un punto `$P$` siempre es perpendicular al radio que une el centro `$C$` con `$P$`.

1. **(Ejemplo resuelto — Tangente a circunferencia, Zill Autoevaluación #41):** Halle la ecuación de la recta tangente `$L$` a la circunferencia `$(x - 3)^2 + (y - 4)^2 = 4$` en el punto `$P(4, 4 - \sqrt{3})$`.
2. **(Ejercicio guiado — Desigualdad racional):** Resuelva `$\frac{x}{x + 2} \le 3 - \frac{6}{x + 2}$`? Mejor aún: resuelva `$x \le 3 - \frac{6}{x + 2}$` y escriba la solución en notación de intervalos (Zill, Autoevaluación #22).
   *Pista: Pasa todo al lado izquierdo, reduce a común denominador `$(x + 2)$` y aplica tabla de signos.*

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/circunferencia-tangente-light.svg" alt="Circunferencia de centro (3, 4) y radio 2 con radio hacia P(4, 4-√3) y tangente perpendicular." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/circunferencia-tangente-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: circunferencia y recta tangente perpendicular al radio en P.</figcaption>
</figure>

### Bloque 2: Funciones, Dominio y Transformaciones Gráficas

> **Exam tip:** Al transformar `$y = f(x)$` en `$y = D + A\,f(Bx + C)$`, aplica primero escalamiento y reflexión, y al final los desplazamientos.

3. **(Ejemplo resuelto — Dominio y rango):** Determine el dominio y el rango de `$f(x) = 4 + \sqrt{x - 3}$` y `$g(x) = \sqrt{x^2 + 2x - 15}$`.
4. **(Problema independiente — Transformaciones y simetría, Zill Sec. 1.2):**
   a) Grafique paso a paso `$y = 2 - 2\sqrt{x - 3}$` indicando vértice e intersecciones.
   b) Determine la paridad de `$f(x) = x^3$` y `$g(x) = x^{2/3}$` y halle `$(f \circ g)(x)$` con su dominio para `$f(x) = \sqrt{x - 3}$` y `$g(x) = x^2 + 2$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/transformaciones-raiz-light.svg" alt="Transformación de la raíz cuadrada hasta y = 2 - 2√(x-3) desde el vértice (3, 2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/transformaciones-raiz-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: gráfica de y = 2 - 2√(x-3) con vértice (3, 2) e intercepto (4, 0).</figcaption>
</figure>

## Solucionario y Guía Analítica Paso a Paso

Contrasta tus resultados analíticos y gráficos con el desarrollo detallado.

### Solución 1
El centro es `$C(3, 4)$`. La pendiente del radio `$CP$` es `$m_r = \frac{(4 - \sqrt{3}) - 4}{4 - 3} = -\sqrt{3}$`. La tangente perpendicular tiene pendiente `$m_L = \frac{1}{\sqrt{3}}$`. Su ecuación es `$y - (4 - \sqrt{3}) = \frac{1}{\sqrt{3}}(x - 4)$`.

### Solución 2
Pasando todo a un lado:

$$
x - 3 + \frac{6}{x + 2} \le 0 \implies \frac{x^2 - x - 6 + 6}{x + 2} = \frac{x(x - 1)}{x + 2} \le 0 \tag{M1-12.1}
$$

Los puntos críticos son `$x = -2$` (abierto, anula denominador), `$x = 0$` y `$x = 1$` (cerrados). Evaluando signos en los cuatro intervalos se obtiene `$(-\infty, -2) \cup [0, 1]$`.

> **Errores frecuentes:** Incluir `$x = -2$` en la solución cerrada o multiplicar por `$(x + 2)$` asumiendo que es positivo.

### Solución 3
- Para `$f(x) = 4 + \sqrt{x - 3}$`: `$x - 3 \ge 0 \implies \text{Dom}(f) = [3, \infty)$` y `$\text{Ran}(f) = [4, \infty)$`.
- Para `$g(x) = \sqrt{(x + 5)(x - 3)}$`: `$\text{Dom}(g) = (-\infty, -5] \cup [3, \infty)$`.

### Solución 4
a) Parte de `$(0, 0)$` en `$\sqrt{x}$`, estira por `$2$`, refleja en el eje `$x$`, traslada `$3$` a la derecha y `$2$` arriba: vértice en `$(3, 2)$`, corte en `$x$` en `$(4, 0)$`, dominio `$[3, \infty)$`, rango `$(-\infty, 2]$`.
b) `$x^3$` es impar y `$x^{2/3}$` es par. Para `$(f \circ g)(x) = \sqrt{(x^2 + 2) - 3} = \sqrt{x^2 - 1}$`, se requiere `$x^2 - 1 \ge 0$`, luego su dominio es `$(-\infty, -1] \cup [1, \infty)$`.

## Rúbrica de autoevaluación

| Criterio | Peso | Indicador de Logro Esperado |
| :--- | :--- | :--- |
| Geometría analítica | 25% | Aplica perpendicularidad y punto-pendiente con exactitud |
| Desigualdades | 25% | Usa tabla de signos excluyendo ceros del denominador |
| Transformaciones y dominio | 35% | Traza traslaciones/reflexiones y calcula dominios compuestos |
| Presentación KaTeX | 15% | Notación de intervalos y gráficas bien especificadas |
