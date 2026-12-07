---
title: "Práctica 02 (Parcial 2): Factorización, Sistemas y Fracciones"
course: "matematicas-i"
order: 16
classType: "practica"
description: "Práctica del Parcial 2 (U2.5 a U2.11) con factorización, racionalización, sistemas económicos y fracciones parciales."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 2: Sistemas y Fracciones"]
---

## Lista de ejercicios

Prepara el **Parcial 2** (Factorización hasta Fracciones parciales de la Unidad 2) combinando destreza algebraica y equilibrio de mercado.

### Bloque 1: Factorización, División Sintética y Racionalización

> **Consejo de parcial:** Prueba siempre las raíces racionales `$\pm p/q$` (divisores del término independiente sobre el coeficiente principal) antes de ejecutar división sintética.

1. **(Ejemplo resuelto — Factorización completa):** Factorice completamente `$x^4 - 2x^3 - 15x^2$` y `$x^3 - 27$`.
2. **(Ejercicio guiado — Teorema del factor y división sintética):** Factorice `$P(x) = x^3 - 3x^2 - 10x + 24$` sabiendo que `$P(2) = 0$`.
   *Pista: Divide sintéticamente por `$x - 2$` y factoriza el cociente cuadrático.*

### Bloque 2: Sistemas Lineales en Economía y Fracciones Parciales

> **Consejo de parcial:** En fracciones parciales, sustituye primero las raíces del denominador (método de cobertura de Heaviside) para despejar los coeficientes lineales en segundos.

3. **(Ejemplo resuelto — Equilibrio con impuesto):** Un mercado tiene demanda `$p = 100 - 2q$` y oferta `$p = 10 + q$`. Calcule el equilibrio inicial y el nuevo equilibrio tras un impuesto específico `$t = 9$` por unidad al productor `$(p_s = 10 + q + 9)$`.
4. **(Problema independiente — Fracciones parciales):** Descomponga en fracciones parciales `$\frac{5x - 1}{x^2 - x - 2}$` y `$\frac{x^2 + 2}{x(x - 1)^2}$`.
5. **(Verdadero, Falso o Incierto — Justificación algebraica):** Determine si cada afirmación es verdadera o falsa y justifique:
   a) $\frac{x^2 - 9}{x - 3} = x + 3$ para todo $x \in \mathbb{R}$.
   b) Todo polinomio de grado $3$ con coeficientes reales tiene al menos una raíz real.
6. **(Problema independiente — Racionalización de cociente diferencial):** Racionalice el numerador de $\dfrac{\sqrt{x + h + 1} - \sqrt{x + 1}}{h}$ para $h \ne 0$ y simplifique.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/practica2-impuesto-light.svg" alt="Equilibrio parcial antes y después de impuesto unitario t=9 pasando de E₀=(30,40) a E₁=(27,46)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/practica2-impuesto-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: desplazamiento de la oferta por impuesto unitario y cuña fiscal de recaudación.</figcaption>
</figure>

## Solucionario y Guía Analítica Paso a Paso

Verifica cada paso algebraico y la interpretación económica del equilibrio.

### Solución 1
- `$x^4 - 2x^3 - 15x^2 = x^2(x^2 - 2x - 15) = x^2(x - 5)(x + 3)$`.
- `$x^3 - 27 = (x - 3)(x^2 + 3x + 9)$`.

### Solución 2
Al dividir `$1, -3, -10, 24$` entre `$2$` por división sintética queda cociente `$x^2 - x - 12$` y residuo `$0$`. Luego `$P(x) = (x - 2)(x - 4)(x + 3)$`.

### Solución 3
Equilibrio inicial: `$100 - 2q = 10 + q \implies 3q = 90 \implies q_0^* = 30, \; p_0^* = 40$`.
Con impuesto `$t = 9$`: `$100 - 2q = 19 + q \implies 3q = 81 \implies q_1^* = 27, \; p_1^* = 46$`. El precio al consumidor sube `$\$6$` y el productor recibe `$\$3$` menos `$(46 - 9 = 37)$`.

> **Errores frecuentes:** Sumar el impuesto a la demanda en lugar de a la oferta, o confundir el precio pagado por el consumidor `$(46)$` con el recibido neto por el productor `$(37)$`.

### Solución 4
1. `$\frac{5x - 1}{(x - 2)(x + 1)} = \frac{A}{x - 2} + \frac{B}{x + 1}$`. Con `$x = 2$`, `$9 = 3A \implies A = 3$`; con `$x = -1$`, `$-6 = -3B \implies B = 2$`.
2. `$\frac{x^2 + 2}{x(x - 1)^2} = \frac{A}{x} + \frac{B}{x - 1} + \frac{C}{(x - 1)^2}$`. Igualando numeradores: `$A = 2, \; B = -1, \; C = 3$`.

### Solución 5
a) **Falsa.** La igualdad solo vale para $x \ne 3$; en $x = 3$ la expresión original presenta un denominador nulo (indefinida), mientras que $x + 3$ vale $6$.
b) **Verdadera.** Un polinomio cúbico real tiende a $+\infty$ en un extremo y a $-\infty$ en el otro, por lo que necesariamente cruza el eje $x$ al menos una vez.

### Solución 6
Multiplicando numerador y denominador por el conjugado $\sqrt{x + h + 1} + \sqrt{x + 1}$:
$$
\frac{(x + h + 1) - (x + 1)}{h\left(\sqrt{x + h + 1} + \sqrt{x + 1}\right)} = \frac{h}{h\left(\sqrt{x + h + 1} + \sqrt{x + 1}\right)} = \frac{1}{\sqrt{x + h + 1} + \sqrt{x + 1}}
$$

## Ejercicios Reto Adicionales

1. **Reto 1 (Fracción impropia antes de fracciones parciales):** Descomponga en fracciones parciales la expresión impropia $\dfrac{x^3 + 2}{x^2 - 1}$.
   - **Solución:** Como $\text{grado}(\text{num}) = 3 \ge 2 = \text{grado}(\text{den})$, realizamos primero la división polinomial:
     $$
     x^3 + 2 = x(x^2 - 1) + (x + 2) \implies \frac{x^3 + 2}{x^2 - 1} = x + \frac{x + 2}{(x - 1)(x + 1)}
     $$
     Ahora descomponemos el residuo propio: $\frac{x + 2}{(x - 1)(x + 1)} = \frac{A}{x - 1} + \frac{B}{x + 1}$. Evaluando en $x = 1$ obtenemos $3 = 2A \implies A = \frac{3}{2}$, y en $x = -1$ resulta $1 = -2B \implies B = -\frac{1}{2}$. Así:
     $$
     \frac{x^3 + 2}{x^2 - 1} = x + \frac{3/2}{x - 1} - \frac{1/2}{x + 1}
     $$

2. **Reto 2 (Equilibrio con subsidio y recaudación):** Con las mismas curvas del Ejercicio 3 ($p_d = 100 - 2q$ y $p_s = 10 + q$), calcule el nuevo equilibrio si el gobierno otorga un subsidio de \$6 por unidad al productor, y determine el costo fiscal total para el Estado.
   - **Solución:** El subsidio desplaza la curva de oferta hacia abajo: $p_s^{\text{sub}} = (10 + q) - 6 = 4 + q$. Igualando con la demanda: $100 - 2q = 4 + q \implies 3q = 96 \implies q_2^* = 32$ unidades y $p_2^* = 36$. El costo fiscal total del subsidio es $S = 6 \times 32 = 192$ pesos.
