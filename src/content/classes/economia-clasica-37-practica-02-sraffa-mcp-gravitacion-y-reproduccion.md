---
title: "Práctica 02: Sraffa, Mercancía Patrón, Gravitación y Reproducción"
course: "economia-clasica"
order: 37
classType: "practica"
math: true
description: "Ejercicios resueltos sobre sistema sraffiano, bienes no básicos, construcción de la MCP, modelo de Boggio, Torrens y BBK."
bloom: "aplicar, analizar, evaluar"
prerequisites: "economia-clasica-6, economia-clasica-7, economia-clasica-8"
unit: "Módulo II: Prácticas Matriciales"
---

# Práctica 02: Sraffa, Mercancía Patrón, Gravitación y Reproducción

En esta práctica resolverás problemas de nivel parcial sobre el sistema definitivo de Piero Sraffa, la separación entre bienes básicos y no básicos, la construcción matricial de la Mercancía Compuesta Patrón, la convergencia gravitacional de Boggio y los sistemas dinámicos de reproducción de Torrens y BBK.

## Problemas Propuestos

### Bloque A: Sistema de Sraffa y Mercancía Compuesta Patrón (MCP)

> **Consejo de parcial:** Al construir la Mercancía Compuesta Patrón, recuerda que los multiplicadores `$\mathbf{k}$` forman el **vector propio a izquierda** de `$\mathbf{A}$` `($\mathbf{k}\mathbf{A} = \alpha^*\mathbf{k}$)`, mientras que los precios de equilibrio forman el vector propio a derecha de `$\mathbf{B}$`.

1. **(Ejemplo resuelto guiado)** Considere la economía básica de dos sectores con matriz técnica `$\mathbf{A} = \begin{bmatrix} 0.2 & 0.1 \\ 0.4 & 0.3 \end{bmatrix}$` y vector de trabajo `$\mathbf{l} = \begin{bmatrix} 0.5 \\ 0.5 \end{bmatrix}$`.
   - a) Calcule el valor propio dominante `$\alpha^*$` de `$\mathbf{A}$` y la razón patrón `$R$`.
   - b) Halle el vector propio a izquierda `$\mathbf{k} = [k_1, k_2]$` normalizado con `$k_1 = 1$` y verifique que la proporción entre producto y medios de producción en la MCP es idéntica para ambos bienes.
   - c) Si los trabajadores reciben `$\omega = 0.60$` del Producto Neto Patrón (PNP), calcule la tasa de ganancia `$r$` mediante la fórmula lineal de Sraffa.

2. **(Ejercicio guiado)** Sobre el sistema básico del punto 1, agregue un tercer bien no básico, perfume, bien 3, que utiliza `$(0.2)$` del bien 1, `$(0.1)$` del bien 2, `$(0)$` de sí mismo y `$(0.4)$` de trabajo. Con el bien 1 como numerario `($p_1 = 1$)`, `$r = 0.50$` y `$w_{l1}^E = 0.80$`, determine `$p_{21}$` y `$p_{31}$`. *, Pista: resuelva primero el subsistema básico `$2\times 2$` para hallar `$p_{21}$` y luego evalúe la tercera ecuación.*

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-p2-recta-sraffa-light.svg" alt="Recta sraffiana r = R(1 - omega) con R = 1.1920 y punto (0.60, 47.68%)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-p2-recta-sraffa-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: recta sraffiana r = 1.1920(1 − ω) señalando el equilibrio distributivo en ω = 0.60, r = 47.68%.</figcaption>
</figure>

### Bloque B: Gravitación (Boggio) y Precios de Reproducción (Torrens y BBK)

> **Consejo de parcial:** En Torrens `($\mathbf{y}_t = (\mathbf{u}+\mathbf{g}_t)\hat{\mathbf{y}}_t \mathbf{B}$)`, la suma de insumos por columna debe igualar la producción total del bien correspondiente. En BBK, la diferencia entre la producción total y esa suma da el consumo improductivo `$\mathbf{F}_t$`.

3. **(Iteraciones de Boggio)** En el mercado de un bien cuyo precio natural es `$p_i = 5$` y cuya demanda natural es `$y_i = 10$`, la regla Cantillon-Smith es `$p_{it} = 50 / y_{it}$` y la ecuación de ajuste es `$\dot{y}_i = 0.4(p_{it} - 5)$`. Calcule las dos primeras iteraciones discretas, `$t = 1$` y `$t = 2$` partiendo de `$y_{i1} = 20$`.

4. **(Torrens vs. BBK)** Considere la economía bisectorial de la Clase 8:
   - `$120$` trigo `$\oplus$` `$30$` carbón `$\to$` `$460$` trigo
   - `$240$` trigo `$\oplus$` `$12$` carbón `$\to$` `$60$` carbón
   - a) Bajo el modelo de **Torrens** (acumulación total), plantee las ecuaciones de reproducción y compruebe que `$g_{1t} = 54.16\%$` y `$g_{2t} = 14.58\%$` satisfacen el vaciado físico.
   - b) Bajo el modelo **BBK**, si los capitalistas deciden tasas de acumulación exógenas `$g_{1t} = 30\%$` y `$g_{2t} = 10\%$`, calcule el vector de consumo improductivo `$\mathbf{F}_t = [F_{1t}, F_{2t}]$` y los coeficientes de consumo `$\mathbf{f}_t = [f_{1t}, f_{2t}]$`.

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-p2-hiperbola-light.svg" alt="Hipérbola de demanda efectiva y*p = 50 y trayectoria desde (20, 2.50)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-p2-hiperbola-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: hipérbola yᵢₜ·pᵢₜ = 50 con equilibrio natural (10, 5) y trayectoria de ajuste desde abundancia inicial (20, 2.5).</figcaption>
</figure>

### Bloque C: Ejercicios Reto de Entrenamiento Adicional

> **Consejo de parcial:** Para verificar si una trayectoria de reproducción física en Torrens es viable en el período siguiente, multiplica `$\mathbf{y}_t \mathbf{B}^{-1}$` y comprueba que ambas componentes sigan siendo estrictamente positivas.

5. **(Reto de precios BBK en desequilibrio)** Con los datos y tasas exógenas del Punto 4b, `$g_{1t} = 30\%$`, `$g_{2t} = 10\%$`, `$f_{1t} = 0.0870$`, `$f_{2t} = 0.1300$`, resuelva las ecuaciones de circulación BBK tomando el trigo como numerario `($p_1 = 1$)` para hallar el precio relativo `$p_{21(t)}$` y las tasas de ganancia sectoriales `$r_{1t}$` y `$r_{2t}$`.

6. **(Reto de dinámica física de Torrens)** Usando la matriz sociotécnica `$\mathbf{B} = \begin{bmatrix} 6/23 & 3/46 \\ 4 & 1/5 \end{bmatrix}$` y el vector inicial `$\mathbf{y}_0 = [460, \; 60]$`, calcule `$\mathbf{B}^{-1}$` y determine el vector de producciones del período siguiente `$\mathbf{y}_1 = \mathbf{y}_0 \mathbf{B}^{-1}$`.

7. **Verdadero, Falso o Incierto (justifique analíticamente):**
   *"Si en el modelo BBK los capitalistas de todos los sectores deciden una misma tasa exógena de acumulación `($g_1 = g_2 = g^*$)`, la economía alcanza automáticamente el equilibrio clásico con tasas de ganancia uniformes `($r_1 = r_2$)`."*

## Solucionario y Guía Analítica Paso a Paso

### Solución Punto 1 (Autovalores, Autovectores y MCP)

**a)** Calculamos el polinomio característico `$\det(\alpha \mathbf{I} - \mathbf{A}) = 0$`:

$$
\begin{align*}
(\alpha - 0.2)(\alpha - 0.3) - (0.1)(0.4) &= \alpha^2 - 0.5\alpha + 0.06 - 0.04 = \alpha^2 - 0.5\alpha + 0.02 = 0 \\
\alpha^* &= \frac{0.5 + \sqrt{0.25 - 0.08}}{2} = \frac{0.5 + 0.4123}{2} = 0.4562 \\tag{ec37-1}
\end{align*}
$$

La razón patrón (tasa máxima de ganancia física) es:

$$
\begin{align*}
R = \frac{1 - \alpha^*}{\alpha^*} = \frac{1 - 0.4562}{0.4562} = 1.1920 \; (119.20\%) \\tag{ec37-2}
\end{align*}
$$

**b)** Resolvemos `$\mathbf{k}\mathbf{A} = \alpha^*\mathbf{k}$` con `$k_1 = 1$`:

$$
\begin{align*}
0.2(1) + 0.4 k_2 &= 0.4562(1) \implies k_2 = \frac{0.2562}{0.4} = 0.6405 \\tag{ec37-3}
\end{align*}
$$

Verificamos los insumos totales de la MCP `$\mathbf{k}\mathbf{A}$`:

$$
\begin{align*}
\mathbf{k}\mathbf{A} =
\begin{bmatrix}
1 & 0.6405
\end{bmatrix}
\begin{bmatrix}
0.2 & 0.1 \\
0.4 & 0.3
\end{bmatrix}
=
\begin{bmatrix}
0.4562 & 0.2922
\end{bmatrix} \\tag{ec37-4}
\end{align*}
$$

Comprobamos la homoteticidad: `$1 / 0.4562 = 2.192$` y `$0.6405 / 0.2922 = 2.192$`. Ambos sectores tienen exactamente la misma proporción entre producto bruto e insumos.

**c)** Aplicando la relación lineal exacta de Sraffa con `$\omega = 0.60$`:

$$
\begin{align*}
r = R(1 - \omega) = 1.1920(1 - 0.60) = 0.4768 \; (47.68\%) \\tag{ec37-5}
\end{align*}
$$

> **Errores frecuentes:** Confundir el vector propio a derecha `($\mathbf{A}\mathbf{v} = \alpha^*\mathbf{v}$)` con el vector propio a izquierda `($\mathbf{k}\mathbf{A} = \alpha^*\mathbf{k}$)`. Las cantidades de la MCP multiplican las **filas** de `$\mathbf{A}$`, por lo que siempre corresponden al vector propio a izquierda.

### Solución Punto 2 (Subsistema Básico y Bien No Básico)

Planteamos la primera ecuación del subsistema básico con `$p_1 = 1$`, `$r = 0.50$` y `$w_{l1}^E = 0.80$`:

$$
\begin{align*}
(0.2 + 0.1 p_{21})(1 + 0.50) + 0.5(0.80) &= 1 \\
0.30 + 0.15 p_{21} + 0.40 &= 1 \implies p_{21} = \frac{0.30}{0.15} = 2.00 \\tag{ec37-6}
\end{align*}
$$

Conocido `$p_{21} = 2.00$`, evaluamos de forma directa (sin retroalimentación) la ecuación del bien no básico 3:

$$
\begin{align*}
p_{31} = (0.2 + 0.1(2.00))(1 + 0.50) + 0.4(0.80) = (0.40)(1.50) + 0.32 = 0.92 \\tag{ec37-7}
\end{align*}
$$

### Solución Punto 3 (Iteraciones de Boggio)

- **Período `$t=1$`:** Con `$y_{i1} = 20$`, tenemos `$p_{i1} = 50 / 20 = 2.50$`, por debajo de `$p_i=5$` debido a la abundancia inicial. El ajuste es `$\dot{y}_{i1} = 0.4(2.50 - 5) = -1.00$`.
- **Período `$t=2$`:** La nueva oferta desciende a `$y_{i2} = 20 + (-1.00) = 19.00$`. El nuevo precio sube a `$p_{i2} = 50 / 19 = 2.6316$` y el ajuste es `$\dot{y}_{i2} = 0.4(2.6316 - 5) = -0.9474$`. La trayectoria converge hacia `$(y_i=10, p_i=5)$`.

### Solución Punto 4 (Torrens vs. BBK)

**a)** Verificamos las ecuaciones de reproducción de Torrens `$\mathbf{y}_t = (\mathbf{u}+\mathbf{g}_t)\hat{\mathbf{y}}_t \mathbf{B}$`:

$$
\begin{align*}
\text{Trigo:} \quad (1 + 0.5416)(120) + (1 + 0.1458)(240) &= 184.99 + 274.99 \approx 460 \\
\text{Carbón:} \quad (1 + 0.5416)(30) + (1 + 0.1458)(12) &= 46.25 + 13.75 = 60 \\tag{ec37-8}
\end{align*}
$$

**b)** Con `$g_{1t} = 0.30$` y `$g_{2t} = 0.10$` en el modelo BBK, calculamos el consumo improductivo:

$$
\begin{align*}
\mathbf{F}_t &= \mathbf{y}_t - (\mathbf{u}+\mathbf{g}_t)\hat{\mathbf{y}}_t \mathbf{B} \\
F_{1t} &= 460 - [(1.30)(120) + (1.10)(240)] = 460 - [156 + 264] = 40 \text{ trigo} \\
F_{2t} &= 60 - [(1.30)(30) + (1.10)(12)] = 60 - [39 + 13.2] = 7.8 \text{ carbón} \\tag{ec37-9}
\end{align*}
$$

Dividiendo entre las producciones brutas obtenemos los coeficientes de consumo: `$f_{1t} = 40 / 460 = 0.0870$` y `$f_{2t} = 7.8 / 60 = 0.1300$`.

> **Errores frecuentes:** En el modelo BBK, verificar siempre que `$F_{it} > 0$` para todos los sectores; si algún `$F_{it} < 0$`, las tasas de acumulación elegidas por los capitalistas violan la condición de viabilidad física `$(\mathbf{u}+\mathbf{g}_t)\hat{\mathbf{y}}_t \mathbf{B} < \mathbf{y}_t$`.

### Solución Punto 5 (Reto BBK en Desequilibrio)

Sustituyendo `$g_{1t} = 0.30$`, `$f_{1t} = 0.0870$` y `$p_1 = 1$` en la primera ecuación de circulación de BBK:

$$
\begin{align*}
(1 + 0.30)\left(\frac{6}{23} + \frac{3}{46} p_{21(t)}\right) + 0.0870 &= 1 \\
0.3391 + 0.08478 p_{21(t)} + 0.0870 &= 1 \implies p_{21(t)} = \frac{0.5739}{0.08478} = 6.769 \\tag{ec37-10}
\end{align*}
$$

Reemplazando `$p_{21(t)} = 6.769$` en las ecuaciones de producción `$(1+r_{it})(\mathbf{B}\mathbf{p})_i = p_i$`:

$$
\begin{align*}
(1 + r_{1t})\left(\frac{6}{23} + \frac{3}{46}(6.769)\right) &= 1 \implies 1 + r_{1t} = \frac{1}{0.7023} = 1.4239 \implies r_{1t} = 42.39\% \\
(1 + r_{2t})\left(4 + \frac{1}{5}(6.769)\right) &= 6.769 \implies 1 + r_{2t} = \frac{6.769}{5.3538} = 1.2643 \implies r_{2t} = 26.43\% \\tag{ec37-11}
\end{align*}
$$

### Solución Punto 6 (Reto de Dinámica Física en Torrens)

Calculamos el determinante de `$\mathbf{B}$` y su inversa:

$$
\begin{align*}
\det(\mathbf{B}) &= \left(\frac{6}{23}\right)\left(\frac{1}{5}\right) - \left(\frac{3}{46}\right)(4) = \frac{6}{115} - \frac{12}{46} = \frac{12 - 60}{230} = -\frac{48}{230} = -0.2087 \\
\mathbf{B}^{-1} &= -\frac{230}{48}
\begin{bmatrix}
\frac{1}{5} & -\frac{3}{46} \\
-4 & \frac{6}{23}
\end{bmatrix}
=
\begin{bmatrix}
-0.9583 & 0.3125 \\
19.1667 & -1.2500
\end{bmatrix} \\tag{ec37-12}
\end{align*}
$$

Multiplicando `$\mathbf{y}_1 = \mathbf{y}_0 \mathbf{B}^{-1}$`:

$$
\begin{align*}
\mathbf{y}_1 =
\begin{bmatrix}
460 & 60
\end{bmatrix}
\begin{bmatrix}
-0.9583 & 0.3125 \\
19.1667 & -1.2500
\end{bmatrix}
=
\begin{bmatrix}
709.17 & 68.75
\end{bmatrix} \\tag{ec37-13}
\end{align*}
$$

### Solución Punto 7 (Verdadero/Falso/Incierto)

**Falso.** En el modelo BBK, igualar las tasas de acumulación `($g_1 = g_2 = g^*$)` garantiza únicamente el equilibrio físico de las proporciones de crecimiento, pero **no** garantiza la igualdad de las tasas de ganancia `($r_1 = r_2$)`. Para alcanzar el equilibrio completo de rentabilidad se requiere además que la estructura inicial de producciones posea las buenas proporciones homotéticas, `$\mathbf{y}^*$` vector propio a izquierda de `$\mathbf{B}$`.

> **Siguiente paso:** Has finalizado todo el material teórico y práctico del curso **Economía Clásica (1503720)**. Repasa las tablas de síntesis comparativa y verifica tus resultados con los ejemplos numéricos de Bolaños antes de tus evaluaciones.
