---
title: "Clase 09: Amenazas No Creíbles y Equilibrio Perfecto en Subjuegos (ENPS)"
course: "teoria-de-juegos"
order: 10
classType: "clase"
description: "Por qué el Equilibrio de Nash admite amenazas no creíbles en juegos dinámicos, formalización matemática de subjuegos propios (K sombrero, s.1 y s.2), Teorema de Zermelo e Inducción hacia Atrás."
math: true
unit: "Unidad 3: Refinamientos del Equilibrio de Nash"
conceptos: ["Amenaza no creíble", "Subjuego propio", "Equilibrio Perfecto en Subjuegos", "Inducción hacia atrás"]
---

## El Defecto Oculto del Equilibrio de Nash en Forma Extensiva

El Equilibrio de Nash (EN) garantiza que ningún jugador tenga desviaciones unilaterales beneficiosas mirando el juego completo desde el inicio. Pero como descubrió **Reinhard Selten (1965, 1975)**, cuando los jugadores mueven de forma **secuencial**, la definición simple de Nash tiene un punto ciego grave: **puede validar equilibrios sostenidos por amenazas no creíbles fuera de la senda de equilibrio**.

¿Qué es una **amenaza no creíble**? Es un plan de acción anunciado para un nodo futuro que, si el juego realmente llegara a ese nodo, al jugador **no le convendría ejecutar**. Si los demás jugadores son racionales y anticipan qué hará cada quien en cada contingencia, simplemente ignorarán esas amenazas vacías.

---

## Tres Ejemplos Donde Nash Falla al Discriminar

### Ejemplo 1: El Juego de Entrada en Forma Abstracta
* El Jugador 1 elige `$A$` (entrar) o `$B$` (quedarse fuera, con pago `$(0, 2)$`).
* Si 1 elige `$A$`, el Jugador 2 elige `$a$` (pelear, `$(-1, -1)$`) o `$b$` (conceder, `$(1, 1)$`).

En forma normal, este juego tiene **dos** Equilibrios de Nash: `$(B, a)$` y `$(A, b)$`.
* En `$(B, a)$`, el Jugador 2 amenaza con jugar `$a$` si 1 entra, y dado que 2 jugaría `$a$`, 1 prefiere `$B$` `$(0 > -1)$`. Como `$B$` evita que se alcance el nodo de 2, 2 no pierde nada por prometer `$a$`.
* **¿Es creíble?** No. Si el Jugador 1 entra `$(A)$`, el Jugador 2 prefiere `$b$` `$(1 > -1)$`. El único equilibrio robusto que sobrevive a la **Inducción hacia atrás (*Backward Induction*)** es `$(A, b)$`.

### Ejemplo 2: Árbol de Tres Etapas (Jugador 1 Vuelve a Mover)
Consideremos el siguiente juego de información perfecta en 3 etapas:
1. Jugador 1 elige `$D$` (termina con `$(2, 0)$`) o `$A$` (pasa a 2).
2. Jugador 2 elige `$E$` (termina con `$(1, 1)$`) o `$B$` (pasa de nuevo a 1).
3. Jugador 1 elige `$C$` `$((0, 2))$` o `$F$` `$((3, 0))$`.

En forma estratégica hay dos Equilibrios de Nash: `((D, C), E)` y `((D, F), E)`. Sin embargo, si llegáramos al tercer nodo, el Jugador 1 jamás jugaría `$C$` porque `$F$` le paga `3 > 0`. Por inducción hacia atrás, el único equilibrio creíble es **`((D, F), E)`**.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/subjuegos-ejemplo2-enps-light.svg" alt="Árbol en forma extensiva de tres etapas (Ejemplo 2) destacando los dos subjuegos propios internos y la ruta de inducción hacia atrás ((D, F), E)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/subjuegos-ejemplo2-enps-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición del Ejemplo 2 en subjuegos propios para eliminar la amenaza no creíble C mediante inducción hacia atrás.</figcaption>
</figure>

### Ejemplo 3: Van Damme (1987)
Si en un árbol de 3 etapas: 1 elige `$B$` `$((1, 1))$` o `$A$`; tras `$A$`, 2 elige `$b$` `$((2, 2))$` o `$a$`; tras `$a$`, 1 elige `$C$` `$((0, 3))$` o `$D$` `$((-1, -1))$`, encontramos **tres** Equilibrios de Nash: `((A, D), b)`, `((B, C), a)` y `((B, D), a)`. Aplicando inducción hacia atrás desde el final:
1. En el último nodo, 1 elige `$C$` `$(0 > -1)$`.
2. Anticipando `$C$`, 2 elige `$a$` `$(3 > 2)$`.
3. Anticipando `$(a, C)$`, 1 elige `$B$` `$(1 > 0)$`.
El único equilibrio creíble es **`((B, C), a)`**.

---

## Formalización de Subjuego y Subjuego Propio

Para generalizar la inducción hacia atrás a **cualquier** juego en forma extensiva (incluso con tramos simultáneos o infinitos), necesitamos definir con precisión qué es un **subjuego**.

Sea `$\Gamma = \left\{ N, \{K_i\}_{i=1}^n, R, \{H_i\}_{i=1}^n, \{A(x)\}_{x \in K \setminus Z}, \{\{\pi_i(z)\}_{i=1}^n\}_{z \in Z} \right\}$`. Un subconjunto de nodos `$\widehat{K} \subset K$` define un **subjuego** `$\widehat{\Gamma}$` si cumple dos condiciones:

1. **Condición `s.1` (Raíz única en un conjunto de información y cierre hacia adelante):** Existe un conjunto de información `$\widehat{h}$` tal que `$\widehat{K}$` contiene a `$\widehat{h}$` y a **todos** los nodos sucesores que descienden de él:

$$
\begin{align*}
\widehat{K} = \widehat{h} \cup \left\{ x' \in K : x \in \widehat{h}, \; x R x' \right\}
\end{align*}
$$

2. **Condición `s.2` (No cortar ningún conjunto de información):** Para todo conjunto de información `$h \in H = \bigcup_{i=1}^n H_i$`, o bien `$h$` queda completamente **dentro** de `$\widehat{K}$`, o queda completamente **fuera**:

$$
\begin{align*}
h \subset \widehat{K} \quad \text{o} \quad h \subset K \setminus \widehat{K}
\end{align*}
$$

Cuando el conjunto inicial `$\widehat{h}$` tiene **un único nodo** (`$|\widehat{h}| = 1$`, es decir, comienza en un nodo sin incertidumbre sobre cómo se llegó allí), decimos que `$\widehat{\Gamma}$` es un **subjuego propio**. En juegos de **información perfecta**, cada nodo de decisión `$x \in K \setminus Z$` inicia un subjuego propio.

---

## Definición de Equilibrio Perfecto en Subjuegos (Selten, 1965)

Sea `$s^*|_{\widehat{\Gamma}} = \left(s_1^*|_{\widehat{\Gamma}}, \ldots, s_n^*|_{\widehat{\Gamma}}\right)$` la restricción de un perfil estratégico `$s^*$` a los nodos del subjuego `$\widehat{\Gamma}$`.

> **Definición (ENPS / SPE):** Un perfil estratégico `$s^* \in S$` es un **Equilibrio Perfecto en Subjuegos (ENPS)** de `$\Gamma$` si para todo subjuego propio `$\widehat{\Gamma} \subseteq \Gamma$`, el perfil restringido `$s^*|_{\widehat{\Gamma}}$` constituye un **Equilibrio de Nash de `$\widehat{\Gamma}$`**.

Dos consecuencias fundamentales de esta definición:
1. **Todo ENPS es primero un Equilibrio de Nash del juego completo**, porque `$\Gamma$` mismo es un subjuego propio.
2. **Exige racionalidad dentro y fuera de la senda de equilibrio:** Incluso en subjuegos que jamás se visitan en equilibrio, los jugadores deben tener planes óptimos y creíbles.
3. **Teorema de Zermelo (1913) e Inducción hacia Atrás:** En juegos finitos de información perfecta, el algoritmo de **Inducción hacia atrás** coincide exactamente con el conjunto de **ENPS** (y en juegos sin empates como el ajedrez, garantiza que uno de los jugadores tiene estrategia ganadora o al menos empate asegurado). En contraste, en juegos puramente simultáneos (un solo subjuego propio), el ENPS no tiene poder discriminatorio adicional frente al Equilibrio de Nash.
