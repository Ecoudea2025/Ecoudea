---
title: "Clase 11: Preferencias Reveladas, Dotaciones y Oferta de Trabajo"
course: "microeconomia-i"
order: 11
classType: "clase"
description: "Axiomas WARP y SARP de preferencias reveladas, índices de precios de Laspeyres y Paasche, elección con dotaciones iniciales y curva de oferta de trabajo."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Índice de cantidades de Laspeyres , `$L_Q$`", "Índice de cantidades de Paasche , `$P_Q$`", "Preferencia revelada", "Dotación inicial", "Demanda neta"]
---

¿Es posible contrastar la consistencia racional de un consumidor observando únicamente sus precios y cestas compradas, sin asumir ninguna función de utilidad? La teoría de las **Preferencias Reveladas** responde afirmativamente, y su combinación con el análisis de **dotaciones iniciales** permite modelar el mercado laboral desde la elección entre consumo y ocio (Varian, 2014).

## Preferencias reveladas: WARP y SARP

Sean `$x^0$` la cesta elegida bajo los precios `$p^0$` y `$x^1$` una cesta distinta asequible bajo `$p^0$`, es decir, `$p^0 \cdot x^0 \ge p^0 \cdot x^1$`. Decimos que `$x^0$` se **revela directamente preferida** a `$x^1$` , `$x^0 R^D x^1$`, porque el consumidor pudo comprar `$x^1$` pero eligió `$x^0$` (Mas-Colell et al., 1995).

El **Axioma Débil de las Preferencias Reveladas (WARP)** exige que si `$x^0$` se revela directamente preferida a `$x^1$` (con `$x^0 \neq x^1$` en este caso), entonces `$x^1$` nunca puede revelarse directamente preferida a `$x^0$`:

$$
\begin{align*}
p^0 \cdot x^0 \ge p^0 \cdot x^1 \quad \text{y} \quad x^0 \neq x^1 \implies p^1 \cdot x^1 < p^1 \cdot x^0
\end{align*}
$$

Una violación de WARP indica inconsistencia en dos observaciones. Para tres o más periodos, la consistencia exige el **Axioma Fuerte de las Preferencias Reveladas (SARP)**: si `$x^0$` se revela indirectamente preferida a `$x^k$` a través de una cadena , `$x^0 R^D x^1 R^D \dots R^D x^k$`, entonces `$x^k$` no puede revelarse preferida a `$x^0$` (Varian, 2014). El Teorema de Afriat demuestra que un conjunto finito de datos puede ser generado por la maximización de una utilidad bien comportada si y solo si satisface SARP.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-13-preferencia-revelada-warp-light.svg" alt="Violación gráfica del Axioma Débil de Preferencias Reveladas (WARP)" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-13-preferencia-revelada-warp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: violación gráfica del Axioma Débil de Preferencias Reveladas (WARP).</figcaption>
</figure>

## Números índice: Laspeyres, Paasche e indiciación de pensiones

Las preferencias reveladas fundamentan la evaluación del bienestar mediante índices de precios entre un periodo base `$(p^0, x^0)$` y un periodo actual `$(p^1, x^1)$` (Varian, 2014):
- **Índice de cantidades de Laspeyres , `$L_Q$`:** `$L_Q = \frac{p^0 \cdot x^1}{p^0 \cdot x^0}$`. Si `$L_Q < 1$`, entonces `$p^0 \cdot x^1 < p^0 \cdot x^0$` y `$x^0$` es estrictamente mejor que `$x^1$`.
- **Índice de cantidades de Paasche , `$P_Q$`:** `$P_Q = \frac{p^1 \cdot x^1}{p^1 \cdot x^0}$`. Si `$P_Q > 1$`, entonces `$p^1 \cdot x^1 > p^1 \cdot x^0$` y `$x^1$` es estrictamente mejor que `$x^0$`.

En la práctica, ajustar una pensión multiplicándola por el índice de precios de Laspeyres , `$L_P = \frac{p^1 \cdot x^0}{p^0 \cdot x^0}$`, sobrecompensa al pensionado, porque le permite seguir comprando su cesta antigua `$x^0$` y además sustituir hacia bienes que se abarataron relativamente.

## Elección con dotaciones iniciales y oferta de trabajo

Hasta aquí el ingreso `$W$` era exógeno. Cuando el consumidor posee una **dotación inicial** física `$\omega = (\omega_1, \omega_2)$` que puede vender o comprar a precios `$(p_1, p_2)$`, su ingreso monetario se vuelve endógeno al valor de mercado de su dotación:

$$
\begin{align*}
p_1 x_1 + p_2 x_2 &= p_1 \omega_1 + p_2 \omega_2 \iff p_1(x_1 - \omega_1) + p_2(x_2 - \omega_2) = 0
\end{align*}
$$

La cantidad `$x_1 - \omega_1$` representa la **demanda neta**: si `$x_1 > \omega_1$`, el individuo es comprador neto del bien 1; si `$x_1 < \omega_1$`, es vendedor neto. Gráficamente, cualquier cambio en `$p_1$` hace rotar la recta presupuestaria alrededor del punto fijo `$\omega$`. Al incorporar este efecto riqueza de la dotación en la **Ecuación de Slutsky con dotaciones**, resulta (Varian, 2014):

$$
\begin{align*}
\frac{\partial x_1^*}{\partial p_1} &= \frac{\partial x_1^h}{\partial p_1} + (\omega_1 - x_1^*) \frac{\partial x_1^*}{\partial W}
\end{align*}
$$

> **Intuición económica:** Si un hogar es vendedor neto de un bien , `$\omega_1 > x_1^*$`, un aumento en `$p_1$` eleva el valor de su dotación, generando un efecto riqueza positivo adicional que aumenta su consumo si el bien es normal.

Esta estructura modela directamente la **oferta de trabajo**. Sea `$C$` el consumo de bienes (precio `$p$` en este caso), `$R$` las horas de ocio y `$\bar{R}$` la dotación total de tiempo disponible (por ejemplo 24 horas diarias o 168 semanales), mientras las horas trabajadas son `$L = \bar{R} - R$` al salario nominal `$w$` (Varian, 2014). La restricción presupuestaria completa es:

$$
\begin{align*}
p C + w R &= w \bar{R} + M_0
\end{align*}
$$

donde `$M_0$` es el ingreso no laboral y `$w$` representa el costo de oportunidad de una hora de ocio. Si el salario `$w$` sube, el individuo es vendedor neto de ocio , `$\bar{R} - R > 0$`: el efecto sustitución reduce el ocio (aumenta `$L$` en este caso), pero si el ocio es un bien normal, el efecto riqueza positivo lo incentiva a disfrutar más ocio (reduce `$L$` en este caso). Cuando a salarios muy altos predomina el efecto riqueza, la curva de oferta de trabajo se **dobla hacia atrás**. Asimismo, pagar una prima por horas extra eleva el salario marginal solo después de cierto umbral, generando un quiebre en la restricción que estimula trabajar más sin el efecto riqueza sobre las horas base.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-14-dotaciones-y-oferta-trabajo-light.svg" alt="Elección con dotaciones iniciales y curva de oferta de trabajo doblada hacia atrás" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-14-dotaciones-y-oferta-trabajo-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: elección con dotaciones iniciales y curva de oferta de trabajo doblada hacia atrás.</figcaption>
</figure>

> **Error común:** Evaluar el bienestar tras un aumento de salario únicamente por el cambio en las horas trabajadas. Si un trabajador decide trabajar menos horas cuando su salario sube, no está peor: está utilizando parte de su mayor riqueza real para comprar más ocio.

## Mini-glosario

- **Preferencia revelada:** Criterio empírico según el cual una cesta elegida frente a otra alternativa igualmente asequible demuestra ser preferida a esta última.
- **Dotación inicial:** Cesta física de bienes o tiempo que el agente posee antes de participar en el intercambio de mercado.
- **Demanda neta:** Diferencia entre la cantidad final consumida de un bien y su dotación inicial; positiva para compradores netos y negativa para vendedores netos.

> **Siguiente clase:** En la Clase 12 aplicaremos el modelo de dotaciones al tiempo mediante la elección intertemporal (prestamistas, prestatarios e inflación) y estudiaremos las medidas monetarias de bienestar: Excedente del Consumidor, Variación Compensatoria y Variación Equivalente.
