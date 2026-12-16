---
title: "Clase 05: Equilibrio de Nash (Puras, Mixtas y Penaltis)"
course: "teoria-de-juegos"
order: 6
classType: "clase"
description: "Equilibrio de Nash en estrategias puras y mixtas, correspondencia de mejor respuesta, Teorema de Nash y dominancia por estrategias mixtas."
math: true
unit: "Unidad 2: Forma Estratégica y Aplicaciones"
bloom: [entender, aplicar, analizar]
conceptos: ["Equilibrio de Nash", "Estrategia mixta", "Mejor respuesta", "Teorema de Nash"]
interactive: true
---

> **Recorderis:** El Equilibrio de Nash refina los perfiles que sobreviven a la [EIEED de la Clase 04](/cursos/teoria-de-juegos/teoria-de-juegos-clase-04-dominancia-eieeed-racionalizabilidad "Eliminación iterativa de estrategias estrictamente dominadas") sobre la matriz de la [Clase 03](/cursos/teoria-de-juegos/teoria-de-juegos-clase-03-forma-estrategica-estrategia "Espacio de estrategias puras"). Pon a prueba estos cálculos en el [Taller 1](/cursos/teoria-de-juegos/teoria-de-juegos-practica-01-taller-1 "Práctica 1: Nash en puras y mixtas").

## La Idea Más Famosa del Cine y de la Economía: No Arrepentirse

La EIEED es genial cuando funciona, pero en la mayoría de juegos interesantes (como la Batalla de los Sexos o la coordinación de tráfico) nadie tiene jugadas estrictamente dominadas. Ahí entra **John Nash (1950)** con una pregunta tan simple que da risa: *si todos abriéramos nuestras cartas al mismo tiempo, ¿alguno querría devolverse y cambiar lo que eligió?*

Si la respuesta es **no** para todos los jugadores a la vez, estás frente a un **Equilibrio de Nash (EN)**. Formalmente, un perfil $s^* = (s_1^*, \ldots, s_n^*)$ es Equilibrio de Nash si para cada jugador $i$:

$$
\begin{aligned}
u_i(s_i^*, s_{-i}^*) \ge u_i(s_i, s_{-i}^*) \quad \forall s_i \in S_i
\end{aligned}
$$

## Traductor de Jeroglíficos: Mejor Respuesta

En las diapositivas del curso verás una criatura con pinta de jeroglífico egipcio: $\rho_i: \Sigma_{-i} \rightrightarrows \Sigma_i$ (con flecha doble y todo). ¿Qué es eso? Simplemente **tu lista de jugadas ganadoras dado lo que crees que hará el rival**, llamada **correspondencia de mejor respuesta** $BR_i(s_{-i})$. El Equilibrio de Nash es simplemente un **punto fijo** donde la mejor respuesta de cada uno coincide con lo que el otro efectivamente está haciendo. En una matriz $2 \times 2$, basta con subrayar el mejor pago por columna para el Jugador 1 y el mejor pago por fila para el Jugador 2: donde ambos números queden subrayados en la misma celda, hay un Equilibrio de Nash puro.

## Estrategias Mixtas: Cómo Volverte Impredecible

¿Qué pasa en *Matching Pennies* (Cara o Sello) o en un tiro penalti? Si el arquero sabe que siempre pateas a la derecha, te lo tapa con los ojos cerrados. Aquí **no existe ningún Equilibrio de Nash en estrategias puras**. La única forma de sobrevivir es **lanzar una moneda mental**: patear a la derecha con probabilidad $p$ y a la izquierda con probabilidad $1-p$. Eso es una **estrategia mixta** $\sigma_i \in \Delta(S_i)$.

Aquí viene el secreto que todo el mundo entiende al revés la primera vez: **tú eliges tu probabilidad $p^*$ no para maximizar directamente tu suerte, sino para volver INDIFERENTE al otro jugador**. ¿Por qué? Porque si al arquero le da exactamente lo mismo tirarse a la izquierda que a la derecha frente a tu mezcla $p^*$, no tiene ningún hueco por donde explotarte. Veámoslo en la **Batalla de los Sexos** (Clase 01):
* Él elige Fútbol ($F$) con probabilidad $p$ y Cine ($C$) con $1-p$.
* Ella elige $F$ con probabilidad $q$ y $C$ con $1-q$.

Para que Él sea indiferente entre $F$ y $C$, el pago esperado de ir a Fútbol debe igualar al de ir a Cine:

$$
\begin{aligned}
E[u_1(F)] &= 2q + 0(1-q) = 2q \\
E[u_1(C)] &= 0q + 1(1-q) = 1 - q \\
2q &= 1 - q \implies q^* = \frac{1}{3}
\end{aligned}
$$

De manera análoga, para que Ella sea indiferente entre $F$ y $C$:

$$
\begin{aligned}
E[u_2(F)] &= 1p + 0(1-p) = p \\
E[u_2(C)] &= 0p + 2(1-p) = 2(1 - p) \\
p &= 2 - 2p \implies p^* = \frac{2}{3}
\end{aligned}
$$

El tercer equilibrio de Nash (en mixtas) es $\sigma^* = ((2/3, 1/3), (1/3, 2/3))$, con pago esperado $2/3$ para cada uno. Mueve los deslizadores del laboratorio interactivo de abajo y mira cómo se cruzan las escaleras de mejor respuesta en el cuadrado unitario.

<eco-lab model="tj-mixtas-2x2" layout="3"></eco-lab>

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/mejor-respuesta-monedas-light.svg" alt="Correspondencia de mejor respuesta en Matching Pennies" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/mejor-respuesta-monedas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## El Teorema de Nash (1950) y la Dominancia por Mixtas

El **Teorema de Nash** (generalizado por Debreu, Fan y Glicksberg en 1952) garantiza que **todo juego finito siempre tiene al menos un Equilibrio de Nash**, aunque sea en estrategias mixtas. Nunca te quedarás sin respuesta en una matriz finita.

Un truco fino de examen: a veces una estrategia pura propia no pierde contra ninguna otra estrategia pura por separado, pero **sí queda estrictamente dominada por un cóctel probabilístico** de otras dos estrategias puras propias. En la figura siguiente (Ejemplo 3 de clase), el Jugador 1 compara su estrategia pura $C$ (que le paga $2$ frente a $D$ o $E$, y $4$ frente a $F$) contra la mezcla $\sigma_1 = pA + (1-p)B$ (que le paga $1 + 4p$ frente a $D$ o $E$, y $8 - 6p$ frente a $F$). Para cualquier $p \in (1/4, 2/3)$ —por ejemplo $p = 1/2$, que paga $3 > 2$ y $5 > 4$—, la mezcla supera a $C$ contra **todas** las columnas del rival, eliminando $C$ antes de resolver el equilibrio.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/dominancia-mixta-ejemplo3-light.svg" alt="Dominancia estricta mediante estrategias mixtas" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/dominancia-mixta-ejemplo3-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## Mini-glosario

* **Equilibrio de Nash:** perfil estratégico en el que ningún jugador puede aumentar su pago esperado cambiando unilateralmente su estrategia.
* **Mejor respuesta:** estrategia o conjunto de estrategias que maximizan el pago de un jugador dadas las elecciones fijas de los demás.
* **Estrategia mixta:** distribución de probabilidad asignada por un jugador sobre sus estrategias puras disponibles.

## Referencias

* Nash, J. F. (1950). Equilibrium points in n-person games. *Proceedings of the National Academy of Sciences*, 36(1), 48-49.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
