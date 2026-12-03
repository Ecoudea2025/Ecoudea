---
title: "Práctica 02: Taller 2 Resuelto — Cournot, Bertrand, Bienes Públicos, Arbitraje y Comercio"
course: "teoria-de-juegos"
order: 16
classType: "practica"
description: "Resolución práctica y directa del Segundo Taller: Cournot discreto paso a paso reemplazando cantidades en matriz, Cournot con N empresas, Bertrand homogéneo y diferenciado, pescadores, relación sentimental, arbitraje y Harrison & Rutström (1991)."
math: true
unit: "Prácticas y Talleres Resueltos"
conceptos: ["Cournot discreto", "Cournot con N firmas", "Bertrand diferenciado", "Bienes públicos (Samuelson)"]
---

## Enfoque Práctico: Cuentas Directas y Matrices Claras

En este taller trabajamos los modelos económicos aplicados. En lugar de llenar las páginas de teoría de conjuntos o símbolos redundantes, planteamos directamente la función de beneficios, **reemplazamos los números**, armamos la matriz o las rectas de mejor respuesta y encontramos el Equilibrio de Nash.

---

## Lista de Ejercicios (Bloque Práctico)

1. **Pescadores en área común:** Comparar solución del planificador vs. equilibrio de Nash.
2. **Cournot discreto `$(\{q_B, q_M, q_A\} = \{1, 2, 3\})$`:** Demanda `$P = 7 - (q_1 + q_2)$`, costo marginal `$c = 1$`. Forma extensiva, estratégica y Equilibrio de Nash.
3. **Cournot con `$N$` empresas:** Demanda `$P(Q) = a - bQ$`, costo `$C_i = c q_i$`. Equilibrio de Nash y límite cuando `$N \to \infty$`.
4. **Bertrand con demanda `$F_i(p_i, p_j) = p_j - p_i$`:** Forma estratégica, equilibrio de Nash y verificación de la Paradoja de Bertrand.
5. **Cournot finito (`$q_m^h = \frac{a-c}{4}$` vs. `$q_c = \frac{a-c}{3}$`):** Mostrar dominancia estricta y dilema del prisionero.
6. **Bienes públicos (`$u_i = x \cdot c_i^{-1}$` y aporte voluntario `$G = g_1 + g_2$`):** Condición de Lindahl-Bowen-Samuelson y equilibrio de Nash.
7. **Arbitraje de Oferta Final** con `$x \sim N(\mu, \sigma^2)$`.
8. **Relación sentimental `$(u_1 = e_1(c + e_2 - e_1))$`:** Mejores respuestas, gráfica y equilibrio de Nash.
9. **Bertrand con productos diferenciados `$(q_1 = a - p_1 + p_2)$`:** Mejores respuestas, gráfica y equilibrio de Nash.
10. **Harrison y Rutström (1991):** Análisis del juego comercial de la Tabla I (`EE.UU.` vs. `CE`).

---

## Solucionario Directo Paso a Paso

### 1. Pescadores en Área Restringida (Planificador vs. Nash)
Cada pescador elige `$h_i$` horas, `$H = \sum_{i=1}^n h_i$`, y su pago es `$U_i = \rho(H) h_i - c(h_i)$`.

* **Planificador (maximiza la suma `$\sum_{j=1}^n U_j = \rho(H) H - \sum_{j=1}^n c(h_j)$`):**
  Derivando respecto a `$h_i$`:

  $$
  \begin{align*}
  \rho(H) + H \rho'(H) - c'(h_i) = 0 \implies \rho(H) + H \rho'(H) = c'(h_i)
  \end{align*}
  $$

* **Equilibrio de Nash (cada pescador maximiza solo su propio `$U_i$`):**
  Derivando `$U_i$` respecto a `$h_i$` tomando como dadas las horas de los demás:

  $$
  \begin{align*}
  \rho(H) + h_i \rho'(H) - c'(h_i) = 0 \implies \rho(H) + h_i \rho'(H) = c'(h_i)
  \end{align*}
  $$

* **Comparación:** Como `$\rho'(H) < 0$` (a más gente pescando, rinde menos la hora) y `$h_i < H$`, el término negativo `$h_i \rho'(H)$` es más pequeño en magnitud que `$H \rho'(H)$`. En Nash cada pescador ignora el daño que les hace a los otros `$n-1$` compañeros y **trabaja más horas que el óptimo social** (tragedia de los comunes).

---

### 2. Cournot Discreto `$(\{1, 2, 3\})$` — Método Directo

Tenemos `$2$` firmas (`$1$` y `$2$`), cada una con tres niveles de producción posibles: `$S_1 = S_2 = \{q_B, q_M, q_A\} = \{1, 2, 3\}$`.

1. **Función de beneficio:** `$\Pi_i = P(Q)q_i - c_i q_i$`.
2. **Reemplazamos la demanda inversa `$P(Q) = 7 - (q_1 + q_2)$` y `$c_i = 1$`:**

$$
\begin{align*}
\Pi_1(q_1, q_2) &= \left[7 - (q_1 + q_2)\right] q_1 - 1 \cdot q_1 = (6 - q_1 - q_2) q_1 \\
\Pi_2(q_1, q_2) &= \left[7 - (q_1 + q_2)\right] q_2 - 1 \cdot q_2 = (6 - q_1 - q_2) q_2
\end{align*}
$$

3. **Calculamos cada celda reemplazando directamente `$(q_1, q_2)$`:**
   * `$(1, 1)$`: `$\Pi_1 = (6 - 1 - 1)(1) = 4$`, `$\Pi_2 = 4$`.
   * `$(1, 2)$`: `$\Pi_1 = (6 - 1 - 2)(1) = 3$`, `$\Pi_2 = (6 - 1 - 2)(2) = 6$`.
   * `$(1, 3)$`: `$\Pi_1 = (6 - 1 - 3)(1) = 2$`, `$\Pi_2 = (6 - 1 - 3)(3) = 6$`.
   * `$(2, 1)$`: `$\Pi_1 = 6$`, `$\Pi_2 = 3$`.
   * `$(2, 2)$`: `$\Pi_1 = (6 - 2 - 2)(2) = 4$`, `$\Pi_2 = 4$`.
   * `$(2, 3)$`: `$\Pi_1 = (6 - 2 - 3)(2) = 2$`, `$\Pi_2 = (6 - 2 - 3)(3) = 3$`.
   * `$(3, 1)$`: `$\Pi_1 = 6$`, `$\Pi_2 = 2$`.
   * `$(3, 2)$`: `$\Pi_1 = 3$`, `$\Pi_2 = 2$`.
   * `$(3, 3)$`: `$\Pi_1 = (6 - 3 - 3)(3) = 0$`, `$\Pi_2 = 0$`.

4. **Armamos la matriz `$3 \times 3$` (`B = 1`, `M = 2`, `A = 3`) y buscamos mejores respuestas:**

| Firma 1 \ Firma 2 | `$B = 1$` | `$M = 2$` | `$A = 3$` |
| :--- | :--- | :--- | :--- |
| **`$B = 1$`** | `$4, 4$` | `$3, 6^*$` | **`$2^*, 6^*$`** |
| **`$M = 2$`** | `$6^*, 3$` | **`$4^*, 4^*$`** | `$2^*, 3$` |
| **`$A = 3$`** | **`$6^*, 2^*$`** | `$3, 2^*$` | `$0, 0$` |

* En **Forma Extensiva:** es un árbol donde Firma 1 elige `$\{1, 2, 3\}$` y Firma 2 elige `$\{1, 2, 3\}$` dentro de un único conjunto de información (unido por línea punteada porque deciden simultáneamente).
* **Equilibrios de Nash en puras:** Donde coinciden ambas mejores respuestas (`*`): el equilibrio interior simétrico **`$(M, M) = (2, 2)$`** con beneficios **`$(4, 4)$`** (que coincide con la fórmula continua `$\frac{7-1}{3} = 2$`), además de los dos equilibrios asimétricos en el borde **`$(1, 3)$`** y **`$(3, 1)$`** debido a empates de mejor respuesta (`2 = 2` y `6 = 6`).

---

### 3. Cournot con `$N$` Empresas
Beneficio de la firma `$i$`: `$\Pi_i = (a - b Q - c) q_i$`. Derivando respecto a `$q_i$` (usando `$Q = q_i + Q_{-i}$`):

$$
\begin{align*}
a - b Q - b q_i - c = 0
\end{align*}
$$

Por simetría todas producen lo mismo (`$q_i = q^*$` y `$Q = N q^*$`):

$$
\begin{align*}
a - b(N + 1) q^* - c = 0 \implies q^* = \frac{a - c}{b(N + 1)}, \qquad Q^* = \frac{N}{N + 1}\frac{a - c}{b}
\end{align*}
$$

El precio es `$P^* = a - b Q^* = \frac{a + N c}{N + 1}$`. Cuando **`$N \to \infty$`**, `$q^* \to 0$`, `$Q^* \to \frac{a-c}{b}$` y **`$P^* \to c$`** (competencia perfecta).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica2-cournot-n-light.svg" alt="Evolución del precio de equilibrio P*(N) cayendo asintóticamente hacia el costo marginal c y de la cantidad total Q*(N) acercándose a (a-c)/b conforme aumenta el número de firmas N." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica2-cournot-n-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: conforme crece el número de empresas N en Cournot, el precio converge al costo marginal c y el resultado se aproxima a competencia perfecta.</figcaption>
</figure>

---

### 4. Bertrand con Demanda `$F_i(p_i, p_j) = p_j - p_i$` (Punto 5 del Taller)
Beneficio de la firma `$i$`: `$\Pi_i = (p_i - c)(p_j - p_i)$`. Derivando respecto a `$p_i$`:

$$
\begin{align*}
(p_j - p_i) - (p_i - c) = 0 \implies p_i = \frac{p_j + c}{2}
\end{align*}
$$

Por simetría `$(p_i^* = p_j^* = p^*)$`: `$p^* = \frac{p^* + c}{2} \implies p^* = c$`. Con esta función de demanda lineal especial, el único equilibrio vuelve a ser **`$p_1^* = p_2^* = c$`** con beneficios cero, así que **se mantiene la Paradoja de Bertrand**.

---

### 5. Cournot Finito `$\left\{q_m^h = \frac{a-c}{4}, \; q_c = \frac{a-c}{3}\right\}$` (Punto 6 del Taller)
Reemplazando en `$\Pi_i = (a - c - q_1 - q_2) q_i$`:
* Ambas cooperan `$(q_m^h, q_m^h)$`: cada una gana `$\frac{(a-c)^2}{8}$`.
* Una coopera y la otra produce `$q_c$`: la que produce `$q_c$` gana `$\frac{5}{36}(a-c)^2$` (mayor que `$\frac{1}{8} = \frac{4.5}{36}$`), y la que coopera gana `$\frac{5}{48}(a-c)^2$`.
* Ambas en Cournot `$(q_c, q_c)$`: cada una gana `$\frac{(a-c)^2}{9}$`.

Como `$\frac{5}{36} > \frac{1}{8}$` y `$\frac{1}{9} > \frac{5}{48}$` `$(\frac{16}{144} > \frac{15}{144})$`, **`$q_c$` domina estrictamente a `$q_m^h$`**. Terminan en `$(q_c, q_c)$` ganando `$\frac{(a-c)^2}{9} < \frac{(a-c)^2}{8}$`: es un **Dilema del Prisionero**.

---

### 6. Bienes Públicos y Eficiencia (Puntos 7 y 9 del Taller)
* **Punto 7 (`$u_i = x \cdot c_i^{-1}$` con `$\alpha = (1, 1)$`):** Maximizar `$W = \frac{x}{c_1} + \frac{x}{c_2}$` sujeto a la tecnología de provisión implica que la suma de las tasas marginales de sustitución iguala al costo marginal de transformación (`$\sum TMS_i = TMT$`, condición de **Lindahl-Bowen-Samuelson**).
* **Punto 9 (Aporte voluntario `$G = g_1 + g_2$`):** El planificador iguala `$\frac{\partial u_1/\partial G}{\partial u_1/\partial x_1} + \frac{\partial u_2/\partial G}{\partial u_2/\partial x_2} = \frac{1}{f'(G)}$` (Samuelson). En contraste, en el **Equilibrio de Nash** cada agente iguala solo *su propia* TMS `$(\frac{\partial u_i/\partial G}{\partial u_i/\partial x_i} = 1)$`, generando **subprovisión** del bien público (*free-riding*).

---

### 7. Arbitraje de Oferta Final con `$x \sim N(\mu, \sigma^2)$` (Punto 10 del Taller)
Como ya derivamos en la [Clase 08](/cursos/teoria-de-juegos/teoria-de-juegos-clase-08-arbitraje-oferta-final "Regla de la mediana en el arbitraje de oferta final"), igualando las C.P.O. de empresa y sindicato se obtiene `$F\left(\frac{w_f^* + w_g^*}{2}\right) = \frac{1}{2}$`. Como la normal es simétrica, la mediana es `$\mu$`, y usando `$f(\mu) = \frac{1}{\sqrt{2\pi\sigma^2}}$`:

$$
\begin{align*}
w_g^* = \mu + \sqrt{\frac{\pi\sigma^2}{2}}, \qquad w_f^* = \mu - \sqrt{\frac{\pi\sigma^2}{2}}
\end{align*}
$$

A mayor incertidumbre `$\sigma^2$`, más se separan las ofertas; a menor incertidumbre, ambas convergen a `$\mu$`.

---

### 8. Relación Sentimental (`$u_1 = e_1(c + e_2 - e_1)$`, Punto 11 del Taller)
1. **Mejores respuestas:** Derivamos `$u_1$` respecto a `$e_1$` y `$u_2$` respecto a `$e_2$`:

$$
\begin{align*}
\frac{\partial u_1}{\partial e_1} = c + e_2 - 2e_1 = 0 &\implies e_1(e_2) = \frac{c + e_2}{2} \\
\frac{\partial u_2}{\partial e_2} = c + e_1 - 2e_2 = 0 &\implies e_2(e_1) = \frac{c + e_1}{2}
\end{align*}
$$

2. **Equilibrio de Nash:** Por simetría `$(e_1^* = e_2^* = e^*)$`: `$e^* = \frac{c + e^*}{2} \implies e_1^* = e_2^* = c$`.
3. **Bienestar en equilibrio:** `$u_1(c, c) = c(c + c - c) = c^2$` y `$u_2(c, c) = c^2$`.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica2-relacion-sentimental-light.svg" alt="Rectas de mejor respuesta e1(e2) y e2(e1) cruzándose en el equilibrio de Nash (c, c)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica2-relacion-sentimental-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: intersección de las mejores respuestas en esfuerzo en el punto (c, c).</figcaption>
</figure>

---

### 9. Bertrand con Productos Diferenciados (Punto 12 del Taller)
Demandas `$q_1 = a - p_1 + p_2$` y `$q_2 = a - p_2 + p_1$`, costo marginal `$c > 0$`.
* **Beneficios:** `$\Pi_1 = (p_1 - c)(a - p_1 + p_2)$` y `$\Pi_2 = (p_2 - c)(a - p_2 + p_1)$`.
* **Mejores respuestas (derivando respecto a `$p_1$` y `$p_2$`):**

$$
\begin{align*}
(a - p_1 + p_2) - (p_1 - c) = 0 &\implies p_1(p_2) = \frac{a + c + p_2}{2} \\
(a - p_2 + p_1) - (p_2 - c) = 0 &\implies p_2(p_1) = \frac{a + c + p_1}{2}
\end{align*}
$$

* **Equilibrio de Nash:** Por simetría `$p^* = \frac{a + c + p^*}{2} \implies p_1^* = p_2^* = a + c$`. Como `$p^* > c$`, las firmas sí obtienen beneficios positivos `$(\Pi_i^* = a^2)$`.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica2-bertrand-diferenciado-light.svg" alt="Rectas de mejor respuesta en precios p1(p2) y p2(p1) cruzándose en (a+c, a+c), por encima del costo marginal c." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica2-bertrand-diferenciado-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio de Nash en precios con productos diferenciados en (a+c, a+c), superando la Paradoja de Bertrand.</figcaption>
</figure>

---

### 10. Harrison y Rutström (1991): Guerra Comercial EE.UU. vs. CE (Punto 13)
* **Contexto (Tabla I, p. 421):** Dos bloques (`EE.UU.` y `CE`) deciden simultáneamente si **Mantener `$(K)$`** su estructura arancelaria actual o **Abolir `$(A)$`** barreras frente al otro. Los pagos son cambios de bienestar (Variación Equivalente en miles de millones de dólares de 1973):

| EE.UU. \ CE | Mantener `$(K)$` | Abolir `$(A)$` |
| :--- | :--- | :--- |
| **Mantener `$(K)$`** | **`$0.0, \; 0.0$`** | `$0.85, \; -3.85$` |
| **Abolir `$(A)$`** | `$-3.31, \; 1.06$` | `$1.46, \; 0.62$` |

* **Solución directa:** Para la `CE`, **Mantener `$(K)$` es estrategia dominante** (`$0.0 > -3.85$` y `$1.06 > 0.62$`). Sabiendo que la `CE` jugará `$K$`, la mejor respuesta de `EE.UU.` es también **Mantener `$(K)$`** `$(0.0 > -3.31)$`. El único Equilibrio de Nash es **`$(K, K)$`** (y en forma extensiva sería un árbol con línea punteada en el segundo jugador por ser simultáneo).
