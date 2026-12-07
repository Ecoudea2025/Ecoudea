---
title: "Clase 07: Gravitación, Precios de Mercado y Modelo de Boggio"
course: "economia-clasica"
order: 34
classType: "clase"
description: "Regla Cantillon-Smith, gravitación y mano invisible en competencia real vs. teórica, aportes de Ricardo y Marx, y modelo dinámico de Boggio."
bloom: "entender, aplicar, analizar, evaluar"
prerequisites: "economia-clasica-6"
math: true
interactive: true
unit: "Módulo II: Formalización Matricial y Dinámica Clásica"
---

# Gravitación, Precios de Mercado y Modelo de Boggio

## Motivación y Puente Conceptual

> **Conexión previa:** En la **Clase 6** cerramos la teoría de los precios de producción de equilibrio en Sraffa. Sin embargo, en una sociedad descentralizada sería un azar extraordinario que los mercados operen exactamente al nivel de equilibrio. En esta clase abordamos el problema dinámico central: ¿cómo se forman los **precios de mercado** en desequilibrio y por qué gravitan en torno a los precios naturales (Smith, 1958; Bolaños, 2012)?

La teoría de los precios naturales describe un estado de reposo donde la rentabilidad es uniforme `($r_1 = r_2 = \dots = r_n$)` y los capitalistas no compiten entre ramas. Lo cotidiano en el capitalismo es el desequilibrio: decisiones privadas incompatibles generan precios corrientes distintos a los naturales y tasas de ganancia desiguales. Para demostrar que el mercado descentralizado no es caótico sino un sistema autorregulado *a posteriori*, los economistas clásicos formulan la **teoría de la gravitación** alrededor de los precios naturales, evaluando tanto las condiciones de competencia teórica perfecta como los obstáculos de la competencia real y su formalización dinámica moderna.

## Regla Cantillon-Smith y Mecanismo de Dualidad Cruzada

Inspirado en Richard Cantillon (cantillon1950), Adam Smith distingue en el Capítulo VII de *La Riqueza* entre el **precio natural**,`$p_i$`, centro de gravedad estructural— y el **precio de mercado**,`$p_{it}$`, precio efectivo del período `$t$`, . En el período `$t$`, el precio de mercado resulta de confrontar dos fuerzas anónimas:

1. **Oferta de mercado `($y_{it}$)`:** Cantidad física llevada al mercado por los productores del bien `$i$` en el período `$t$`.
2. **Demanda efectiva `($y_i p_i$)`:** Poder de compra total de quienes están dispuestos a pagar el precio natural del bien `$i$`, que se asume fijo en valor durante el ajuste.

El cociente entre la demanda efectiva en valor y la cantidad ofrecida constituye la **regla Cantillon-Smith** de formación de precios de desequilibrio:

$$
\begin{align*}
p_{it} = \frac{y_i p_i}{y_{it}} \\tag{ec34-1}
\end{align*}
$$

Una vez formado `$p_{it}$`, si `$y_{it} < y_i$` resulta `$p_{it} > p_i$` —y `$r_{it} > r$`, atrayendo capitales y trabajo hacia el sector `$i$` para ampliar la oferta en `$t+1$`. Si `$y_{it} > y_i$`, ocurre lo inverso,`$p_{it} < p_i$` y `$r_{it} < r$`, expulsando recursos hacia otras ramas. Este bucle de retroalimentación entre cantidades y precios se denomina **dualidad cruzada** (Bolaños, 2012).

## Competencia Teórica, Competencia Real y Papel del Estado

| Dimensión en Smith | Competencia Teórica (Teoría Pura) | Competencia Real (Teoría No Pura) |
| :--- | :--- | :--- |
| **Norma dominante** | Libertad individual absoluta; libre movilidad de capital y trabajo | Conflicto entre libertad individual y **justicia social** (simpatía) |
| **Comportamiento del mercado** | Mano invisible: gravitación fluida hacia el equilibrio óptimo | Obstáculos reales bloquean la gravitación y crean rentas monopólicas |
| **Papel del Estado** | **Estado mínimo:** defensa, justicia penal y obras públicas básicas | **Regulación activa:** leyes antimonopolio, impuestos selectivos, tope al interés |
| **Derivación ideológica** | Base del liberalismo del siglo XIX y del neoliberalismo moderno | Base del nuevo liberalismo regulado y keynesiano del siglo XX |

En la competencia real, Smith identifica cuatro obstáculos que impiden que `$p_{it}$` converja al precio natural: secretos del comercio (demanda extraordinaria oculta), secretos tecnológicos (cuasi-rentas temporales), monopolios naturales o legales (los más graves y duraderos) y privilegios exclusivos de corporaciones laborales (smith1988). Por ello, Smith nunca fue un partidario ciego del *laissez-faire*: si el egoísmo sin normas destruye la competencia mediante monopolios, el Estado debe reglamentar la libertad económica para preservar el interés general.

### Aportes de David Ricardo y Karl Marx a la Gravitación

- **David Ricardo:** Precisa que la movilidad del capital no implica trasladar físicamente máquinas de una fábrica a otra, sino reasignar el **capital circulante financiero** (crédito bancario e inversiones nuevas) hacia los sectores con mayor tasa de beneficio. Además, argumenta que la demanda responde más a gustos y demografía que a los precios (ricardo1959).
- **Karl Marx:** En el Libro III de *El Capital* desdobla la competencia en dos niveles: la **competencia intra-industrial** (que nivela los costos individuales en un único valor de mercado sectorial) y la **competencia inter-industrial** (migración de capitales entre ramas que nivela la tasa general de ganancia) (marx1974).

> **Intuición económica:** La "mano invisible" smithiana no es magia ni ausencia de Estado: es la metáfora de un proceso descentralizado de dualidad cruzada que solo funciona cuando la ley impide los monopolios y garantiza la libre entrada de capitales.

## Demostración Formal: El Modelo de Boggio (1987)

Para superar el nivel meramente intuitivo de los clásicos antiguos, (boggio1987) formaliza la **dualidad cruzada pura** en tiempo continuo mediante dos ecuaciones acopladas para cada bien `$i = 1, \dots, n$`:

$$
\begin{align*}
p_{it} - p_i &= \phi(y_i - y_{it}) \\tag{ec34-2} \\
\dot{y}_i &= \varphi(p_{it} - p_i) \\tag{ec34-3}
\end{align*}
$$

donde `$\phi$` y `$\varphi$` son funciones continuas estrictamente crecientes que pasan por cero `($\phi(0) = \varphi(0) = 0$)` y `$\dot{y}_i = dy_{it}/dt$`. Sustituyendo (2) en (3) obtenemos:

$$
\begin{align*}
\dot{y}_i = \varphi[\phi(y_i - y_{it})] \\tag{ec34-4}
\end{align*}
$$

### Prueba de Estabilidad Global Asintótica

Analicemos la derivada temporal de la brecha de cantidades `$(y_i - y_{it})$`:

$$
\begin{align*}
\frac{d(y_i - y_{it})}{dt} = -\frac{dy_{it}}{dt} = -\dot{y}_i = -\varphi[\phi(y_i - y_{it})] \\tag{ec34-5}
\end{align*}
$$

- Si `$y_i - y_{it} > 0$` (escasez), entonces `$\dot{y}_i > 0$` y `$\frac{d|y_i - y_{it}|}{dt} < 0$`: la brecha se reduce.
- Si `$y_i - y_{it} < 0$` (abundancia), entonces `$\dot{y}_i < 0$` y `$\frac{d|y_i - y_{it}|}{dt} < 0$`: la brecha también se reduce.

En consecuencia, `$\lim_{t \to \infty} y_{it} = y_i$` y `$\lim_{t \to \infty} p_{it} = p_i$`: el equilibrio es **globalmente asintóticamente estable**.

### Simulación Numérica Completa (Ejemplo 14 de Bolaños)

Sea un mercado con precio natural `$p_i = 4$` y demanda natural `$y_i = 9$` —demanda efectiva `$y_i p_i = 36$`, . Las ecuaciones específicas de Boggio son:

$$
\begin{align*}
p_{it} = \frac{36}{y_{it}}, \qquad \dot{y}_i = \frac{1}{2}(p_{it} - 4) = \frac{18}{y_{it}} - 2 \\tag{ec34-6}
\end{align*}
$$

Partiendo de una escasez inicial `$y_{i1} = 3$`, la primera iteración arroja `$p_{i1} = 36/3 = 12$` y `$\dot{y}_{i1} = 18/3 - 2 = 4$`, por lo que en `$t=2$` la oferta sube a `$y_{i2} = 3 + 4 = 7$`, bajando el precio a `$p_{i2} = 36/7 = 5.143$` con ajuste `$\dot{y}_{i2} = 0.571$`, hasta alcanzar exactamente el equilibrio `$(y_i = 9, p_i = 4)$`.

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-gravitacion-boggio-light.svg" alt="Evolución temporal de precios de mercado e hipérbola de demanda efectiva y*p = 36." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-gravitacion-boggio-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: convergencia del precio de mercado hacia p* = 4 desde escasez o abundancia (izquierda) sobre la hipérbola de demanda efectiva yᵢₜ·pᵢₜ = 36 (derecha).</figcaption>
</figure>

> **Advertencia metodológica:** El propio Boggio advierte tres limitaciones de este modelo elemental: supone constante el valor de la demanda efectiva `($y_{it}p_{it} = 36$)`, ignora las demandas interindustriales de insumos y asume que un precio alto `($p_{it} > p_i$)` siempre implica una tasa de ganancia alta `($r_{it} > r$)`, lo cual puede fallar si los insumos del sector también están caros en desequilibrio (Bolaños, 2012).

### Simulador Interactivo: Gravitación Clásica y Demanda Efectiva

Modifica la oferta inicial $y_0$, la demanda efectiva $D$ y la velocidad de ajuste $\alpha$ para visualizar cómo $p_{it}$ gravita hacia $p^*$ sobre la hipérbola $y_{it}p_{it} = D$:

<eco-lab model="gravitacion-boggio-torrens" layout="3"></eco-lab>

## Mini-glosario

- **Regla Cantillon-Smith:** Mecanismo de formación del precio de mercado como cociente entre demanda efectiva en valor y cantidad ofrecida `($p_{it} = y_i p_i / y_{it}$)`.
- **Dualidad cruzada:** Mecanismo dinámico en el que los excesos de demanda ajustan los precios y los diferenciales de rentabilidad ajustan las cantidades producidas.
- **Competencia real:** Funcionamiento empírico de los mercados sujeto a monopolios, secretos técnicos y fricciones que requieren regulación estatal.
- **Estabilidad global asintótica:** Propiedad matemática según la cual, desde cualquier condición inicial de desequilibrio, la trayectoria converge al equilibrio cuando `$t \to \infty$`.

> **Siguiente paso:** En la **Clase 8** (cierre del curso) estudiaremos la alternativa contemporánea a la teoría de la gravitación: la **teoría de los precios de reproducción** de Robert Torrens y de Benetti, Bidard y Klimovsky (BBK), donde equilibrio y desequilibrio se unifican en un solo sistema matricial dinámico.
