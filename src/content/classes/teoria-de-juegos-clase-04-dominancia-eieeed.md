---
title: "Clase 04: Dominancia Estricta, E.I.E.E.D. y Conocimiento Común de la Racionalidad"
course: "teoria-de-juegos"
order: 5
classType: "clase"
description: "Definición formal de dominancia estricta, desarrollo paso a paso del proceso iterativo E.I.E.E.D., cadena epistémica de conocimiento común de la racionalidad, juegos solubles por dominancia y sus límites."
math: true
unit: "Unidad 2: Análisis de la Forma Estratégica"
conceptos: ["Dominancia estricta", "E.I.E.E.D.", "Conocimiento común", "Soluble por dominancia"]
---

## La Pregunta Más Sencilla: ¿Qué Estrategia Nunca Debería Jugar?

Una vez representado un juego en forma estratégica `$G(\Gamma)$`, queremos predecir qué harán los jugadores. Antes de buscar equilibrios complejos, empezamos por el principio más elemental de la racionalidad: **si una estrategia es siempre peor que otra sin importar lo que hagan tus rivales, un jugador racional jamás la elegirá**.

### Definición 1: Dominancia Estricta

Sea `$G(\Gamma)$` un juego en forma estratégica. La estrategia `$s_i \in S_i$` del jugador `$i$` está **estrictamente dominada** si existe otra estrategia `$s_i^* \in S_i$` tal que, para todo perfil de estrategias de los oponentes `$s_{-i} \in S_{-i} = S_1 \times \cdots \times S_{i-1} \times S_{i+1} \times \cdots \times S_n$`:

$$
\begin{align*}
\pi_i(s_i^*, s_{-i}) > \pi_i(s_i, s_{-i}) \quad \forall s_{-i} \in S_{-i}
\end{align*}
$$

* **Notación clave:** `$s_{-i}$` representa el vector con las estrategias de **todos los jugadores excepto `$i$`** (por ejemplo, si `$N=\{1,2,3\}$`, entonces `$s_{-2} = (s_1, s_3)$`).
* **Significado intuitivo:** El pago que otorga `$s_i^*$` es **estrictamente mayor** que el pago de `$s_i$` columna por columna (o fila por fila), **sin importar** qué elijan los oponentes.

> **Principio de Racionalidad:** Un jugador racional nunca juega una estrategia estrictamente dominada.

---

## El Proceso Iterativo (E.I.E.E.D.): Ejemplo 1 Paso a Paso

Lo fascinante ocurre cuando encadenamos este razonamiento. Considera el siguiente juego `$3 \times 3$` (Tabla 1):

| Jugador 1 \ Jugador 2 | `$A$` | `$B$` | `$C$` |
| :--- | :--- | :--- | :--- |
| **`$X$`** | `$2, 2$` | `$1, 0$` | `$0, 3$` |
| **`$Y$`** | `$4, 4$` | `$7, 2$` | `$6, 1$` |
| **`$Z$`** | `$3, 5$` | `$2, 6$` | `$8, 3$` |

Sigamos la **Eliminación Iterativa de Estrategias Estrictamente Dominadas (E.I.E.E.D.)** ronda por ronda:

### Ronda 1: Racionalidad del Jugador 1
Compara las filas `$Y$` y `$X$` para el Jugador 1:
* Si 2 juega `$A$`: `$4 > 2$`.
* Si 2 juega `$B$`: `$7 > 1$`.
* Si 2 juega `$C$`: `$6 > 0$`.

La estrategia **`$Y$` domina estrictamente a `$X$`** sin importar qué haga 2. Si el Jugador 1 es racional, nunca usará `$X$`. Si además el Jugador 2 cree que 1 es racional, descartará `$X$` y actuará sobre la matriz reducida `$2 \times 3$`.

### Ronda 2: El Jugador 2 Cree que 1 es Racional
En la matriz sobreviviente `$(\{Y, Z\} \times \{A, B, C\})$`, el Jugador 2 compara sus columnas:
* Columna `$C$` da pagos `$(1, 3)$`.
* Columna `$A$` da pagos `$(4, 5)$` (`$4 > 1$` y `$5 > 3$`).
* Columna `$B$` da pagos `$(2, 6)$` (`$2 > 1$` y `$6 > 3$`).

Ahora la estrategia **`$C$` del Jugador 2 está estrictamente dominada** tanto por `$A$` como por `$B$`. (Nota que en la Tabla 1 original `$C$` *no* estaba dominada, porque contra `$X$` pagaba `3 > 2` y `3 > 0`; solo quedó dominada tras eliminar `$X$`).

### Ronda 3: El Jugador 1 Cree que 2 Cree que 1 es Racional
Descartada `$C$`, el Jugador 1 se enfrenta a la tabla `$2 \times 2$` `$(\{Y, Z\} \times \{A, B\})$`:
* Si 2 juega `$A$`: `$Y$` paga `4` y `$Z$` paga `3` `$(4 > 3)$`.
* Si 2 juega `$B$`: `$Y$` paga `7` y `$Z$` paga `2` `$(7 > 2)$`.

En este juego reducido, **`$Z$` está estrictamente dominada por `$Y$`** para el Jugador 1.

### Ronda 4: Cierre del Proceso
Si el Jugador 2 asume que 1 razona así y nunca usará `$Z$`, solo queda la fila `$Y$`, donde `$A$` paga `4` y `$B$` paga `2` `$(4 > 2)$`. El Jugador 2 elige **`$A$`**, y el proceso predice un único perfil estratégico: `$(s_1^*, s_2^*) = (Y, A)$`.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/eieeed-ejemplo1-reduccion-light.svg" alt="Secuencia de cuatro matrices mostrando la reducción paso a paso del Ejemplo 1: eliminación de X, luego C, luego Z y finalmente B hasta aislar el perfil único (Y, A)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/eieeed-ejemplo1-reduccion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: eliminación iterativa de estrategias estrictamente dominadas (E.I.E.E.D.) en el Ejemplo 1, reduciendo el juego de 3x3 hasta el único perfil sobreviviente (Y, A).</figcaption>
</figure>

---

## La Escalera Epistémica: Conocimiento Común de la Racionalidad

Observa qué supuesto psicológico y lógico oculta cada ronda de eliminación. Para llegar a `$(Y, A)$` en el Ejemplo 1 tuvimos que asumir una torre de creencias mutuas:
1. Los jugadores 1 y 2 son racionales.
2. Los jugadores 1 y 2 creen que ambos son racionales.
3. Los jugadores 1 y 2 creen que ambos creen que ambos son racionales.
4. ...y así sucesivamente hasta el infinito (**conocimiento común de la racionalidad**).

---

## Formalización Matemática de la E.I.E.E.D.

Podemos escribir este algoritmo de poda como una sucesión decreciente de conjuntos. Sea `$q = 0, 1, 2, \ldots$` el índice de iteración:
* Para `$q = 0$`, partimos del espacio completo: `$S_i^0 = S_i$` para todo `$i \in N$`.
* Para cada ronda `$q = 1, 2, \ldots$`, sobreviven las estrategias de la ronda anterior que **no** están estrictamente dominadas frente a las estrategias sobrevivientes de los rivales:

$$
\begin{align*}
S_i^q = \left\{ s_i \in S_i^{q-1} \;\middle|\; \nexists s_i' \in S_i^{q-1} : \forall s_{-i} \in S_{-i}^{q-1}, \; \pi_i(s_i', s_{-i}) > \pi_i(s_i, s_{-i}) \right\}
\end{align*}
$$

El conjunto de estrategias que sobreviven a un proceso indefinido de E.I.E.E.D. es el límite (o intersección) de todas las rondas:

$$
\begin{align*}
S_i^{\infty} = \lim_{q \to \infty} S_i^q = \bigcap_{q=0}^{\infty} S_i^q
\end{align*}
$$

Dos propiedades fundamentales de este conjunto:
1. **No vacuidad `$(S_i^\infty \neq \emptyset)$`:** En juegos finitos, la dominancia estricta es irreflexiva y transitiva, así que en cada ronda `$q$` siempre sobrevive al menos una estrategia para cada jugador. Además, el **orden de eliminación no altera el conjunto final `$S_i^\infty$`** (bajo dominancia estricta).
2. **Juego soluble por dominancia:** Si para todo `$i \in N$` el conjunto `$S_i^\infty$` contiene exactamente **un único elemento**, decimos que el juego es **soluble por dominancia**. En ese caso, la E.I.E.E.D. produce una predicción única:

$$
\begin{align*}
\prod_{i=1}^n S_i^{\infty} = \{s^*\}
\end{align*}
$$

---

## Problemas y Límites de la E.I.E.E.D.

Aunque la E.I.E.E.D. es muy limpia porque no exige que los jugadores acierten en las conjeturas exactas sobre sus rivales (solo que descarten lo absurdo), tiene dos limitaciones severas:
1. **Exigencia epistémica:** Si el juego requiere muchas rondas, exige niveles muy profundos de conocimiento común de la racionalidad. En experimentos reales, la gente suele fallar a partir de la segunda o tercera iteración.
2. **Indeterminación (no elimina nada):** En la inmensa mayoría de los juegos económicos interesantes —como la Batalla de los Sexos o los juegos de coordinación— **no existe ninguna estrategia estrictamente dominada**. Cuando `$S_i^\infty = S_i$`, la E.I.E.E.D. nos deja exactamente donde empezamos.

Para resolver esos juegos necesitamos un concepto de solución más potente: el **Equilibrio de Nash**, que estudiaremos en la **Clase 05**.
