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

**Problema 8 (Figura 1 de señalización — PBE):**

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig1-light.svg" alt="Árbol de señalización de la Figura 1 del Taller 4" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig1-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Solución paso a paso:**
  1. **Mejores respuestas del Receptor (Jugador 2):**
     * *Tras observar $I$:* $\E[u_2(a \mid I)] = 3\mu + 4(1-\mu) = 4 - \mu$ frente a $\E[u_2(b \mid I)] = 0\mu + 1(1-\mu) = 1 - \mu$. Como $4 - \mu > 1 - \mu$ para todo $\mu \in [0,1]$, tras $I$ el Jugador 2 **siempre elige $a$**.
     * *Tras observar $D$:* $\E[u_2(a \mid D)] = 1\mu' + 0(1-\mu') = \mu'$ frente a $\E[u_2(b \mid D)] = 0\mu' + 2(1-\mu') = 2 - 2\mu'$. Luego 2 elige **$a$** si $\mu' > 2/3$ y **$b$** si $\mu' < 2/3$.
  2. **Chequeo de los 4 perfiles puros del Emisor:**
     * *Agrupador $(I, I)$:* por Bayes $\mu = 0.5 \implies 2$ juega $a$ tras $I$ ($t_1$ gana $1$, $t_2$ gana $2$). Fuera de trayectoria ($D$), si $\mu' \le 2/3$, 2 elige $b$: $t_1$ desviado gana $0 < 1$ y $t_2$ desviado gana $1 < 2$. **Es PBE:** $((I, I), (a, b), \mu = 0.5, \mu' \le 2/3)$.
     * *Agrupador $(D, D)$:* $\mu' = 0.5 < 2/3 \implies 2$ juega $b$ tras $D$ ($t_1$ gana $0$, $t_2$ gana $1$). Como tras $I$ el Jugador 2 siempre juega $a$, ambos tipos se desvían a $I$ ($1 > 0$ y $2 > 1$). **No es PBE.**
     * *Separador $(D, I)$ ($t_1 \to D, t_2 \to I$):* $\mu' = 1 > 2/3 \implies a$ tras $D$ ($t_1$ gana $2$), y $\mu = 0 \implies a$ tras $I$ ($t_2$ gana $2$). Ninguno mejora imitando al otro ($1 < 2$ y $0 < 2$). **Es PBE:** $((D, I), (a, a), \mu = 0, \mu' = 1)$.
     * *Separador $(I, D)$ ($t_1 \to I, t_2 \to D$):* $\mu = 1 \implies a$ tras $I$ ($t_1$ gana $1$), $\mu' = 0 \implies b$ tras $D$ ($t_2$ gana $1$). Pero $t_2$ desviándose a $I$ gana $2 > 1$. **No es PBE.**

**Problema 9 (Figura 2 de señalización — PBE):**

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig2-light.svg" alt="Árbol de señalización de la Figura 2 del Taller 4" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica3-senalizacion-fig2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

* **Solución paso a paso:**
  1. **Mejores respuestas del Receptor (Jugador 2):**
     * *Tras observar $I$:* $\E[u_2(a \mid I)] = 4$ frente a $\E[u_2(b \mid I)] = 1 - \mu$. Como $4 > 1 - \mu$ siempre, tras $I$ el Jugador 2 **siempre elige $a$** (dando $u_1 = 2$ a ambos tipos).
     * *Tras observar $D$:* $\E[u_2(a \mid D)] = \mu'$ frente a $\E[u_2(b \mid D)] = 2 - 2\mu'$. Elige **$a$** si $\mu' > 2/3$ y **$b$** si $\mu' < 2/3$.
  2. **Chequeo de los 4 perfiles puros del Emisor:**
     * *Agrupador $(I, I)$:* $\mu = 0.5 \implies 2$ juega $a$ tras $I$ ($t_1$ gana $2$, $t_2$ gana $2$). Si $\mu' \le 2/3$ (2 juega $b$ tras $D$), desviarse paga $0 < 2$ a $t_1$ y $1 < 2$ a $t_2$; incluso con $\mu' \ge 2/3$ (2 juega $a$ tras $D$), $t_1$ empata ($2 = 2$) y $t_2$ pierde ($0 < 2$). **Es PBE** con $\mu = 0.5$ y cualquier $\mu' \in [0, 1]$ (respuesta $(a, b)$ si $\mu' \le 2/3$ o $(a, a)$ si $\mu' \ge 2/3$).
     * *Agrupador $(D, D)$:* $\mu' = 0.5 < 2/3 \implies 2$ juega $b$ tras $D$ ($t_1$ gana $0$, $t_2$ gana $1$). Ambos se desvían a $I$ donde reciben $2$. **No es PBE.**
     * *Separador $(D, I)$ ($t_1 \to D, t_2 \to I$):* $\mu' = 1 \implies a$ tras $D$ ($t_1$ gana $2$), $\mu = 0 \implies a$ tras $I$ ($t_2$ gana $2$). Ni $t_1$ mejora en $I$ ($2 = 2$) ni $t_2$ mejora en $D$ ($0 < 2$). **Es PBE:** $((D, I), (a, a), \mu = 0, \mu' = 1)$.
     * *Separador $(I, D)$ ($t_1 \to I, t_2 \to D$):* $\mu = 1 \implies a$ tras $I$ ($t_1$ gana $2$), $\mu' = 0 \implies b$ tras $D$ ($t_2$ gana $1$). Pero $t_2$ desviándose a $I$ gana $2 > 1$. **No es PBE.**

## Mini-glosario

* **Creencia a priori:** probabilidad inicial asignada por la Naturaleza a cada tipo antes de que se observe cualquier acción.
* **Creencia interina:** probabilidad condicional actualizada que un jugador forma tras conocer su propio tipo privado.
* **Desvío fuera de trayectoria:** acción elegida por un emisor que tenía probabilidad cero bajo el equilibrio propuesto y obliga al receptor a formar una conjetura no determinada por Bayes.

## Referencias

* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Cho, I. K., y Kreps, D. M. (1987). Signaling games and stable equilibria. *The Quarterly Journal of Economics*, 102(2), 179-221.
