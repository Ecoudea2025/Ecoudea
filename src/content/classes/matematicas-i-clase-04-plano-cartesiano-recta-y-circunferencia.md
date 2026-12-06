---
title: "Clase 04: Plano Cartesiano, Línea Recta y Circunferencia"
course: "matematicas-i"
order: 4
classType: "clase"
description: "Coordenadas cartesianas, distancia, punto medio, pendiente, ecuaciones de la recta, paralelismo, perpendicularidad y circunferencia."
math: true
unit: "Unidad 2: Álgebra Real y Geometría Analítica"
conceptos: ["Pendiente de la recta", "Rectas perpendiculares", "Circunferencia"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras resolver sistemas lineales en la [Clase 03](/cursos/matematicas-i/matematicas-i-clase-03-factorizacion-racionales-y-fracciones-parciales), cerramos la **Unidad 2** conectando el álgebra con la geometría analítica (`2.12` y `2.13` del programa oficial), apoyándonos en el tratamiento visual de Zill (Zill & Wright, 2011; Grajales et al., 2015).

La línea recta es la pieza geométrica central del cálculo diferencial: toda recta tangente a una curva se construye con la ecuación punto-pendiente, y en economía las restricciones presupuestarias `$(p_1 x_1 + p_2 x_2 = I)$`, los costos lineales y las curvas de Phillips lineales son rectas en el plano.

## Definición de Variables y Supuestos

- `$P_1(x_1, y_1), P_2(x_2, y_2) \in \mathbb{R}^2$`: puntos distintos en el plano cartesiano.
- `$m = \frac{\Delta y}{\Delta x} = \frac{y_2 - y_1}{x_2 - x_1}$`: **pendiente** de una recta no vertical `$(x_1 \ne x_2)$`.
- `$b$`: ordenada en el origen `$((0, b))$`.
- `$(h, k)$` y `$r > 0$`: centro y radio de una circunferencia.

## Desarrollo Analítico y Visual

Formalizamos las fórmulas métricas del plano, las formas de la ecuación lineal, los criterios de paralelismo y perpendicularidad, y la ecuación de la circunferencia.

### Paso 1: Distancia entre Dos Puntos y Punto Medio

Por el teorema de Pitágoras aplicado al triángulo rectángulo formado por `$P_1$` y `$P_2$`, la **distancia** `$d(P_1, P_2)$` y el **punto medio** `$M$` están dados por:

$$
d(P_1, P_2) = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}, \qquad M = \left(\frac{x_1 + x_2}{2},\, \frac{y_1 + y_2}{2}\right) \tag{M1-4.1}
$$

### Paso 2: Pendiente y Ecuaciones de la Recta

La pendiente `$m = \frac{y_2 - y_1}{x_2 - x_1}$` es invariante ante la elección de cualquier par de puntos sobre la recta (por semejanza de triángulos). Si `$m > 0$`, la recta asciende; si `$m < 0$`, desciende; si `$m = 0$`, es horizontal `$(y = b)$`; y si `$x_1 = x_2$`, es vertical —`$x = a$`, con pendiente indefinida).

1. **Punto-pendiente:** `$y - y_1 = m(x - x_1)$`.
2. **Pendiente-intercepto:** `$y = mx + b$`.
3. **Ecuación lineal general:** `$Ax + By + C = 0$` —`$A, B$` no ambos cero).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/rectas-pendientes-light.svg" alt="Panel doble con triángulos semejantes para la pendiente constante m y rectas perpendiculares a 90°." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/rectas-pendientes-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: invarianza de la pendiente por semejanza y condición de perpendicularidad m₁·m₂ = −1.</figcaption>
</figure>

> **Intuición económica:** En la restricción presupuestaria `$p_1 x_1 + p_2 x_2 = I$`, al despejar `$x_2 = \frac{I}{p_2} - \frac{p_1}{p_2} x_1$`, la pendiente negativa `$m = -p_1/p_2$` mide exactamente el **costo de oportunidad** de una unidad del bien 1 en términos del bien 2.

### Paso 3: Rectas Paralelas y Perpendiculares

Dadas dos rectas no verticales `$L_1, L_2$` con pendientes `$m_1, m_2$`:

- `$L_1 \parallel L_2 \iff m_1 = m_2$` (con interceptos distintos).
- `$L_1 \perp L_2 \iff m_1 \cdot m_2 = -1$`, es decir `$m_2 = -\frac{1}{m_1}$`.

*(Ver la figura `rectas-pendientes` mostrada arriba para esta comparación.)*

### Paso 4: Ecuación de la Circunferencia

Una **circunferencia** de centro `$(h, k)$` y radio `$r > 0$` es el lugar geométrico de los puntos `$(x, y)$` cuya distancia a `$(h, k)$` es `$r$`:

$$
(x - h)^2 + (y - k)^2 = r^2 \tag{M1-4.2}
$$

Al desarrollar `(2)` se obtiene la forma general `$x^2 + y^2 + Dx + Ey + F = 0$`, desde la cual se recuperan centro y radio **completando los cuadrados** en `$x$` y en `$y$`.

> **Common misconception:** Asumir que toda ecuación cuadrática `$x^2 + y^2 + Dx + Ey + F = 0$` representa una circunferencia real. Si al completar cuadrados el término derecho resulta negativo `$(r^2 < 0)$`, el conjunto solución es vacío; si es cero `$(r^2 = 0)$`, degenera en un único punto `$(h, k)$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/circunferencia-tangente-light.svg" alt="Circunferencia (x-3)^2 + (y-4)^2 = 4 con centro (3, 4), radio r = 2 y recta tangente perpendicular en P." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/circunferencia-tangente-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: circunferencia de radio 2 y perpendicularidad entre el radio y la recta tangente.</figcaption>
</figure>

## Mini-glosario

- **Pendiente:** Razón constante entre el desplazamiento vertical `$\Delta y$` y el horizontal `$\Delta x$` de una recta no vertical.
- **Rectas perpendiculares:** Rectas cuyo ángulo de intersección es `$90^\circ$`, cumpliendo `$m_1 m_2 = -1$` cuando ninguna es vertical.
- **Circunferencia:** Lugar geométrico de puntos equidistantes de un centro fijo `$(h, k)$` a distancia `$r > 0$`.

> **What's next:** En la [Clase 05: Desigualdades, Valor Absoluto y Funciones](/cursos/matematicas-i/matematicas-i-clase-05-desigualdades-valor-absoluto-y-funciones) iniciamos la Unidad 3 estudiando el orden en `$\mathbb{R}$` y el concepto formal de función y sus transformaciones.
