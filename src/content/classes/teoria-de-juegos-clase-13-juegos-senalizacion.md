---
title: "Clase 13: Juegos de Señalización: Equilibrios Separadores y Agrupadores"
course: "teoria-de-juegos"
order: 14
classType: "clase"
description: "Dinámica de información asimétrica en Juegos de Señalización (SG): Emisor y Receptor, requisitos del PBE adaptados a señalización, equilibrios de agrupación (pooling) vs. separación (separating), Ejemplo 1 y Desayuno en el Lejano Oeste."
math: true
unit: "Unidad 4: Información Incompleta"
conceptos: ["Juego de señalización", "Equilibrio separador", "Equilibrio agrupador", "Desayuno en el Lejano Oeste"]
---

## Señalizar para Revelar (u Ocultar) Información Privada

En la Clase 12 los jugadores movían **simultáneamente** bajo información incompleta. Ahora damos el paso final del curso: **juegos dinámicos de información incompleta**, conocidos como **Juegos de Señalización (*Signaling Games*, SG)**. Son la herramienta estándar de la economía moderna para estudiar el mercado de los "limones" (Akerlof, 1970), la educación como señal en el mercado laboral (Spence, 1973) y la selección adversa en seguros (Rothschild y Stiglitz, 1976).

La estructura temporal tiene tres momentos claros:
1. La **Naturaleza `$(0)$`** elige el tipo `$t_i$` del conjunto factible `$T = \{t_1, \ldots, t_I\}$` con probabilidad `$p(t_i) > 0$` `$\left(\sum_{t_i \in T} p(t_i) = 1\right)$` y se lo revela **solo al Jugador 1 (Emisor)**.
2. El **Emisor `$(1)$`** observa su tipo `$t_i$` y envía una señal o mensaje `$m_j \in M = \{m_1, \ldots, m_J\}$`.
3. El **Receptor `$(2)$`** observa el mensaje `$m_j$` *(pero no `$t_i$`)*, actualiza sus creencias sobre qué tipo envió el mensaje y elige una acción `$a_k \in A = \{a_1, \ldots, a_K\}$`. Los pagos finales son `$U_1(t_i, m_j, a_k)$` y `$U_2(t_i, m_j, a_k)$`.

---

## Estrategias de Agrupación (*Pooling*) vs. Separación (*Separating*)

Cuando hay dos tipos `$\{t_1, t_2\}$` y dos mensajes `$\{m_1, m_2\}$`, el Emisor tiene `4` estrategias puras posibles que se dividen en dos familias cualitativamente opuestas:
* **Estrategias de Agrupación (*Pooling*):** Ambos tipos envían el **mismo** mensaje (`$s_1(t_1) = s_1(t_2) = m_1$`, o ambos envían `$m_2$`). Al ver el mensaje, el Receptor **no aprende nada nuevo** sobre el tipo del Emisor.
* **Estrategias de Separación (*Separating*):** Cada tipo envía un mensaje **diferente** (`$(m_1, m_2)$` o `$(m_2, m_1)$`). El mensaje revela con `100%` de certeza el tipo del Emisor.

### Los Requisitos del Equilibrio de Señalización (PBE)

Adaptamos los requisitos de la Clase 11 al contexto de señalización (donde el Requisito 4 se vuelve vacuo porque tras el mensaje del Emisor el juego termina con la acción del Receptor):
* **Requisito 1:** Tras observar `$m_j \in M$`, el Receptor se forma una conjetura `$\mu(t_i \mid m_j) \geq 0$` tal que `$\sum_{t_i \in T} \mu(t_i \mid m_j) = 1$`.
* **Requisito 2 (Receptor):** Para cada `$m_j \in M$`, `$a^*(m_j)$` resuelve `$\max_{a_k \in A} \sum_{t_i \in T} \mu(t_i \mid m_j) U_2(t_i, m_j, a_k)$`.
* **Requisito 2 (Emisor):** Para cada `$t_i \in T$`, `$m^*(t_i)$` resuelve `$\max_{m_j \in M} U_1(t_i, m_j, a^*(m_j))$`.
* **Requisito 3 (Regla de Bayes en la trayectoria):** Si `$T_j = \{t_i \in T : m^*(t_i) = m_j\} \neq \emptyset$`, entonces `$m_j$` está en la trayectoria de equilibrio y la creencia del Receptor se calcula por Bayes:

$$
\begin{align*}
\mu(t_i \mid m_j) = \frac{p(t_i)}{\sum_{t_r \in T_j} p(t_r)}
\end{align*}
$$

---

## Ejemplo 1 Resuelto Paso a Paso: Verificando los 4 Candidatos

Consideremos el árbol de señalización con `$T = \{t_1, t_2\}$`, `$p(t_1) = p(t_2) = 0.5$`, `$M = \{I, D\}$` y `$A = \{a, b\}$`:

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/senalizacion-ejemplo1-arbol-light.svg" alt="Árbol de señalización del Ejemplo 1 con Naturaleza al centro (0.5 y 0.5), Emisor eligiendo I o D, y Receptor eligiendo a o b con creencias mu y mu prima." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/senalizacion-ejemplo1-arbol-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: árbol completo del Ejemplo 1 de Señalización con sus conjuntos de información y pagos (U1, U2).</figcaption>
</figure>

Evaluemos sistemáticamente cada una de las 4 estrategias posibles del Jugador 1:

1. **Agrupación en `$I$` `$(s_1(t_1) = s_1(t_2) = I)$`:**
   * En la trayectoria `$I$`, por Bayes `$\mu = 0.5$`. Observa que si 2 ve `$I$`, gana `$3\mu + 4(1-\mu) = 4 - \mu$` jugando `$a$`, frente a `$0\mu + 1(1-\mu) = 1 - \mu$` jugando `$b$`. Luego `$\hat{s}_2(I) = a$` para todo `$\mu \in [0, 1]$` (y en particular para `$\mu = 0.5$`).
   * Ante `$\hat{s}_2(I) = a$`, `$t_1$` gana `1` y `$t_2$` gana `2`. Para que ninguno se desvíe a `$D$` (donde `$t_1$` ganaría `2` si 2 jugara `$a$`), necesitamos que fuera de la senda el Receptor juegue `$\hat{s}_2(D) = b$` (dando pago `0` a `$t_1$` y `1` a `$t_2$`).
   * ¿Cuándo es óptimo `$\hat{s}_2(D) = b$`? Cuando `$1\mu' + 0(1-\mu') < 0\mu' + 2(1-\mu') \iff \mu' < 2/3$`.
   * **Conclusión:** **`$\hat{s} = ((I, I), (a, b))$` con `$\mu = 0.5$` y `$\mu' < 2/3$`** es un **PBE agrupador**.

2. **Agrupación en `$D$` `$(s_1(t_1) = s_1(t_2) = D)$`:**
   * Por Bayes en `$D$`, `$\mu' = 0.5 < 2/3$`, luego `$\hat{s}_2(D) = b$`, lo que da pagos `0` a `$t_1$` y `1` a `$t_2$`.
   * Pero si cualquiera se desvía a `$I$`, sabemos que `$\hat{s}_2(I) = a$` sin importar `$\mu$`, dándoles `1 > 0` (a `$t_1$`) y `2 > 1` (a `$t_2$`). Ambos se desvían. **No es PBE.**

3. **Separación `$(I, D)$` `$(t_1 \to I, \; t_2 \to D)$`:**
   * Por Bayes: `$\mu = 1$` (luego `$\hat{s}_2(I) = a$`) y `$\mu' = 0$` (luego `$\hat{s}_2(D) = b$`).
   * En este caso `$t_2$` gana `1` en `$D$`, pero si se desvía a `$I$` obtiene `2 > 1`. **No es PBE.**

4. **Separación `$(D, I)$` `$(t_1 \to D, \; t_2 \to I)$`:**
   * Por Bayes: `$\mu' = 1$` (en `$D$`, 2 sabe que es `$t_1$` y elige `$a$` porque `1 > 0`) y `$\mu = 0$` (en `$I$`, 2 sabe que es `$t_2$` y elige `$a$` porque `4 > 1`).
   * Tanto `$t_1$` en `$D$` como `$t_2$` en `$I$` obtienen pago `2`, y si cualquiera se desviara al otro mensaje seguiría recibiendo `$a$` con pago `1 < 2` `$(t_1)$` o `1 < 2` `$(t_2)$`.
   * **Conclusión:** **`$\hat{s} = ((D, I), (a, a))$` con `$\mu' = 1$` y `$\mu = 0$`** es un **PBE separador**.

---

## Aplicación Clásica: Desayuno en el Lejano Oeste (*Beer-Quiche Game*)

Para cerrar el curso, veamos uno de los juegos más famosos de la teoría económica (Cho y Kreps, 1987). Dos individuos de clanes rivales se encuentran en un bar del Lejano Oeste:
* El **Jugador 1 (Emisor)** es pacífico y puede ser **Débil `$(D)$`** con probabilidad `$0.1$` o **Fuerte `$(F)$`** con probabilidad `$0.9$`.
* El **Jugador 2 (Receptor)** es agresivo: quiere **Pelear `$(P)$`** en duelo si cree que 1 es débil (`+1` si gana, `-1` si pierde contra un fuerte), o **No pelear `$(N)$`** (`0`).
* El Jugador 1 observa su tipo y elige su desayuno como señal: **Cerveza `$(C)$`** o **Leche `$(L)$`**. Los fuertes prefieren cerveza y los débiles prefieren leche (`+1` extra por su desayuno favorito, y `+2` adicionales si evitan el duelo).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/desayuno-lejano-oeste-light.svg" alt="Árbol del juego Desayuno en el Lejano Oeste con Naturaleza asignando 0.1 a Débil y 0.9 a Fuerte, mensajes Cerveza y Leche, y acciones del Receptor P y N." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/desayuno-lejano-oeste-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Desayuno en el Lejano Oeste. Los tipos débiles tienen incentivos para imitar la señal de los fuertes si ello disuade el duelo.</figcaption>
</figure>

### ¿Por qué NO existen equilibrios separadores?
Si los tipos se separaran (por ejemplo, Fuerte toma `$C$` y Débil toma `$L$`), el Jugador 2 descubriría al instante quién es débil `$(\mu' = 1)$` y **siempre pelearía** contra quien pida leche, dándole al débil un pago de `1`. Pero si el débil imita al fuerte pidiendo cerveza, el Jugador 2 no peleará y el débil obtendrá `2 > 1`. Por eso **ningún equilibrio separador sobrevive**: el débil siempre imita al fuerte para esconder su debilidad.

### Equilibrios Agrupadores (*Pooling*)
1. **Agrupación en Cerveza `$((C, C))$`:** Ambos piden cerveza. Por Bayes, `$\mu = 0.1$` y `$1 - \mu = 0.9$`. Como el `90%` del clan es fuerte, el pago esperado de 2 por pelear tras ver `$C$` es `$0.1(1) + 0.9(-1) = -0.8 < 0$`, así que **2 elige No pelear `$(N)$`**. Si fuera de la senda (tras ver leche `$L$`), el Receptor cree con probabilidad suficiente `$(\mu' \geq 1/2)$` que quien toma leche es débil y elige **Pelear `$(P)$`**, entonces ni el débil `$(2 > 1)$` ni el fuerte `$(3 > 0)$` quieren desviarse a `$L$`. Es un **PBE agrupador** muy intuitivo: *hasta los débiles toman cerveza en el bar para parecer duros*.
2. *(Nota avanzada de refinamiento)*: Matemáticamente también existe un equilibrio agrupador en Leche `$((L, L))$` sostenido por la creencia fuera de senda de que quien pide cerveza es débil `$(\mu \geq 1/2)$`, pero el famoso **Criterio Intuitivo de Cho y Kreps (1987)** lo descarta porque un débil jamás ganaría más pidiendo cerveza que lo que ya gana pidiendo leche.

---

## Cierre del Curso

Con esta clase culminamos el recorrido completo de **Teoría de Juegos**: desde la gramática formal de los árboles en forma extensiva y las matrices en forma estratégica, pasando por la dominancia iterativa, el Equilibrio de Nash en puras y mixtas, los juegos de suma cero y los oligopolios clásicos (Cournot, Bertrand, Stackelberg), hasta los refinamientos dinámicos (ENPS y PBE) y la economía de la información (Juegos Bayesianos y Señalización).
