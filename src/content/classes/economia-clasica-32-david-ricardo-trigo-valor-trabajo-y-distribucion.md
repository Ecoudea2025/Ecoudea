---
title: "Clase 05: David Ricardo, Trigo-Trigo, Valor-Trabajo y Distribución"
course: "economia-clasica"
order: 32
classType: "clase"
description: "Teoría ricardiana de los precios: modelo del cereal con renta diferencial, valor-trabajo, composiciones de capital y relación inversa w-r."
bloom: "entender, aplicar, analizar, evaluar"
prerequisites: "economia-clasica-4"
math: true
unit: "Módulo II: Formalización Matricial y Dinámica Clásica"
---

# David Ricardo, Modelo Trigo-Trigo, Valor-Trabajo y Distribución

## Motivación y Puente Conceptual

> **Conexión previa:** En la **Clase 4** vimos que Adam Smith quedó atrapado en un razonamiento circular al intentar explicar los precios sumando salarios, beneficios y rentas. **David Ricardo** inicia su obra criticando esa circularidad y buscando la causa objetiva del valor en las condiciones técnicas de producción (Ricardo, 1959; Bolaños, 2012).

Ricardo rechaza dos explicaciones: la teoría aditiva de Smith (donde el solo pago de utilidades alteraría los precios) y la idea embrionaria de que oferta y demanda fijan el precio natural. Para Ricardo, la demanda solo determina las cantidades producidas en equilibrio, mientras que el **costo o dificultad de producción** regula los precios naturales. Para romper la circularidad heredada de Smith, Ricardo explora sucesivamente dos caminos analíticos rigurosos: primero intenta medir la dificultad de producción en términos puramente físicos mediante el modelo trigo-trigo con renta diferencial, y luego intenta medirla en cantidades de trabajo incorporado directo e indirecto, descubriendo finalmente el papel decisivo de las distintas composiciones de capital.

## Primera Vía: El Modelo Trigo-Trigo y la Renta Diferencial

En su *Ensayo* de 1815, Ricardo construye una economía bisectorial de trigo (bien 1, básico y salarial) y hierro (bien 2, no básico). La propiedad clave es que el trigo es una **mercancía homotética**: su capital adelantado (semillas y subsistencias) y su producto están compuestos físicamente por el mismo bien (trigo) (Bolaños, 2012).

### Sistema Sin Renta de la Tierra

Cuando solo se cultivan las tierras más fértiles, el sistema físico y de precios —con el trigo como numerario, `$p_1 = 1, p_2 = p_{21}$`,  es:

$$
\begin{align*}
b_{11}(1 + r) &= 1 \\
(b_{21} + b_{22} p_{21})(1 + r) &= p_{21} \\tag{ec32-1}
\end{align*}
$$

El **grado de dificultad de producción física** del trigo es `$d_1 = y_{11}^+ / y_1 = b_{11}$`, un número puro independiente de los precios. Despejando la primera ecuación, la tasa de ganancia `$r$` se determina directamente como una razón física de excedente sobre capital en el sector agrícola, y luego determina `$p_{21}$`:

$$
\begin{align*}
r = \frac{1 - b_{11}}{b_{11}} = \frac{1 - d_1}{d_1}, \qquad p_{21} = \frac{b_{21}}{b_{11} - b_{22}} \\tag{ec32-2}
\end{align*}
$$

### Aparición de la Renta Diferencial

Al crecer la población, la sociedad debe cultivar tierras peores con mayor coeficiente de dificultad `$\bar{b}_{11} > b_{11}$`. Como los precios deben cubrir los costos del productor marginal (tierras peores, que no pagan renta), el sistema ahora es:

$$
\begin{align*}
b_{11}(1 + r) + z_{11} &= 1 \\
\bar{b}_{11}(1 + r) &= 1 \\
(b_{21} + b_{22} p_{21})(1 + r) &= p_{21} \\tag{ec32-3}
\end{align*}
$$

Resolviendo secuencialmente desde la segunda ecuación obtenemos la tasa de ganancia `$r'$`, el precio relativo `$p_{21}'$` y la **renta diferencial** `$z_{11}$` de las mejores tierras:

$$
\begin{align*}
r' = \frac{1 - \bar{b}_{11}}{\bar{b}_{11}}, \qquad p_{21}' = \frac{b_{21}}{\bar{b}_{11} - b_{22}}, \qquad z_{11} = 1 - \frac{b_{11}}{\bar{b}_{11}} \\tag{ec32-4}
\end{align*}
$$

> **Intuición económica:** Al deteriorarse las condiciones agrícolas `($\uparrow \bar{b}_{11}$)`, cae la tasa de ganancia `$r'$` y sube la renta `$z_{11}$` de los terratenientes. Sin embargo, este modelo depende de la existencia inverosímil de una mercancía simple homotética como el trigo, por lo que Ricardo lo abandona como teoría general.

## Segunda Vía: Teoría del Valor-Trabajo Pura

En sus *Principios*, Ricardo intenta demostrar que el valor relativo de cambio depende exclusivamente de la **cantidad de trabajo incorporada** directa e indirectamente en cada bien (ricardo1959). Consideremos un sistema de dos sectores con un único insumo material (hierro, bien 2) y trabajo homogéneo `($l_1, l_2$)`:

$$
\begin{align*}
(a_{12} p_2 + l_1 w)(1 + r) &= p_1 \\
(a_{22} p_2 + l_2 w)(1 + r) &= p_2 \\tag{ec32-5}
\end{align*}
$$

Definimos la **composición de capital** del sector `$i$` como la razón entre el valor de los medios de producción y los salarios pagados:

$$
\begin{align*}
q_1 = \frac{a_{12} p_2}{l_1 w}, \qquad q_2 = \frac{a_{22} p_2}{l_2 w} \\tag{ec32-6}
\end{align*}
$$

Sustituyendo `$a_{i2}p_2 = q_i l_i w$` en (5) y tomando el cociente `$p_{21} = p_2 / p_1$`:

$$
\begin{align*}
p_{21} = \frac{(q_2 + 1)(1 + r) l_2 w}{(q_1 + 1)(1 + r) l_1 w} \\tag{ec32-7}
\end{align*}
$$

Si todas las industrias tienen **composiciones de capital iguales** `($q_1 = q_2$)`, el factor `$(q_i + 1)(1+r)w$` se cancela exactamente y obtenemos:

$$
\begin{align*}
q_1 = q_2 \implies p_{21} = \frac{l_2}{l_1} \\tag{ec32-8}
\end{align*}
$$

En este caso particular, aun cuando `$r > 0$` y exista capital físico, los cambios en la distribución entre salarios y ganancias no alteran en absoluto los precios relativos.

## La Teoría del Valor-Trabajo Modificada y la Relación `$w-r$`

En las secciones IV y V del Capítulo I de *Principios*, Ricardo reconoce el caso realista: las industrias tienen **composiciones de capital diferentes** `($q_1 \neq q_2$)`, distintas durabilidades de capital fijo y distintos tiempos de rotación. Resolviendo el sistema (5) con `$p_1 = 1$` para despejar `$p_{21}$` en función de `$r$`, obtenemos la forma clave de la **teoría del valor-trabajo modificada** (Bolaños, 2012):

$$
\begin{align*}
p_{21} = \frac{l_2}{l_1 + \gamma(1 + r)}, \qquad \text{donde} \quad \gamma = a_{12} l_2 - a_{22} l_1 \\tag{ec32-9}
\end{align*}
$$

El parámetro `$\gamma$` mide la diferencia de composiciones de capital entre el sector 1 y el sector 2 —ya que `$\gamma > 0 \iff \frac{a_{12}}{l_1} > \frac{a_{22}}{l_2}$`, . Esta ecuación demuestra dos resultados fundamentales de Ricardo:

### 1. Relación Inversa entre Salario y Tasa de Ganancia `($w - r$)`

A partir de (5) con `$p_1 = 1$`,`$(a_{12}p_{21} + l_1 w_{l1})(1+r) = 1$` y `$(a_{22}p_{21} + l_2 w_{l1})(1+r) = p_{21}$`, si `$r$` aumenta: si `$p_{21}$` sube o queda constante, `$w_{l1}$` debe caer para satisfacer la primera ecuación; si `$p_{21}$` cae, `$w_{l1}$` también debe caer para satisfacer la segunda ecuación —pues `$a_{22}p_{21} < p_{21}$`,  (spaventa1984). Siempre existe un antagonismo distributivo: `$+\Delta w \implies -\Delta r$`.

En el largo plazo, Ricardo conecta esta ley con el **estado estacionario**: la acumulación exige cultivar tierras menos fértiles, lo que encarece los alimentos, eleva el salario nominal natural `$w$`, comprime `$r$` y termina frenando la inversión capitalista.

### 2. Efecto Asimétrico de la Distribución sobre los Precios

Contra la tesis de Smith de que un alza salarial sube todos los precios, la ecuación (9) demuestra que al subir `$w$` —y bajar `$r$`, el movimiento del precio relativo `$p_{21}$` depende del signo de `$\gamma$`:

| Régimen de Composición de Capital | Signo de `$\gamma$` | Si `$+\Delta w \implies -\Delta r$` | Si `$-\Delta w \implies +\Delta r$` | Mecanismo Económico |
| :--- | :--- | :--- | :--- | :--- |
| **Baja en sector 2** `($a_{12}/l_1 > a_{22}/l_2$)` | `$\gamma > 0$` | `$+\Delta p_{21}$` (sube) | `$-\Delta p_{21}$` (baja) | Efecto salario domina al efecto ganancia |
| **Composiciones iguales** `($a_{12}/l_1 = a_{22}/l_2$)` | `$\gamma = 0$` | `$p_{21}$` constante `($l_2/l_1$)` | `$p_{21}$` constante `($l_2/l_1$)` | Efecto salario y efecto ganancia se neutralizan |
| **Alta en sector 2** `($a_{12}/l_1 < a_{22}/l_2$)` | `$\gamma < 0$` | `$-\Delta p_{21}$` (baja) | `$+\Delta p_{21}$` (sube) | Efecto ganancia domina al efecto salario |

> **Error común:** Creer que Ricardo sostuvo una teoría del valor-trabajo "pura" de validez universal. En realidad, Ricardo demostró analíticamente que con `$q_1 \neq q_2$` la teoría del valor-trabajo falla lógicamente (la retuvo solo como aproximación empírica del 93%-94%), abriendo el problema de la determinación simultánea y la búsqueda de una **unidad invariable de medida** producida con una composición de capital equilibrada o promedio.

> **Advertencia metodológica:** En la teoría del valor-trabajo modificada, `$p_{21}$` depende de `$r$`, pero `$r$` depende a su vez de los precios. Ricardo no logró cerrar esta simultaneidad de forma general, tarea que resolvería Piero Sraffa en 1960 recuperando la intuición física del *Ensayo* mediante la mercancía compuesta patrón.

### Resolución del Sistema Ricardiano en Python (`numpy`)

```python
import numpy as np

# Sistema Bp(1 + r) = p => autovalor dominante de B da 1/(1 + r)
B = np.array([[0.60, 0.00],
              [1.20, 0.20]])

vals, vecs = np.linalg.eig(B)
idx = np.argmax(np.real(vals))
lambda_max = np.real(vals[idx])
r_eq = (1.0 / lambda_max) - 1.0

# Precios relativos normalizados con p_trigo = 1
p_vec = np.real(vecs[:, idx])
p_rel = p_vec / p_vec[0]
print(f"Tasa de ganancia ricardiana r = {r_eq*100:.2f}%")
print("Precios relativos [p_trigo, p_hierro]:", np.round(p_rel, 4))
```

## Mini-glosario

- **Mercancía homotética:** Bien cuyo capital físico invertido y cuyo producto final tienen exactamente la misma composición física.
- **Renta diferencial:** Ingreso percibido por los propietarios de tierras más fértiles debido a que el precio agrícola lo fija el costo en las tierras marginales peores.
- **Composición de capital `($q_i$)`:** Proporción entre el valor de los medios de producción materiales y los salarios pagados en un sector.
- **Teoría del valor-trabajo modificada:** Formulación general ricardiana donde los precios relativos dependen tanto del trabajo incorporado como de la tasa de ganancia cuando las composiciones de capital difieren.
- **Composición de capital equilibrada:** Estructura promedio de capital bajo la cual el precio de una mercancía permanece invariante frente a cambios distributivos.

> **Siguiente paso:** En la **Clase 6** daremos el salto hacia la economía clásica moderna con **Piero Sraffa**: resolveremos simultáneamente el sistema matricial `$\mathbf{A}\mathbf{p}(1+r) + \mathbf{l}w^E = \mathbf{p}$` y construiremos paso a paso la **Mercancía Compuesta Patrón (MCP)** mediante vectores propios.
