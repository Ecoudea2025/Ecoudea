---
title: "Clase 06: Juegos Bilaterales de Suma Cero: Maximin, Minimax y Punto de Silla"
course: "teoria-de-juegos"
order: 7
classType: "clase"
description: "Formalización de juegos bilaterales de suma cero, matriz compacta A, estrategias de seguridad Maximin y Minimax, Teorema Minimax de von Neumann (1928) y el concepto de Punto de Silla."
math: true
unit: "Unidad 2: Análisis de la Forma Estratégica"
conceptos: ["Suma cero", "Maximin", "Minimax", "Punto de silla", "Teorema de von Neumann"]
---

## Intereses Diametralmente Opuestos

Hasta ahora hemos estudiado juegos donde los jugadores pueden ganar o perder juntos (como el Dilema del Prisionero o la Batalla de los Sexos). Existe, sin embargo, una familia especial de juegos —históricamente la primera en ser resuelta con rigor matemático por John von Neumann en 1928— donde el conflicto es total: **todo lo que gana un jugador es exactamente lo que pierde el otro**.

### Definición 6: Juego Bilateral de Suma Cero

Un juego bilateral `$G = \{\{1, 2\}, \{S_1, S_2\}, \{\pi_1, \pi_2\}\}$` es de **suma cero** si para todo par de estrategias `$(s_1, s_2) \in S_1 \times S_2$`:

$$
\begin{align*}
\pi_1(s_1, s_2) + \pi_2(s_1, s_2) = 0 \quad \Longleftrightarrow \quad \pi_2(s_1, s_2) = -\pi_1(s_1, s_2)
\end{align*}
$$

Gracias a esta simetría perfecta, no necesitamos escribir dos números en cada celda. Si `$S_1$` tiene `$r_1$` filas y `$S_2$` tiene `$r_2$` columnas, denotamos `$a_{jk} = \pi_1(s_{1j}, s_{2k})$` y `$b_{jk} = -a_{jk}$`. Toda la información del juego queda comprimida en una **única matriz `$A_{r_1 \times r_2}$`** que registra los pagos del Jugador 1 (el Jugador 1 elige filas intentando **maximizar** `$a_{jk}$`, y el Jugador 2 elige columnas intentando **minimizar** `$a_{jk}$`, es decir, minimizar su propia pérdida).

---

## Estrategias de Seguridad: Maximin y Minimax

Ponte en la mente de un jugador extremadamente prudente (pesimista) que supone que, elija lo que elija, su rival adivinará su jugada y responderá de la forma que más le perjudique:

1. **Problema del Jugador 1 (Maximin `$v_1$`):** Para cada fila `$j$` que elija, lo peor que le puede pasar es recibir el mínimo de esa fila `$\min_k a_{jk}$`. Por tanto, elige la fila que **maximiza ese mínimo garantizado**:

$$
\begin{align*}
v_1 = \max_{j} \min_{k} a_{jk}
\end{align*}
$$

2. **Problema del Jugador 2 (Minimax `$v_2$`):** Para cada columna `$k$` que elija, la máxima pérdida que puede sufrir frente a 1 es `$\max_j a_{jk}$`. Por tanto, elige la columna que **minimiza esa pérdida máxima**:

$$
\begin{align*}
v_2 = \min_{k} \max_{j} a_{jk}
\end{align*}
$$

A la estrategia que alcanza `$v_1$` se le llama **estrategia de seguridad** (*maximin*), porque garantiza al jugador un piso de pago pase lo que pase. En estrategias puras siempre se cumple que `$v_1 \leq v_2$`, aunque no necesariamente son iguales (por ejemplo, en *Matching Pennies* en puras, `$v_1 = -1 < 1 = v_2$`).

---

## La Extensión Mixta y el Teorema de Von Neumann (1928)

Al igual que hicimos en la Clase 05, podemos extender la condición de suma cero al espacio de estrategias mixtas `$\Sigma_1 \times \Sigma_2$`. Si `$\sigma_1$` es un vector fila de probabilidades y `$\sigma_2$` un vector columna de probabilidades, el pago esperado del Jugador 1 adopta la elegante forma bilineal:

$$
\begin{align*}
\pi_1(\sigma_1, \sigma_2) = -\pi_2(\sigma_1, \sigma_2) = \sigma_1 A \sigma_2
\end{align*}
$$

Y los valores de seguridad en estrategias mixtas pasan a ser:

$$
\begin{align*}
v_1 = \max_{\sigma_1 \in \Sigma_1} \min_{\sigma_2 \in \Sigma_2} \sigma_1 A \sigma_2 \quad \text{y} \quad v_2 = \min_{\sigma_2 \in \Sigma_2} \max_{\sigma_1 \in \Sigma_1} \sigma_1 A \sigma_2
\end{align*}
$$

### Teorema Minimax (Von Neumann, 1928)

En todo juego finito bilateral de suma cero en su extensión mixta:
1. **Igualdad de valores:** Existe un único número real `$v^* \in \mathbb{R}$` (llamado **valor del juego** o **Punto de Silla**) tal que:

$$
\begin{align*}
v_1 = v_2 = v^*
\end{align*}
$$

2. **Coincidencia con el Equilibrio de Nash:** Todo Equilibrio de Nash `$\sigma^* = (\sigma_1^*, \sigma_2^*)$` del juego satisface que `$v^* = \sigma_1^* A \sigma_2^*$`, y sus componentes son precisamente las estrategias maximin y minimax.

> **Intuición del Punto de Silla:** En un juego de suma cero, jugar a la defensiva óptima (maximizar tu piso garantizado) y jugar en Equilibrio de Nash (anticipar la mejor respuesta del rival) **conducen exactamente al mismo resultado**.

---

## Ejemplo Resuelto Paso a Paso: Un Punto de Silla en Estrategias Puras

Considera el siguiente juego de suma cero (con `$S_1 = \{A, B, C\}$` y `$S_2 = \{D, E\}$`):

| Jugador 1 \ Jugador 2 | `$D$` | `$E$` | Mínimo de la fila `$(\min_k a_{jk})$` |
| :--- | :--- | :--- | :--- |
| **`$A$`** | `$2, -2$` | `$1, -1$` | **`$1$`** (máximo de mínimos) |
| **`$B$`** | `$0, 0$` | `$-3, 3$` | `$-3$` |
| **`$C$`** | `$4, -4$` | `$0, 0$` | `$0$` |
| **Máximo de la col. `$(\max_j a_{jk})$`** | `$4$` | **`$1$`** (mínimo de máximos) | |

Calculemos ambos valores directamente sobre la matriz reducida `$A = \begin{pmatrix} 2 & 1 \\ 0 & -3 \\ 4 & 0 \end{pmatrix}$`:
1. **Maximin `$(v_1)$`:** El Jugador 1 toma el mínimo de cada fila `$(\{1, -3, 0\})$` y elige el mayor:

$$
\begin{align*}
v_1 = \max\{1, -3, 0\} = 1 \quad \text{(en la fila } A\text{)}
\end{align*}
$$

2. **Minimax `$(v_2)$`:** El Jugador 2 toma el máximo de cada columna `$(\{4, 1\})$` y elige el menor:

$$
\begin{align*}
v_2 = \min\{4, 1\} = 1 \quad \text{(en la columna } E\text{)}
\end{align*}
$$

Como `$v_1 = v_2 = 1$`, existe un **Punto de Silla** en estrategias puras con valor `$v^* = 1$`, alcanzado en el perfil **`$s^* = (A, E)$`**, que constituye el **Equilibrio de Nash** del juego.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/punto-silla-suma-cero-light.svg" alt="Rango de pagos de las filas A, B, C del Jugador 1 y columnas D, E del Jugador 2, mostrando cómo el Maximin (v1=1 en A) coincide con el Minimax (v2=1 en E) en el Punto de Silla v*=1." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/punto-silla-suma-cero-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: coincidencia entre el Maximin del Jugador 1 y el Minimax del Jugador 2 en el Punto de Silla v* = 1 del perfil (A, E).</figcaption>
</figure>

---

## Cierre del Primer Bloque y Próximo Paso

Con estas seis clases cubrimos de principio a fin la **Unidad 1 (Estructura Teórica)** y los fundamentos de la **Unidad 2 (Dominancia, Equilibrio de Nash en puras y mixtas, Racionalizabilidad y Suma Cero)**.

Con este material ya tienes todo lo necesario para atacar los **19 ejercicios del Primer Taller de Teoría de Juegos** (incluyendo el juego de división del pastel, la tragedia de los comunes con cabras, el tiro penal en suma cero y los resúmenes de Myerson y Rubinstein), que podemos desarrollar en una **`Práctica 01`** completa con su solucionario paso a paso cuando lo desees.
