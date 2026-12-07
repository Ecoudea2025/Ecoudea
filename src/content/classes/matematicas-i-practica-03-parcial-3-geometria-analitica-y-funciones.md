---
title: "Práctica 03 (Parcial 3): Geometría Analítica y Funciones"
course: "matematicas-i"
order: 17
classType: "practica"
description: "Práctica del Parcial 3 (U2.12 a U3.4) con rectas tangentes a círculos, desigualdades, transformaciones y gráficas de Zill."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 3: Geometría y Funciones"]
---

## Lista de ejercicios

Prepara el **Parcial 3** (Plano cartesiano hasta Operaciones con funciones) explotando la lectura gráfica de Zill.

### Bloque 1: Rectas, Circunferencias y Desigualdades

> **Consejo de parcial:** La recta tangente a una circunferencia en un punto `$P$` siempre es perpendicular al radio que une el centro `$C$` con `$P$`.

1. **(Ejemplo resuelto — Tangente a circunferencia):** Halle la ecuación de la recta tangente `$L$` a la circunferencia `$(x - 3)^2 + (y - 4)^2 = 4$` en el punto `$P(4, 4 - \sqrt{3})$`.
2. **(Ejercicio guiado — Desigualdad racional):** Resuelva `$x \le 3 - \frac{6}{x + 2}$` y escriba la solución en notación de intervalos (Zill & Wright, 2011).
   *Pista: Pasa todo al lado izquierdo, reduce a común denominador `$(x + 2)$` y aplica tabla de signos.*

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/circunferencia-tangente-light.svg" alt="Circunferencia de centro (3, 4) y radio 2 con radio hacia P(4, 4-√3) y tangente perpendicular." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/circunferencia-tangente-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: circunferencia y recta tangente perpendicular al radio en P.</figcaption>
</figure>

### Bloque 2: Funciones, Dominio y Transformaciones Gráficas

> **Consejo de parcial:** Al transformar `$y = f(x)$` en `$y = D + A\,f(Bx + C)$`, aplica primero escalamiento y reflexión, y al final los desplazamientos.

3. **(Ejemplo resuelto — Dominio y rango):** Determine el dominio y el rango de `$f(x) = 4 + \sqrt{x - 3}$` y `$g(x) = \sqrt{x^2 + 2x - 15}$`.
4. **(Problema independiente — Transformaciones y simetría):**
   a) Grafique paso a paso `$y = 2 - 2\sqrt{x - 3}$` indicando vértice e intersecciones.
   b) Determine la paridad de `$f(x) = x^3$` y `$g(x) = x^{2/3}$` y halle `$(f \circ g)(x)$` con su dominio para `$f(x) = \sqrt{x - 3}$` y `$g(x) = x^2 + 2$`.
5. **(Verdadero, Falso o Incierto — Justificación geométrica):** Indique si cada afirmación es verdadera o falsa y justifique:
   a) La ecuación $x^2 + y^2 - 4x + 6y + 15 = 0$ representa una circunferencia real.
   b) Si $f$ es una función par y $g$ es impar, entonces el producto $h(x) = f(x)g(x)$ es una función impar.
6. **(Aplicación económica — Restricción presupuestaria):** Un consumidor dispone de un ingreso $I = 120$ para gastar en el bien $1$ ($p_1 = 4$) y el bien $2$ ($p_2 = 6$). Escriba la ecuación de la recta presupuestaria, halle su pendiente e interprétela económicamente.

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

### Solución 5
a) **Falsa.** Completando cuadrados: $(x - 2)^2 + (y + 3)^2 = 4 + 9 - 15 = -2 < 0$. Como $r^2 = -2 < 0$, no existen puntos reales $(x, y)$ que satisfagan la ecuación.
b) **Verdadera.** $h(-x) = f(-x)g(-x) = f(x)\big(-g(x)\big) = -f(x)g(x) = -h(x)$.

### Solución 6
La ecuación es $4x_1 + 6x_2 = 120$. Despejando $x_2$: $x_2 = 20 - \frac{2}{3}x_1$. La pendiente es $m = -\frac{2}{3}$, lo que significa que para adquirir $1$ unidad adicional del bien $1$ el consumidor debe renunciar a $\frac{2}{3}$ de unidad del bien $2$.

## Ejercicios Reto Adicionales

1. **Reto 1 (Inecuación con doble valor absoluto):** Resuelva $|2x - 1| > |x + 2|$.
   - **Solución:** Como ambos lados son no negativos, elevamos al cuadrado preservando la desigualdad:
     $$
     (2x - 1)^2 > (x + 2)^2 \implies 4x^2 - 4x + 1 > x^2 + 4x + 4 \implies 3x^2 - 8x - 3 > 0
     $$
     Factorizando: $(3x + 1)(x - 3) > 0$. Con valores críticos $x = -1/3$ y $x = 3$, la tabla de signos muestra que la parábola es positiva en $(-\infty, -1/3) \cup (3, \infty)$.

2. **Reto 2 (Dominio compuesto con restricción implícita):** Sean $f(x) = \dfrac{1}{x - 2}$ y $g(x) = \sqrt{x + 1}$. Determine $(f \circ g)(x)$ y su dominio exacto.
   - **Solución:** $(f \circ g)(x) = \dfrac{1}{\sqrt{x + 1} - 2}$. Primero exigimos $x \in \text{Dom}(g)$, es decir $x + 1 \ge 0 \implies x \ge -1$. Segundo exigimos que el denominador no se anule: $\sqrt{x + 1} \ne 2 \implies x + 1 \ne 4 \implies x \ne 3$. Por tanto, $\text{Dom}(f \circ g) = [-1, 3) \cup (3, \infty)$.
