---
title: "Clase 11: Equilibrio Bayesiano Perfecto (PBE): Creencias y Racionalidad Secuencial"
course: "teoria-de-juegos"
order: 12
classType: "clase"
description: "Por qué el ENPS falla cuando no existen subjuegos propios en árboles con información imperfecta; los cuatro requisitos del Equilibrio Bayesiano Perfecto (PBE), distinción con WPBE y el Requisito 5."
math: true
unit: "Unidad 3: Refinamientos del Equilibrio de Nash"
conceptos: ["Equilibrio Bayesiano Perfecto", "Racionalidad secuencial", "Regla de Bayes", "WPBE"]
---

## El Límite del ENPS: Cuando No Hay Subjuegos Propios

En la Clase 09 vimos que el Equilibrio Perfecto en Subjuegos (ENPS) elimina amenazas no creíbles exigiendo un Equilibrio de Nash en cada subjuego propio. Pero, **¿qué ocurre cuando un árbol dinámico tiene información imperfecta y *no existen* subjuegos propios internos?** En ese caso, el único subjuego propio es el juego completo, por lo que el ENPS no descarta nada y vuelve a ser idéntico al simple Equilibrio de Nash.

Observa el siguiente **Ejemplo 1** de la gráfica:
* El Jugador 1 elige `$A$` (termina con `$(0, 2)$`), `$B$` o `$C$`.
* Si 1 elige `$B$` o `$C$`, el Jugador 2 entra a jugar en un **único conjunto de información `$h \in H_2$`** sin saber si 1 jugó `$B$` o `$C$`.
* Allí el Jugador 2 elige `$a$` (`$(2, 1)$` tras `$B$`, `$(1, 1)$` tras `$C$`) o `$b$` (`$(-1, -1)$` tras `$B$`, `$(-2, 0)$` tras `$C$`).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/pbe-ejemplo1-creencias-light.svg" alt="Árbol en forma extensiva (Ejemplo 1 de PBE) con conjunto de información h del Jugador 2 ponderado por creencias (mu, 1-mu), mostrando que (B, a) con mu=1 es el único PBE." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/pbe-ejemplo1-creencias-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: juego sin subjuegos propios internos donde la acción b está dominada bajo cualquier creencia mu, descartando el ENPS (A, b).</figcaption>
</figure>

Como no hay subjuegos propios internos, **ambos** equilibrios de Nash en estrategias puras —`$(A, b)$` y `$(B, a)$`— son también ENPS. Sin embargo, `$(A, b)$` es completamente irracional: sea cual sea la probabilidad subjetiva `$(\mu, 1 - \mu)$` que el Jugador 2 asigne a los dos nodos de `$h$`, sus pagos esperados son:

$$
\begin{align*}
\pi_2(s_1, a \mid \mu, h) &= (1)\mu + (1)(1 - \mu) = 1 \\
\pi_2(s_1, b \mid \mu, h) &= (-1)\mu + (0)(1 - \mu) = -\mu
\end{align*}
$$

Para **todo** `$\mu \in [0, 1]$`, se cumple `$1 > -\mu$`. La amenaza del Jugador 2 de jugar `$b$` no es creíble bajo ninguna conjetura posible. Necesitamos un concepto que incorpore explícitamente **las creencias dentro de los conjuntos de información**.

---

## Los 4 Requisitos del Equilibrio Bayesiano Perfecto (PBE)

Siguiendo a Kreps & Wilson (1982) y Fudenberg & Tirole (1991), un **Equilibrio Bayesiano Perfecto (PBE)** eleva las **creencias** al mismo rango formal que las **estrategias**. Un PBE es un par `(estrategias, sistema de creencias)` que satisface cuatro requisitos:

### Requisito 1: Sistema de Creencias
En cada conjunto de información `$h$` donde debe mover, el jugador especifica una **conjetura** (distribución de probabilidad subjetiva) sobre en qué nodo dentro de `$h$` se encuentra.

### Requisito 2: Racionalidad Secuencial
Dadas sus conjeturas en cada `$h$` y las estrategias futuras de los demás jugadores, la estrategia de cada jugador debe ser **óptima** (maximizar su pago esperado) a partir de ese conjunto de información en adelante.

### Requisito 3: Consistencia Bayesiana Dentro de la Trayectoria de Equilibrio
Para distinguir creencias arbitrarias de creencias razonables, definimos:
* Un conjunto de información está **dentro de la trayectoria de equilibrio** si se alcanza con **probabilidad estrictamente positiva** cuando se juegan las estrategias de equilibrio.
* Está **fuera de la trayectoria de equilibrio** si tiene probabilidad cero de ser alcanzado.

El Requisito 3 exige que, en todo `$h$` **dentro** de la trayectoria, las creencias se calculen aplicando la **Regla de Bayes** a las estrategias de equilibrio. Por ejemplo:
* En el Ejemplo 1 anterior, bajo el equilibrio `$(B, a)$`, el Jugador 1 elige `$B$` con probabilidad `1` y `$C$` con probabilidad `0`, luego el Jugador 2 debe creer `$\mu = 1$`.
* Si en un equilibrio mixto el Jugador 1 jugara `$\sigma_1^* = (\sigma_{1A}^*, \sigma_{1B}^*, \sigma_{1C}^*)$` con `$\sigma_{1B}^* + \sigma_{1C}^* > 0$`, la Regla de Bayes obliga a que:

$$
\begin{align*}
\mu = \frac{\sigma_{1B}^*}{\sigma_{1B}^* + \sigma_{1C}^*}
\end{align*}
$$

### Requisito 4: Consistencia Fuera de la Trayectoria de Equilibrio
En conjuntos de información **fuera** de la trayectoria de equilibrio, las conjeturas también deben determinarse según la Regla de Bayes y las estrategias de los jugadores **donde sea posible** (por ejemplo, si un subjuego propio fuera de la senda tiene una estructura bayesiana bien definida).

---

## PBE vs. WPBE (Equilibrio Bayesiano Perfecto Débil)

Sorprendentemente, aunque en juegos de información perfecta PBE y ENPS coinciden, en juegos arbitrarios con 3 o más jugadores un perfil que satisface solo los Requisitos 1 a 3 —llamado **Equilibrio Bayesiano Perfecto Débil (WPBE)**— **puede no ser un ENPS**:

* Considera el árbol de 3 jugadores (diapositiva 15): 1 elige `$B$` `$((1, 0, 3))$` o `$A$` (lleva a 2). Tras `$A$`, 2 elige `$X$` o `$Y$`, y luego 3 decide `$C$` o `$D$` sin observar si 2 eligió `$X$` o `$Y$`.
* Sus equilibrios de Nash son `$\{(A, X, C), (B, Y, C), (B, X, D)\}$`.
* En el subjuego propio que comienza en 2, el único equilibrio es `$(X, C)$`, por lo que el **único ENPS** es `$(A, X, C)$` (que también es PBE con `$\mu = 0$`).
* ¿Qué pasa con `$(B, X, D)$`? Si 3 pudiera fijar arbitrariamente su creencia fuera de la senda en `$\hat{\mu} = 1$` (creyendo que 2 jugó `$Y$`), entonces `$D$` sería óptimo para 3 `$(2 > 0)$`, y ante `$D$` el Jugador 1 preferiría `$B$` `$(1 > 0)$`. Así, `$(B, X, D)$` con `$\hat{\mu} = 1$` cumple los Requisitos 1–3 y es un **WPBE**, pero viola el **Requisito 4** (porque la estrategia de 2 es `$X$`, que obliga a `$\mu = 0$`, y con `$\mu = 0$` el Jugador 3 elegiría `$C$`).

### Requisito 5 (Refinamiento Adicional)
En ocasiones incluso el PBE admite equilibrios sostenidos por creencias pesimistas ilógicas fuera de la senda. El **Requisito 5** exige que, siempre que sea posible, las conjeturas fuera de la trayectoria de equilibrio asignen **probabilidad cero** a los nodos que solo pueden alcanzarse si otro jugador utiliza una **estrategia estrictamente dominada**.
