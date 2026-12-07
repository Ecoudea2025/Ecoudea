---
title: "Práctica 01: Matrices Productivas, Trabajo y Teoría Ricardiana"
course: "economia-clasica"
order: 36
classType: "practica"
math: true
description: "Ejercicios resueltos paso a paso sobre matrices A, B, inversa de Leontief, homogenización laboral, Smith y Ricardo."
bloom: "aplicar, analizar, evaluar"
prerequisites: "economia-clasica-1, economia-clasica-2, economia-clasica-3, economia-clasica-4, economia-clasica-5"
unit: "Módulo II: Prácticas Matriciales"
---

# Práctica 01: Matrices Productivas, Trabajo y Teoría Ricardiana

En esta práctica entrenarás la formulación matricial del sistema productivo clásico, el cálculo de viabilidad e inversa de Leontief, la homogenización salarial del trabajo y la resolución de modelos de precios en Adam Smith y David Ricardo.

## Problemas Propuestos

### Bloque A: Sistema de Producción y Despliegue Matricial

> **Consejo de parcial:** En los exámenes de Economía Clásica, verifica siempre si la tabla física incluye las subsistencias dentro de los insumos o si entrega el vector `$\mathbf{s}$` por separado. De ello depende si calculas directamente `$\mathbf{B}$` o si debes construir `$\mathbf{B} = \mathbf{A} + \mathbf{l}\mathbf{s}$`.

1. **(Ejemplo resuelto guiado)** Una economía bisectorial produce maíz, bien 1, y acero, bien 2, bajo las siguientes condiciones:
   - `$200$` maíz `$\oplus$` `$20$` acero `$\oplus$` `$40$` trabajo `$\to$` `$500$` maíz
   - `$80$` maíz `$\oplus$` `$10$` acero `$\oplus$` `$20$` trabajo `$\to$` `$50$` acero
   La canasta de subsistencia normal por unidad de trabajo es `$\mathbf{s} = [2 \text{ maíz}, \; 0 \text{ acero}]$`. Calcule `$\mathbf{A}$`, `$\mathbf{l}$`, `$\mathbf{l}\mathbf{s}$`, `$\mathbf{B}$`, el excedente `$\mathbf{E}$`, verifique la condición de viabilidad de Perron-Frobenius y halle la inversa de Leontief `$[\mathbf{I}-\mathbf{B}]^{-1}$`.

2. **(Ejercicio guiado)** En una economía con dos sectores, el sector agrícola emplea `$\eta_1 = 60.000$` obreros con salario real `$\mathbf{s}_1 = [8 \text{ trigo}, \; 0 \text{ hierro}]$`, y el sector industrial emplea `$\eta_2 = 15.000$` obreros con `$\mathbf{s}_2 = [24 \text{ trigo}, \; 0 \text{ hierro}]$`. Si la jornada social exógena se fija en `$L = 105.000$` unidades de trabajo homogéneo, determine `$L_1$` y `$L_2$` mediante la reducción a trabajo asalariado general. *, Pista: calcule primero la razón `$w_2/w_1$` usando las canastas físicas.*

3. **(Problema independiente)** Considere la matriz sociotécnica `$\mathbf{B} = \begin{bmatrix} 0.4 & 0.2 \\ 0.5 & 0.5 \end{bmatrix}$`.
   - a) Si se desea obtener un excedente social neto `$\mathbf{E} = [100, \; 50]$`, calcule el vector de producciones brutas `$\mathbf{y}$` requerido.
   - b) Plantee el sistema de precios bajo la forma ricardiana `$\mathbf{B}\mathbf{p}(1+r) = \mathbf{p}$` tomando el bien 1 como numerario y halle `$p_{21}$` y `$r$` de equilibrio.

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-p1-descomposicion-light.svg" alt="Descomposición física de maíz y acero en insumos, subsistencias y excedente." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-p1-descomposicion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición porcentual del producto total de maíz y acero en medios de producción, subsistencias y excedente.</figcaption>
</figure>

### Bloque B: Smith, Ricardo y Verdadero/Falso/Incierto

> **Consejo de parcial:** En preguntas de Verdadero, Falso o Incierto, una afirmación parcialmente cierta es **Falsa** si omite la condición restrictiva clave, como la igualdad en las composiciones de capital.

4. **Verdadero, Falso o Incierto (justifique analíticamente):**
   - a) *"En la teoría de los componentes de Adam Smith, el precio natural queda completamente determinado sin circularidad una vez se conocen las tasas naturales de salario, beneficio y renta."*
   - b) *"Según David Ricardo, un aumento de la tasa de salario provoca siempre un incremento uniforme en los precios relativos de todas las mercancías."*
   - c) *"En el modelo trigo-trigo con dos calidades de tierra, la renta diferencial es percibida por las tierras peores y hace aumentar la tasa de ganancia de la economía."*

5. **(Problema analítico ricardiano)** En el modelo del *Ensayo* de Ricardo, el trigo se cultiva en tierras fértiles con `$b_{11} = 0.60$` y en tierras marginales con `$\bar{b}_{11} = 0.80$`. El sector hierro tiene coeficientes `$b_{21} = 1.20$` y `$b_{22} = 0.20$`. Calcule la tasa de ganancia de equilibrio `$r'$`, el precio relativo del hierro `$p_{21}'$` y la renta diferencial `$z_{11}$`.

### Bloque C: Ejercicios Reto de Entrenamiento Adicional

> **Consejo de parcial:** Para los ejercicios de estática comparativa ricardiana, calcula siempre primero el signo de `$\gamma = a_{12} l_2 - a_{22} l_1$` antes de concluir si el precio relativo sube o baja ante un cambio distributivo.

6. **(Reto de composición de capital)** En un sistema bisectorial sin capital circulante en el sector 1, los coeficientes son `$a_{12} = 0.25$`, `$l_1 = 0.50$`, `$a_{22} = 0.20$` y `$l_2 = 0.80$`. Calcule `$\gamma$`, determine cuál sector tiene mayor composición de capital y prediga el efecto sobre `$p_{21}$` cuando la tasa de ganancia `$r$` aumenta de `$(10\%)$` a `$(20\%)$` con salario `$w$` decreciente.

7. **(Reto de trabajo comandado vs. incorporado)** En la sociedad civilizada de Adam Smith, la producción de una unidad de paño incorpora `$L_1 = 4$` unidades de trabajo directo y no usa medios de producción materiales. Si la tasa natural de ganancia es `$r = 0.25$`, determine cuántas unidades de trabajo comanda una unidad de paño en equilibrio `($P_{1l}$)` y verifique la brecha respecto al trabajo incorporado.

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-p1-wr-gamma-light.svg" alt="Frontera w_l1 - r convexa para gamma = +0.10 frente al caso lineal gamma = 0." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-p1-wr-gamma-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: frontera salario-beneficio convexa (γ = +0.10 > 0) comparada con la recta de composiciones iguales (γ = 0).</figcaption>
</figure>

## Solucionario y Guía Analítica Paso a Paso

### Solución Punto 1 (Despliegue Matricial Completo)

Dividiendo la primera fila entre `$y_1 = 500$` y la segunda entre `$y_2 = 50$` obtenemos `$\mathbf{A}$` y `$\mathbf{l}$`:

$$
\begin{align*}
\mathbf{A} &=
\begin{bmatrix}
\frac{200}{500} & \frac{20}{500} \\
\frac{80}{50} & \frac{10}{50}
\end{bmatrix}
=
\begin{bmatrix}
0.40 & 0.04 \\
1.60 & 0.20
\end{bmatrix},
\qquad
\mathbf{l} =
\begin{bmatrix}
\frac{40}{500} \\
\frac{20}{50}
\end{bmatrix}
=
\begin{bmatrix}
0.08 \\
0.40
\end{bmatrix} \\tag{ec36-1}
\end{align*}
$$

Calculamos la matriz de subsistencias `$\mathbf{l}\mathbf{s}$` y la matriz sociotécnica `$\mathbf{B} = \mathbf{A} + \mathbf{l}\mathbf{s}$`:

$$
\begin{align*}
\mathbf{l}\mathbf{s} &=
\begin{bmatrix}
0.08 \\
0.40
\end{bmatrix}
\begin{bmatrix}
2 & 0
\end{bmatrix}
=
\begin{bmatrix}
0.16 & 0 \\
0.80 & 0
\end{bmatrix},
\qquad
\mathbf{B} =
\begin{bmatrix}
0.56 & 0.04 \\
2.40 & 0.20
\end{bmatrix} \\tag{ec36-2}
\end{align*}
$$

El excedente físico `$\mathbf{E} = \mathbf{y}[\mathbf{I}-\mathbf{B}]$` con `$\mathbf{y} = [500 \;\; 50]$` es:

$$
\begin{align*}
\mathbf{E} =
\begin{bmatrix}
500 & 50
\end{bmatrix}
\begin{bmatrix}
0.44 & -0.04 \\
-2.40 & 0.80
\end{bmatrix}
=
\begin{bmatrix}
220 - 120 & -20 + 40
\end{bmatrix}
=
\begin{bmatrix}
100 \text{ maíz} & 20 \text{ acero}
\end{bmatrix} \\tag{ec36-3}
\end{align*}
$$

Verificamos viabilidad mediante el determinante de `$(\mathbf{I}-\mathbf{B})$` y su inversa:

$$
\begin{align*}
\det(\mathbf{I}-\mathbf{B}) &= (0.44)(0.80) - (-0.04)(-2.40) = 0.352 - 0.096 = 0.256 > 0 \\
[\mathbf{I}-\mathbf{B}]^{-1} &= \frac{1}{0.256}
\begin{bmatrix}
0.80 & 0.04 \\
2.40 & 0.44
\end{bmatrix}
=
\begin{bmatrix}
3.1250 & 0.1563 \\
9.3750 & 1.7188
\end{bmatrix} \ge \mathbf{0} \\tag{ec36-4}
\end{align*}
$$

> **Errores frecuentes:** Multiplicar `$\mathbf{s}\mathbf{l}$`, lo cual produce un escalar, en lugar del producto externo `$\mathbf{l}\mathbf{s}$`, que genera una matriz de dimensión `$n\times n$`. Verifica siempre que `$(n\times 1)(1\times n) = n\times n$`.

### Solución Punto 2 (Homogenización del Trabajo)

Como ambas canastas solo contienen trigo, la razón salarial es `$w_2 / w_1 = 24 / 8 = 3$`. Aplicando la fórmula de trabajo asalariado general, donde `$w_1/w_1 = 1$` y `$w_2/w_1 = 3$`:

$$
\begin{align*}
L_1 &= \frac{60.000(1)}{60.000(1) + 15.000(3)} (105.000) = \frac{60.000}{105.000}(105.000) = 60.000 \\
L_2 &= \frac{15.000(3)}{60.000(1) + 15.000(3)} (105.000) = \frac{45.000}{105.000}(105.000) = 45.000 \\tag{ec36-5}
\end{align*}
$$

El sector agrícola concentra `$4/7$` de la masa salarial total y el industrial `$3/7$`.

### Solución Punto 3 (Inversa de Leontief y Precios Ricardianos)

**a)** Calculamos la matriz `$(\mathbf{I}-\mathbf{B})$`, cuyo determinante es `$(0.6)(0.5) - (-0.2)(-0.5) = 0.30 - 0.10 = 0.20 > 0$`:

$$
\begin{align*}
\mathbf{I}-\mathbf{B} &=
\begin{bmatrix}
0.6 & -0.2 \\
-0.5 & 0.5
\end{bmatrix},
\qquad
[\mathbf{I}-\mathbf{B}]^{-1} = \frac{1}{0.20}
\begin{bmatrix}
0.5 & 0.2 \\
0.5 & 0.6
\end{bmatrix}
=
\begin{bmatrix}
2.5 & 1.0 \\
2.5 & 3.0
\end{bmatrix} \\
\mathbf{y} &= \mathbf{E}[\mathbf{I}-\mathbf{B}]^{-1} =
\begin{bmatrix}
100 & 50
\end{bmatrix}
\begin{bmatrix}
2.5 & 1.0 \\
2.5 & 3.0
\end{bmatrix}
=
\begin{bmatrix}
375 & 250
\end{bmatrix} \\tag{ec36-6}
\end{align*}
$$

**b)** Con `$p_1 = 1$` y `$p_2 = p_{21}$`, el sistema `$\mathbf{B}\mathbf{p}(1+r) = \mathbf{p}$` es:

$$
\begin{align*}
(0.4 + 0.2 p_{21})(1 + r) &= 1 \\
(0.5 + 0.5 p_{21})(1 + r) &= p_{21} \\tag{ec36-7}
\end{align*}
$$

Despejando `$\lambda = \frac{1}{1+r}$`, planteamos la ecuación característica `$\det(\mathbf{B} - \lambda \mathbf{I}) = 0$`:

$$
\begin{align*}
(0.4 - \lambda)(0.5 - \lambda) - 0.10 = \lambda^2 - 0.9\lambda + 0.10 = 0 \implies \lambda^* = \frac{0.9 + \sqrt{0.81 - 0.40}}{2} = 0.7702 \\tag{ec36-8}
\end{align*}
$$

Por lo tanto, `$r = \frac{1}{\lambda^*} - 1 = \frac{1}{0.7702} - 1 = 0.2984$`, equivalente a `$29.84\%$`, y al sustituir en la primera ecuación de (7) resulta `$p_{21} = \frac{0.7702 - 0.4}{0.2} = 1.851$`.

### Solución Punto 4 (V/F/I)

- **a) Falso.** Smith incurre en circularidad lógica: en la teoría de los componentes `$P_{il} = L_i(1+r)$`, `$r$` determina el precio, pero para medir `$r = (P_{il}-L_i)/L_i$` desde el excedente se requiere conocer previamente `$P_{il}$`.
- **b) Falso.** Ricardo refuta a Smith demostrando que un alza salarial reduce `$r$` y mueve los precios en direcciones opuestas según el signo de `$\gamma = a_{12}l_2 - a_{22}l_1$`: suben los bienes intensivos en trabajo, bajan los intensivos en capital físico y solo quedan constantes si `$\gamma = 0$`.
- **c) Falso.** La renta diferencial `$(z_{11} > 0)$` es percibida por las tierras **mejores**, ya que las peores pagan renta nula, y la entrada de tierras menos fértiles **reduce** la tasa de ganancia `$r'$`.

### Solución Punto 5 (Modelo Trigo-Trigo)

Aplicando directamente las ecuaciones de equilibrio sobre la tierra marginal `($\bar{b}_{11} = 0.80$)`:

$$
\begin{align*}
r' &= \frac{1 - \bar{b}_{11}}{\bar{b}_{11}} = \frac{1 - 0.80}{0.80} = 0.25 \; (25\%) \\
p_{21}' &= \frac{b_{21}}{\bar{b}_{11} - b_{22}} = \frac{1.20}{0.80 - 0.20} = 2.00 \\
z_{11} &= 1 - \frac{b_{11}}{\bar{b}_{11}} = 1 - \frac{0.60}{0.80} = 0.25 \text{ unidades de trigo por unidad producida} \\tag{ec36-9}
\end{align*}
$$

### Solución Punto 6 (Reto de Composición de Capital)

Calculamos `$\gamma = a_{12}l_2 - a_{22}l_1 = (0.25)(0.80) - (0.20)(0.50) = 0.20 - 0.10 = 0.10 > 0$`. Dado que `$\frac{a_{12}}{l_1} = 0.50 > \frac{a_{22}}{l_2} = 0.25$`, el sector 1 tiene mayor composición de capital y el sector 2 tiene menor composición de capital. Evaluamos `$p_{21} = \frac{l_2}{l_1 + \gamma(1+r)}$`:

$$
\begin{align*}
p_{21}(r=0.10) &= \frac{0.80}{0.50 + 0.10(1.10)} = \frac{0.80}{0.61} = 1.3115 \\
p_{21}(r=0.20) &= \frac{0.80}{0.50 + 0.10(1.20)} = \frac{0.80}{0.62} = 1.2903 \\tag{ec36-10}
\end{align*}
$$

Al subir `$r$` y bajar `$w$`, el precio relativo `$p_{21}$` **disminuye** porque en el sector 2 predomina el efecto salario sobre el efecto ganancia.

### Solución Punto 7 (Reto de Trabajo Comandado)

En la ecuación de la sociedad civilizada smithiana sin medios de producción materiales, el precio real en trabajo comandado es:

$$
\begin{align*}
P_{1l} = L_1(1 + r) = 4(1 + 0.25) = 5 \text{ unidades de trabajo comandado} \\tag{ec36-11}
\end{align*}
$$

La unidad de paño incorpora `$(4)$` horas de trabajo, pero comanda `$(5)$` horas en el mercado; la diferencia de `$(1)$` unidad representa la ganancia apropiada por el capitalista.

> **Siguiente paso:** Continúa con la **Práctica 2** para consolidar el dominio de Sraffa, la construcción de la Mercancía Compuesta Patrón, las iteraciones de Boggio y los sistemas de Torrens y BBK.
