---
title: "Práctica 01: Taller 1 Resuelto — Árboles, Matrices, Dominancia, Nash y Suma Cero"
course: "teoria-de-juegos"
order: 15
classType: "practica"
description: "Solución práctica y directa del Primer Taller de Teoría de Juegos: juego de entrada, paso de árbol a matriz, Batalla de los Sexos, E.I.E.E.D., Nash en puras y mixtas, cabras en campo común, suma cero y tiro penal."
math: true
unit: "Prácticas y Talleres Resueltos"
conceptos: ["Juego de entrada", "Eliminación iterativa (E.I.E.E.D.)", "Tragedia de los comunes", "Tiro penal (suma cero)"]
---

## Enfoque Práctico: Al Grano y Sin Relleno

Aquí vamos a resolver los ejercicios del **Primer Taller** como realmente se resuelven en un parcial: entendiendo qué decide cada jugador, reemplazando los números directamente, armando las matrices limpias y marcando las **mejores respuestas** para encontrar el equilibrio. Cero adornos innecesarios.

---

## Lista de Ejercicios (Bloque Práctico)

1. **Juego de entrada:** Firma 1 decide si entra o no al mercado de Firma 2 (`$2$` millones de monopolio; `$1$` y `$1$` si concede; `$-1$` y `$-1$` si pelea). Representar en forma extensiva y estratégica.
2. **Árbol de la Figura 1 a forma estratégica:** Jugador 1 elige `$\{Z, X, Y\}$`; Jugador 2 elige `$\{R, L\}$` (sin distinguir entre `$Z$` y `$X$`, pero sí sabiendo si fue `$Y$`); tras `$(X, L)$` el Jugador 1 elige `$\{B, A\}$`.
3. **Batalla de los Sexos (`$B$` = basketball, `$S$` = shopping):** Tabla `1`: `$(3,2), (1,1), (0,0), (2,3)$`. Forma estratégica/extensiva simultánea y secuencial; mejores respuestas y equilibrios en puras y mixtas.
4. **Matriz `$3\times 3$` (Tabla 2):** E.I.E.E.D., equilibrios de Nash en puras y en mixtas.
5. **Matriz `$3\times 3$` (Tabla 3):** ¿Sobreviven estrategias a la eliminación iterativa? Equilibrios en puras.
6. **Elección de cursos (Juegos vs. Macro):** Jugador 1 prefiere Juegos (`$2$` vs `$1$`), Jugador 2 prefiere Macro (`$2$` vs `$1$`), `$(0,0)$` si van separados.
7. **Juego de las cabras en campo común:** `$n$` campesinos eligen `$g_i$` cabras, `$G = \sum g_i$`, costo `$c$`, valor `$v(G)$`. Forma normal y equilibrio de Nash.
8. **Dividir un pastel `$(x, y)$`:** Demandas simultáneas factibles si `$g(x,y) \leq 1$`, de lo contrario status quo `$(x_0, y_0)$`.
9. **Suma cero (`$2\times 2$` y `$3\times 2$`):** Punto de silla, Maximin, Minimax y estrategias mixtas.
10. **Tiro penal (suma cero):** Portero `$(I, D)$` vs. Pateador `$(I, D)$`. Valores maximin, minimax y equilibrio.

---

## Solucionario Directo Paso a Paso

### 1. El Juego de Entrada (Firma 1 vs. Firma 2)

* **¿Cómo ocurre?** Primero mueve Firma 1 (`Entrar` o `No entrar`). Solo si entra, mueve Firma 2 (`Pelear` o `Conceder`).
* **Pagos:** Si `No entra` `$\to (0, 2)$`. Si `Entra` y `Concede` `$\to (1, 1)$`. Si `Entra` y `Pelea` `$\to (-1, -1)$`.
* **Forma estratégica (matriz `$2\times 2$`):**

| Firma 1 \ Firma 2 | Pelear `$(P)$` | Conceder `$(C)$` |
| :--- | :--- | :--- |
| **Entrar `$(E)$`** | `$-1, -1$` | **`$1, 1$`** |
| **No entrar `$(N)$`** | `$0, 2$` | `$0, 2$` |

Si Firma 1 entra, Firma 2 prefiere ganar `1` que perder `-1`, así que concede. Anticipando eso, Firma 1 entra. Equilibrio perfecto en subjuegos: **`$(E, C)$`**.

---

### 2. Árbol de la Figura 1 a Forma Estratégica

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-arbol-fig1-light.svg" alt="Árbol en forma extensiva de la Figura 1 del Taller 1: Jugador 1 elige Z, X o Y; Jugador 2 no distingue Z de X (conjunto h1), pero sí ve Y; tras (X, L), Jugador 1 elige B o A." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-arbol-fig1-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: árbol en forma extensiva de la Figura 1 del Taller 1 con el conjunto de información h1 de Jugador 2.</figcaption>
</figure>

* **¿Qué decide cada uno?**
  * Jugador 1 tiene dos momentos: al inicio `$\{Z, X, Y\}$`, y si pasa por `$(X, L)$` elige `$\{B, A\}$`. Combinando sus opciones: `$S_1 = \{ZB, ZA, XB, XA, YB, YA\}$` (`6` estrategias).
  * Jugador 2 tiene dos situaciones: si ve `$Z$` o `$X$` (unidos por línea punteada, no los distingue) elige `$\{R, L\}$`, y si ve `$Y$` también elige `$\{R, L\}$`. Combinando: `$S_2 = \{RR, RL, LR, LL\}$` (primera letra tras `$Z/X$`, segunda letra tras `$Y$`).

* **Matriz de pagos** (siguiendo cada camino en el árbol hasta su hoja):

| 1 \ 2 | `$RR$` | `$RL$` | `$LR$` | `$LL$` |
| :--- | :--- | :--- | :--- | :--- |
| **`$ZB$`** | `$1, 1$` | `$1, 1$` | `$0, 0$` | `$0, 0$` |
| **`$ZA$`** | `$1, 1$` | `$1, 1$` | `$0, 0$` | `$0, 0$` |
| **`$XB$`** | `$0, 0$` | `$0, 0$` | `$3, 2$` | `$3, 2$` |
| **`$XA$`** | `$0, 0$` | `$0, 0$` | `$1, 2$` | `$1, 2$` |
| **`$YB$`** | `$2, 2$` | `$2, 3$` | `$2, 2$` | `$2, 3$` |
| **`$YA$`** | `$2, 2$` | `$2, 3$` | `$2, 2$` | `$2, 3$` |

---

### 3. La Batalla de los Sexos (`$B$` = Basketball, `$S$` = Shopping)

* **Simultáneo:** Hay dos Equilibrios de Nash en puras: **`$(B, B)$`** con pagos `$(3, 2)$` y **`$(S, S)$`** con pagos `$(2, 3)$`.
* **Secuencial (G mueve primero, B observa y responde):**
  * Si `$G$` va a `$B$`, `$B$` elige `$B$` `$(2 > 1)$` `$\to (3, 2)$`.
  * Si `$G$` va a `$S$`, `$B$` elige `$S$` `$(3 > 0)$` `$\to (2, 3)$`.
  * Como `$G$` prefiere `3` sobre `2`, elige `$B$` y el único resultado por inducción hacia atrás es **`$(B, B)$`**.
* **Equilibrio en mixtas (simultáneo):** Sea `$p$` la probabilidad con la que `$G$` elige `$B$`, y `$q$` la probabilidad con la que `$B$` elige `$B$`.
  * Para hacer indiferente a `$B$` entre elegir `$B$` o `$S$`:

  $$
  \begin{align*}
  2p + 0(1 - p) &= 1p + 3(1 - p) \\
  2p &= 3 - 2p \implies 4p = 3 \implies p = \frac{3}{4}
  \end{align*}
  $$

  * Para hacer indiferente a `$G$` entre elegir `$B$` o `$S$`:

$$
\begin{align*}
3q + 1(1 - q) &= 0q + 2(1 - q) \\
2q + 1 &= 2 - 2q \implies 4q = 1 \implies q = \frac{1}{4}
\end{align*}
$$

* **Equilibrio mixto:** `$G$` juega `$(3/4, 1/4)$` y `$B$` juega `$(1/4, 3/4)$`.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-batalla-mixtas-light.svg" alt="Correspondencias de mejor respuesta en el cuadrado [0,1]x[0,1] para la Batalla de los Sexos, mostrando los dos equilibrios puros (0,0) y (1,1) y el equilibrio mixto en (3/4, 1/4)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-batalla-mixtas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: las correspondencias de mejor respuesta se cruzan en tres puntos: dos equilibrios puros en las esquinas y uno mixto interior en (3/4, 1/4).</figcaption>
</figure>

---

### 4. Matriz `$3\times 3$` (Tabla 2)

| 1 \ 2 | `$R$` | `$S$` | `$T$` |
| :--- | :--- | :--- | :--- |
| **`$A$`** | `$3, 0$` | `$2, 2$` | `$1, 1$` |
| **`$B$`** | `$4, 4$` | `$0, 3$` | `$2, 2$` |
| **`$C$`** | `$1, 3$` | `$1, 0$` | `$0, 2$` |

1. **Eliminación iterativa (E.I.E.E.D.):**
   * Para 1, compara `$A$` vs `$C$`: contra `$R$` `$(3>1)$`, contra `$S$` `$(2>1)$`, contra `$T$` `$(1>0)$`. **`$A$` domina a `$C$`**, así que **eliminamos `$C$`** (queda `$\{A, B\} \times \{R, S, T\}$`).
   * En la tabla restante, 2 compara `$S$` vs `$T$`: contra `$A$` `$(2>1)$`, contra `$B$` `$(3>2)$`. **`$S$` domina a `$T$`**, así que **eliminamos `$T$`** (queda `$\{A, B\} \times \{R, S\}$`).
   * Ahora nadie domina a nadie. **Sobreviven `$\{A, B\} \times \{R, S\}$`**.
2. **Equilibrios de Nash en puras** (buscando mejores respuestas en la matriz `$2\times 2$` sobreviviente):
   * Si 2 juega `$R$`, 1 elige `$B$` `$(4>3)$`. Si 2 juega `$S$`, 1 elige `$A$` `$(2>0)$`.
   * Si 1 juega `$A$`, 2 elige `$S$` `$(2>0)$`. Si 1 juega `$B$`, 2 elige `$R$` `$(4>3)$`.
   * **Equilibrios puros:** **`$(A, S)$`** y **`$(B, R)$`**.
3. **Equilibrio en mixtas** (sobre `$\{A, B\} \times \{R, S\}$`, sea `$p$` prob. de `$A$` y `$q$` prob. de `$R$`):
   * Indiferencia de 2 (`$R$` vs `$S$`): `$0p + 4(1-p) = 2p + 3(1-p) \implies 4 - 4p = 3 - p \implies 3p = 1 \implies p = \frac{1}{3}$`.
   * Indiferencia de 1 (`$A$` vs `$B$`): `$3q + 2(1-q) = 4q + 0(1-q) \implies 2 + q = 4q \implies 3q = 2 \implies q = \frac{2}{3}$`.
   * **Equilibrio mixto:** Jugador 1 usa `$(1/3, 2/3, 0)$` y Jugador 2 usa `$(2/3, 1/3, 0)$`.

---

### 5. Matriz `$3\times 3$` (Tabla 3)

| 1 \ 2 | `$I$` | `$C$` | `$D$` |
| :--- | :--- | :--- | :--- |
| **`$A$`** | `$2, 0$` | `$1, 1$` | `$4, 2$` |
| **`$M$`** | `$3, 4$` | `$1, 2$` | `$2, 3$` |
| **`$B$`** | `$1, 3$` | `$0, 2$` | `$3, 0$` |

* **¿Se elimina algo?** Para 1: `$A$` gana contra `$D$`, `$M$` contra `$I$`, y `$B$` pierde contra `$M$` en `$I, C$` pero le gana en `$D$` `$(3>2)$`. Para 2: `$I$` gana en `$M, B$`, `$D$` gana en `$A$`, `$C$` nunca es mejor pero tampoco está estrictamente dominada por ninguna columna pura sola. **Todas las estrategias puras sobreviven** a dominancia estricta entre puras.
* **Mejores respuestas en puras:**
  * Fila `$A$`: mejor de 2 es `$D$` `$(2)$`. En col `$D$`, mejor de 1 es `$A$` `$(4)$`. **¡Coinciden en `$(A, D)$`!**
  * Fila `$M$`: mejor de 2 es `$I$` `$(4)$`. En col `$I$`, mejor de 1 es `$M$` `$(3)$`. **¡Coinciden en `$(M, I)$`!**
  * Fila `$B$`: mejor de 2 es `$I$` `$(3)$`, pero en `$I$` 1 prefiere `$M$`.
* **Equilibrios de Nash en puras:** **`$(A, D)$`** y **`$(M, I)$`**.

---

### 6. Elección de Cursos (Juegos vs. Macroeconomía)

| 1 \ 2 | Juegos `$(J)$` | Macro `$(M)$` |
| :--- | :--- | :--- |
| **Juegos `$(J)$`** | **`$2, 1$`** | `$0, 0$` |
| **Macro `$(M)$`** | `$0, 0$` | **`$1, 2$`** |

Es exactamente una Batalla de los Sexos.
* **Equilibrios puros:** **`$(J, J)$`** y **`$(M, M)$`**.
* **Equilibrio mixto:** `$p = 2/3$` para que 2 sea indiferente `$(1p = 2(1-p))$`, y `$q = 1/3$` para que 1 sea indiferente `$(2q = 1(1-q))$`.

---

### 7. Campesinos y Cabras en el Campo Común (Punto 14 del Taller)

* **Elementos del juego:** `$n$` campesinos, cada uno elige `$g_i \geq 0$` cabras. El beneficio de cada campesino es:

$$
\begin{align*}
\Pi_i(g_1, \ldots, g_n) = \left[v(G) - c\right] g_i, \quad \text{con } G = \sum_{j=1}^n g_j
\end{align*}
$$

* **¿Qué es un Equilibrio de Nash aquí?** Cada campesino elige `$g_i^*$` tomando como dadas las cabras de los demás `$G_{-i}^*$` para maximizar su beneficio. Derivando respecto a `$g_i$` (suponiendo solución interior `$G^* < G_{\max}$`):

$$
\begin{align*}
\frac{\partial \Pi_i}{\partial g_i} = v(G^*) + g_i^* v'(G^*) - c = 0
\end{align*}
$$

Sumando esta condición para los `$n$` campesinos obtenemos `$n v(G^*) + G^* v'(G^*) - nc = 0$`, es decir, cada quien mete cabras hasta que su ganancia neta marginal privada es cero, ignorando el daño que su cabra extra le hace al pasto de todos `$(v'(G^*) < 0)$`: sobreexplotan el campo común.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-cabras-comunes-light.svg" alt="Comparación entre el óptimo social G* (donde el ingreso marginal social iguala el costo c) y el Equilibrio de Nash G_N con mayor número de cabras y sobreexplotación del campo común." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-cabras-comunes-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: en el equilibrio de Nash (G_N) los campesinos introducen más cabras que en el óptimo social (G*), generando sobreexplotación del pasto común.</figcaption>
</figure>

---

### 8. Dividir el Pastel (Punto 11 del Taller)

Si ambos piden `$(x, y)$` simultáneamente con `$x \geq x_0$`, `$y \geq y_0$` y `$g(x, y) \leq 1$`:

* Todo punto sobre la **frontera eficiente** donde `$g(x^*, y^*) = 1$` (con `$x^* \geq x_0$` y `$y^* \geq y_0$`) es un **Equilibrio de Nash**: si cualquiera pide un centavo más, se pasan del pastel `$(g > 1)$` y caen al status quo `$(x_0, y_0)$`; si piden menos, ganan menos directamente.
* Además, cualquier par donde alguno pida tanto que el otro no tenga margen para mejorar por encima de su status quo también puede ser equilibrio trivial si ninguno gana desviándose unilateralmente.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-pastel-frontera-light.svg" alt="Zona de acuerdos factibles g(x, y) <= 1 desde el punto status quo (x0, y0) y el arco de frontera eficiente g(x*, y*) = 1 que constituye los Equilibrios de Nash." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-pastel-frontera-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: todos los puntos sobre la frontera eficiente g(x*, y*) = 1 a partir del status quo (x0, y0) son Equilibrios de Nash en el juego de dividir el pastel.</figcaption>
</figure>

---

### 9. Matrices de Suma Cero (Puntos 17 y 18 del Taller)

1. **Matriz `$I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$`:**
   * En puras: `$\max_j \min_k = \max\{0, 0\} = 0$` y `$\min_k \max_j = \min\{1, 1\} = 1$`. No hay punto de silla puro.
   * En mixtas: por simetría, ambos mezclan **`$50/50$`** `$((1/2, 1/2))$`, y el **valor del juego** es `$v^* = 1(1/2)(1/2) + 1(1/2)(1/2) = \frac{1}{2}$`.

2. **Matriz `$\begin{pmatrix} 2 & 3 \\ 1 & 0 \\ 2 & 3 \end{pmatrix}$`:**
   * Mínimos de fila: `$\{2, 0, 2\} \implies \text{Maximin } v_1 = 2$` (filas 1 y 3).
   * Máximos de columna: `$\{2, 3\} \implies \text{Minimax } v_2 = 2$` (columna 1).
   * Como `$v_1 = v_2 = 2$`, **hay punto de silla puro** con valor **`$v^* = 2$`** en las estrategias **`$(Fila 1, Col 1)$`** y **`$(Fila 3, Col 1)$`**.

3. **El Tiro Penal (Portero = 1, Pateador = 2):**
   * Si coinciden (`$(I,I)$` o `$(D,D)$`), el portero ataja y recibe `+1` (pateador `-1`). Si no coinciden, gol del pateador (`-1` para el portero). Es idéntico a *Matching Pennies*:

| Portero \ Pateador | Izquierda `$(I)$` | Derecha `$(D)$` |
| :--- | :--- | :--- |
| **Izquierda `$(I)$`** | `$1, -1$` | `$-1, 1$` |
| **Derecha `$(D)$`** | `$-1, 1$` | `$1, -1$` |

   * En puras: Maximin `$-1$`, Minimax `$+1$` (no hay equilibrio puro).
   * En mixtas: ambos eligen **`$(1/2, 1/2)$`** (`50%` izquierda, `50%` derecha) y el valor esperado del juego es **`$v^* = 0$`**.
