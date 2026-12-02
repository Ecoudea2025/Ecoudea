---
title: "Clase 03: De la Forma Extensiva a la Forma Estratégica (Normal)"
course: "teoria-de-juegos"
order: 4
classType: "clase"
description: "Distinción estricta entre acción puntual y estrategia completa (s_i: H_i -> A_i), construcción de perfiles estratégicos y conversión equivalente de árboles extensivos a juegos en forma estratégica G(Gamma)."
math: true
unit: "Unidad 1: Estructura Teórica"
conceptos: ["Estrategia completa", "Perfil estratégico", "Forma estratégica", "Forma normal"]
---

## Acción Puntual vs. Estrategia Completa

Uno de los errores más frecuentes al iniciar Teoría de Juegos es confundir una **acción** con una **estrategia**. En el lenguaje cotidiano decimos *"mi estrategia es entrar al mercado"*. En Teoría de Juegos, eso no es una estrategia: es apenas una **acción puntual**.

Como formalizaron Émile Borel (1921) y John von Neumann (1928), como los jugadores están perfectamente informados de toda la estructura del árbol `$\Gamma$`, cada uno puede anticipar **todas** las situaciones posibles en las que podría ser llamado a actuar y redactar un **manual de instrucciones completo** antes de que comience el juego.

### Definición Formal de Estrategia

Recordemos que `$H_i$` denota la partición de los nodos de decisión `$K_i$` del jugador `$i$` en conjuntos de información `$h \in H_i$`. Como un jugador no puede distinguir entre los nodos que pertenecen a un mismo conjunto `$h$`, simplificamos la notación escribiendo `$A(h) = A(x)$` para todo `$x \in h$`.

Una **estrategia pura** para el jugador `$i \in N$` es una función que asigna a **cada uno** de sus conjuntos de información una acción disponible en ese conjunto:

$$
\begin{align*}
s_i : H_i \longrightarrow A_i \quad \text{tal que} \quad \forall h \in H_i, \; s_i(h) \in A(h)
\end{align*}
$$

> **Regla de oro:** Una estrategia `$s_i$` debe prescribir una acción para **todos** los conjuntos de información `$h \in H_i$`, incluso aquellos que el propio jugador `$i$` sabe que nunca se alcanzarán si él mismo toma cierta decisión al principio del juego.

### ¿Por qué especificar decisiones en lugares que "nunca ocurrirán"?

Imagina el Juego Simple de Entrada de la Clase 01. Si la Firma 1 decide **No entrar `$(N)$`**, el nodo de la Firma 2 nunca se alcanza. Aun así, para que la Firma 1 tome esa decisión, necesita tener una conjetura sobre **qué haría la Firma 2 si ella entrara** (`$P$` o `$C$`). Del mismo modo, cuando un jugador tiene dos conjuntos de información propios (`$h_1$` al inicio y `$h_2$` más adelante), debe especificar qué haría en `$h_2$` *por si acaso* la historia llegara hasta allá.

---

## Perfiles Estratégicos y el Juego en Forma Estratégica `$(G(\Gamma))$`

Llamamos **espacio de estrategias puras** del jugador `$i$`, denotado por **`$S_i$`**, al conjunto de todas las funciones posibles `$s_i$` que cumplen la definición anterior. Si el jugador `$i$` tiene `$|H_i|$` conjuntos de información, el número total de estrategias puras en `$S_i$` es el producto del número de acciones en cada conjunto:

$$
\begin{align*}
|S_i| = \prod_{h \in H_i} |A(h)|
\end{align*}
$$

Un **perfil estratégico** es un vector `$s = (s_0, s_1, \ldots, s_n)$` (o `$(s_1, \ldots, s_n)$` cuando no hay Naturaleza) que especifica la estrategia completa seguida por cada jugador. Como cada jugador tiene perfectamente definido qué hará en cada nodo, todo perfil estratégico `$s \in S_1 \times \cdots \times S_n$` determina de manera única un camino en el árbol que desemboca en un nodo terminal `$z \in Z$`:

$$
\begin{align*}
S_1 \times \cdots \times S_n \longrightarrow Z
\end{align*}
$$

Por ejemplo, en el árbol de 3 jugadores de la Clase 02, el perfil estratégico `$s = (s_1, s_2, s_3) = (A, a, \beta)$` recorre la rama `$A$` (de 1), luego la rama `$a$` (de 2) y finalmente la rama `$\beta$` (de 3), llegando al nodo terminal con pago `$(-5, 2, 3)$`.

### Definición de Juego en Forma Estratégica (o Normal)

Al suprimir el árbol paso a paso y quedarnos únicamente con los conjuntos de estrategias completas y los pagos finales que inducen, obtenemos la **forma estratégica (o normal)** de `$\Gamma$`, denotada por **`$G(\Gamma)$`**:

$$
\begin{align*}
G(\Gamma) = \left\{ N, \{S_i\}_{i=1}^n, \{\pi_i\}_{i=1}^n \right\}
\end{align*}
$$

Donde:
* **`$N$`**: conjunto de jugadores.
* **`$\forall i \in N, \; S_i$`**: espacio de estrategias del jugador `$i$`.
* **`$\forall i \in N, \; \pi_i : S_0 \times S_1 \times \cdots \times S_n \longrightarrow \mathbb{R}$`**: función de pagos (si hay Naturaleza `$S_0$`, corresponde al pago esperado).

> **Teorema de Equivalencia:** Todo juego en forma extensiva `$\Gamma$` tiene una representación equivalente en forma estratégica `$G(\Gamma)$`. *(Nota: lo inverso no es único; varios árboles distintos pueden generar la misma matriz en forma normal).*

---

## Paso a Paso: Cómo Convertir un Árbol en una Matriz

### Ejemplo 1: El Juego Simple de Entrada

En el Juego Simple de Entrada:
* **Jugador 1 `$(H_1 = \{h_1\})$`:** tiene 1 conjunto de información con `$A(h_1) = \{E, N\}$`. Luego `$S_1 = \{E, N\}$` (`2` estrategias).
* **Jugador 2 `$(H_2 = \{h_2\})$`:** tiene 1 conjunto de información (solo tras `$E$`) con `$A(h_2) = \{P, C\}$`. Luego `$S_2 = \{P, C\}$` (`2` estrategias).

Cruzando `$S_1 \times S_2$` obtenemos la forma estratégica `$2 \times 2$`:

| Firma 1 \ Firma 2 | Pelear `$(P)$` | Conceder `$(C)$` |
| :--- | :--- | :--- |
| **Entrar `$(E)$`** | `$-1, -1$` | `$1, 1$` |
| **No entrar `$(N)$`** | `$0, 2$` | `$0, 2$` |

Observa un detalle revelador: en la fila `$N$`, los pagos son `$(0, 2)$` tanto bajo `$P$` como bajo `$C$`, porque si la Firma 1 no entra, el plan contingente de la Firma 2 nunca se ejecuta.

### Ejemplo 2: Cuando un Mismo Jugador Mueve Dos Veces

Considera ahora un juego donde el Jugador 1 mueve **primero** (eligiendo `$Z, X$` o `$Y$`), luego mueve el Jugador 2 (eligiendo `$R$` o `$L$`), y si el camino pasó por `$(X, L)$` vuelve a mover el **Jugador 1** en un segundo nodo eligiendo `$B$` o `$A$`.

¿Cuántas estrategias tiene el Jugador 1? **¡Cuidado!** No son `3` ni `5`. El Jugador 1 tiene **dos** conjuntos de información:
* `$h_{11}$` (raíz): `$A(h_{11}) = \{Z, X, Y\}$` (`3` acciones).
* `$h_{12}$` (tras `$X$` y `$L$`): `$A(h_{12}) = \{B, A\}$` (`2` acciones).

Por lo tanto, el espacio de estrategias del Jugador 1 tiene `$|S_1| = 3 \times 2 = 6$` planes completos:

$$
\begin{align*}
S_1 = \{ZB, ZA, XB, XA, YB, YA\}
\end{align*}
$$

Aunque tras elegir `$Z$` o `$Y$` el segundo nodo `$h_{12}$` jamás se alcance, la definición formal `$(s_1: H_1 \to A_1)$` exige especificar una acción allí. Si el Jugador 2 elige entre `$R$` y `$L$` (con `$|S_2|$` dependiendo de cuántos conjuntos de información tenga), cada par `$(s_1, s_2)$` lleva a una única hoja del árbol y llena una celda de la matriz.

---

## Síntesis: Forma Extensiva vs. Forma Estratégica

| Criterio | Forma Extensiva `$(\Gamma)$` | Forma Estratégica `$(G(\Gamma))$` |
| :--- | :--- | :--- |
| **Objeto visual** | Árbol dirigido con nodos `$K$`, aristas y líneas punteadas. | Matriz de pagos (para 2 jugadores) o tensor `$n$`-dimensional. |
| **Qué hace explícito** | Orden temporal exacto y qué sabe cada jugador en cada nodo `$(H_i)$`. | Conjunto completo de planes contingentes `$(S_i)$` y pagos directos `$(\pi_i)$`. |
| **Ventaja analítica** | Permite detectar amenazas no creíbles e inducción hacia atrás (Unidad 3). | Permite aplicar dominancia iterativa, Equilibrio de Nash y suma cero (Unidad 2). |

Con la Unidad 1 (Estructura Teórica) ya dominada, entramos en la **Unidad 2: Análisis de la Forma Estratégica**. En la **Clase 04** aprenderemos el primer método para resolver matrices sin adivinar: la **Eliminación Iterativa de Estrategias Estrictamente Dominadas (E.I.E.E.D.)**.
