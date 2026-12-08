---
title: "Práctica 04: Taller 4 Resuelto (Bayes-Nash, PBE y Señalización)"
course: "teoria-de-juegos"
order: 18
classType: "practica"
description: "Solución paso a paso de los 9 problemas del Cuarto Taller: juegos bayesianos, Cournot con costos inciertos, Bertrand asimétrico, Regla de Bayes y PBE."
math: true
unit: "Unidad 4: Información Incompleta y Señalización"
bloom: [aplicar, analizar, evaluar]
conceptos: ["Equilibrio de Bayes-Nash", "PBE", "Regla de Bayes", "Señalización"]
---

> **Repaso previo (Recorderis):** Este taller evalúa la Unidad 4 completa: [Clase 12 (Juegos Bayesianos)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-12-juegos-bayesianos-harsanyi), [Clase 13 (Equilibrio Bayesiano Perfecto)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-13-equilibrio-bayesiano-perfecto) y [Clase 14 (Señalización: Beer-Quiche y Spence)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-14-senalizacion-beer-quiche-spence).

## Cerrando el Curso con el Cuarto Taller Completo

Este último taller reúne los 9 problemas de la Unidad 4 sobre juegos estáticos con información incompleta (Bayes-Nash) y juegos dinámicos de señalización (Equilibrio Bayesiano Perfecto). Aquí tienes cada punto resuelto paso a paso.

## Problemas 1 a 4: Conceptos BG, Dilema Incompleto y Cournot Bayesiano

**Problema 1 (Preguntas conceptuales sobre Juegos Bayesianos):**
* **Solución:** la **transformación de Harsanyi** convierte un juego donde los jugadores desconocen los pagos rivales en un juego con un movimiento previo de la Naturaleza que sortea los tipos privados bajo una distribución comúnmente conocida. El Equilibrio de Bayes-Nash exige que cada tipo de jugador maximice su pago esperado condicional a su propia información privada.

**Problema 2 (Dilema del Prisionero con información incompleta):** el Jugador 1 es siempre normal, pero el Jugador 2 es normal con probabilidad $1 - p$ o cooperativo con probabilidad $p$.
* **Solución:** como ser cooperativo le da utilidad extra por cooperar cuando el otro coopera, el tipo cooperativo elige `No confesar` mientras el normal sigue confesando. El Jugador 1 evalúa su pago esperado frente a $p$ y $1 - p$: si $p$ supera el umbral crítico del juego, incluso el Jugador 1 normal puede encontrar rentable cooperar o sostener cooperación condicionada!

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-dilema-umbral-light.svg" alt="Umbral de probabilidad p en el Dilema del Prisionero con información incompleta" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-dilema-umbral-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>
**Problema 3 (Juego `R/NR` vs `NE/E`):** planteamos la matriz de pagos esperada por cada tipo, calculamos la mejor respuesta de cada tipo privado y verificamos qué umbral de probabilidad sobre los tipos sostiene un Equilibrio de Bayes-Nash separador o agrupador.

**Problema 4 (Cournot con costos inciertos `c in {1, 2}`):** la Firma 1 tiene costo conocido $c_1$ y demanda $P = a - Q$. La Firma 2 tiene costo bajo $c_B = 1$ con probabilidad $\theta$ o costo alto $c_A = 2$ con probabilidad $1 - \theta$.
* **Solución:** la Firma 2 conoce su costo real, así que sus mejores respuestas son:
  $$
  \begin{aligned}
  q_2^*(1) = \frac{a - 1 - q_1}{2}, \qquad q_2^*(2) = \frac{a - 2 - q_1}{2}
  \end{aligned}
  $$
  La Firma 1 maximiza su beneficio esperado:
  $$
  \begin{aligned}
  E[\pi_1] = \theta(a - q_1 - q_2^*(1) - c_1)q_1 + (1-\theta)(a - q_1 - q_2^*(2) - c_1)q_1
  \end{aligned}
  $$
  cuya mejor respuesta depende del costo esperado $\bar{c}_2 = \theta(1) + (1-\theta)(2) = 2 - \theta$. Resolviendo el sistema simultáneo de tres ecuaciones con tres incógnitas obtenemos ($q_1^*, q_2^*(1), q_2^*(2)$) en equilibrio bayesiano.

## Problemas 5 a 9: Batalla Señalizada, Bertrand Asimétrico y Figuras PBE

**Problema 5 (Batalla de los Sexos como juego de señalización):** quien invita elige primero qué mensaje o plan proponer según su tipo privado (sociable o esquivo), y la pareja actualiza su creencia por Regla de Bayes antes de aceptar ir al estadio o al cine.

**Problema 6 (Bertrand asimétrico con $b_A > b_B$ ):** con demandas diferenciadas y costos privados, cada firma fija su precio óptimo igualando su ingreso marginal esperado al costo propio, obteniendo precios de equilibrio crecientes en su costo privado y en la sensibilidad cruzada del rival.

**Problema 7 (Regla de Bayes en Juegos Bayesianos):** dada una distribución a priori $P(t_1, t_2)$, las creencias interinas de cada jugador se calculan mediante $P(t_{-i} \mid t_i) = P(t_i, t_{-i}) / \sum_{t'_{-i}} P(t_i, t'_{-i})$, garantizando que las conjeturas sobre el rival sean probabilísticamente consistentes.

**Problema 8 (Figura 1 de señalización - PBE):**

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig1-light.svg" alt="Árbol de señalización de la Figura 1 del Taller 4" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig1-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>
* **Solución:** verificamos primero candidatos **agrupadores** donde ambos tipos ( $t_1$ y $t_2$) eligen el mismo mensaje ( $m_1$ o $m_2$). En el mensaje elegido, la creencia del receptor iguala a la probabilidad a priori de la Naturaleza ($\mu = p$); en el mensaje fuera de equilibrio asignamos una creencia $\mu'$ que sostenga la respuesta del receptor sin darle incentivos a ningún tipo para desviarse. Luego revisamos candidatos **separadores** ( $t_1 \to m_1, t_2 \to m_2$ y viceversa), donde el receptor descubre el tipo con certeza ( $\mu = 1$ o $\mu = 0$) y confirmamos si ninguno de los dos tipos quiere imitar al otro.

**Problema 9 (Figura 2 de señalización - PBE):**

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig2-light.svg" alt="Árbol de señalización de la Figura 2 del Taller 4" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>
* **Solución:** aplicamos exactamente el mismo protocolo de los 4 Requisitos del PBE: probamos los dos perfiles agrupadores y los dos perfiles separadores, calculamos las creencias bayesianas en la trayectoria, despejamos el rango de creencias fuera de trayectoria que impide desvíos rentables y aplicamos el Criterio Intuitivo para descartar agrupamientos sostenidos por creencias inverosímiles.

## Mini-glosario

* **Creencia a priori:** probabilidad inicial asignada por la Naturaleza a cada tipo antes de que se observe cualquier acción.
* **Creencia interina:** probabilidad condicional actualizada que un jugador forma tras conocer su propio tipo privado.
* **Desvío fuera de trayectoria:** acción elegida por un emisor que tenía probabilidad cero bajo el equilibrio propuesto y obliga al receptor a formar una conjetura no determinada por Bayes.

## Referencias

* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Cho, I. K., y Kreps, D. M. (1987). Signaling games and stable equilibria. *The Quarterly Journal of Economics*, 102(2), 179-221.
