---
title: "Clase 02: Estructura Productiva, Matrices A y B e Inversa de Leontief"
course: "economia-clasica"
order: 29
classType: "clase"
description: "Formalización matricial del sistema productivo clásico: matriz técnica A, matriz sociotécnica B, excedente social e inversa de Leontief."
bloom: "entender, aplicar, analizar"
prerequisites: "economia-clasica-1"
math: true
unit: "Módulo II: Formalización Matricial y Dinámica Clásica"
---

# Estructura Productiva, Matrices A y B e Inversa de Leontief

## Motivación y Puente Conceptual

> **Conexión previa:** En la **Clase 1** establecimos que el enfoque clásico parte de la esfera de la producción para explicar los precios y la distribución. Ahora traducimos esa visión circular de la economía a su lenguaje matemático exacto: el álgebra de matrices de insumo-producto (Pasinetti, 1983; Bolaños, 2012).

En una economía moderna, ninguna industria es autosuficiente: producir trigo requiere semillas de trigo y arados de hierro; producir hierro requiere carbón, maquinaria de hierro y alimentos para los trabajadores. La producción es un **proceso circular** en el cual las mercancías aparecen simultáneamente como punto de partida (insumos) y como resultado (productos). Antes de introducir precios, dinero o mercados, la teoría clásica demuestra que es posible evaluar en términos puramente físicos si una economía es capaz de reponer exactamente lo que consume y generar además un **excedente social** o sobreproducto. Esta base material constituye el cimiento objetivo sobre el cual se edificarán las teorías del valor y de la distribución.

## Definición de Variables y Supuestos

Adoptamos las **diez hipótesis básicas** del sistema de producción simplificado de (Bolaños, 2012):

1. El sistema de producción existe y sus condiciones técnicas son datos conocidos.
2. **Hipótesis de nomenclatura:** Los `$n$` sectores productivos se identifican unívocamente por los `$n$` bienes que producen.
3. Cada mercancía se produce mediante un único método dominante de producción.
4. **Coeficientes técnicos constantes:** Las proporciones de insumos son fijas y existen rendimientos constantes a escala.
5. Producción simple: cada industria produce una sola mercancía (sin producción conjunta).
6. Capital circulante puro: todos los medios de producción se consumen íntegramente en un período (sin capital fijo).
7. Existe un excedente social positivo en el sistema y es conocido.
8. Duración uniforme del período de producción en todas las ramas.
9. Ausencia inicial de recursos naturales escasos (tierra con renta nula).
10. Trabajo homogéneo: los trabajos concretos han sido reducidos a trabajo asalariado general.

Definimos las variables físicas del sistema con `$i, j \in \{1, 2, \dots, n\}$`:

- `$y_i > 0$`: cantidad física total producida del bien `$i$` (producto bruto sectorial).
- `$y_{ij} \ge 0$`: cantidad física del bien `$j$` empleada como medio de producción estricto en el sector `$i$`.
- `$L_i > 0$`: cantidad de trabajo homogéneo empleado en la producción del bien `$i$`.
- `$s_j \ge 0$`: cantidad del bien `$j$` en la canasta de subsistencia normal por unidad de trabajo; el vector fila es `$\mathbf{s} = [s_1, s_2, \dots, s_n]$`.
- `$y_{ij}^+ = y_{ij} + L_i s_j$`: consumo productivo total del bien `$j$` en el sector `$i$` (insumos estrictos más subsistencias laborales).

## Despliegue Matricial Paso a Paso

### Paso 1: Sistema Físico y Coeficientes Técnicos : `$\mathbf{A}$` y `$\mathbf{l}$`

El sistema productivo de `$n$` bienes con trabajo explícito se representa mediante las `$n$` relaciones técnicas:

$$
\begin{align*}
y_{11} \oplus y_{12} \oplus \dots \oplus y_{1n} \oplus L_1 &\to y_1 \\
y_{21} \oplus y_{22} \oplus \dots \oplus y_{2n} \oplus L_2 &\to y_2 \\
&\vdots \\
y_{n1} \oplus y_{n2} \oplus \dots \oplus y_{nn} \oplus L_n &\to y_n \\tag{ec29-1}
\end{align*}
$$

Dividiendo cada fila `$i$` entre su producción bruta `$y_i$`, obtenemos los coeficientes unitarios que son invariantes ante cambios de escala:

$$
\begin{align*}
a_{ij} = \frac{y_{ij}}{y_i}, \qquad l_i = \frac{L_i}{y_i} \qquad \forall i, j = 1, 2, \dots, n \\tag{ec29-2}
\end{align*}
$$

Agrupando estos coeficientes construimos la **matriz técnica** `$\mathbf{A} \in \mathbb{R}^{n \times n}$` y el **vector columna de coeficientes de trabajo directo** `$\mathbf{l} \in \mathbb{R}^{n \times 1}$`:

$$
\begin{align*}
\mathbf{A} =
\begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{n1} & a_{n2} & \cdots & a_{nn}
\end{bmatrix},
\qquad
\mathbf{l} =
\begin{bmatrix}
l_1 \\
l_2 \\
\vdots \\
l_n
\end{bmatrix} \\tag{ec29-3}
\end{align*}
$$

Cada fila `$i$` de `$\mathbf{A}$` junto con `$l_i$` describe completamente la receta técnica para fabricar `$(1)$` unidad del bien `$i$`. Así, la estructura productiva unitaria se sintetiza como `$[\mathbf{A} \;\; \mathbf{l}] \to \mathbf{I}$`.

### Paso 2: Matriz de Subsistencias `($\mathbf{l}\mathbf{s}$)` y Matriz Sociotécnica `($\mathbf{B}$)`

Cuando incorporamos las subsistencias de los trabajadores dentro del consumo productivo `($y_{ij}^+ = y_{ij} + L_i s_j$)`, definimos el **coeficiente técnico de insumos y subsistencias** `$b_{ij}$`:

$$
\begin{align*}
b_{ij} = \frac{y_{ij}^+}{y_i} = \frac{y_{ij} + L_i s_j}{y_i} = a_{ij} + l_i s_j \\tag{ec29-4}
\end{align*}
$$

En notación matricial, el producto externo entre el vector columna `$\mathbf{l}$`, de dimensión `$n \times 1$`,  y el vector fila `$\mathbf{s}$`,de dimensión `$1 \times n$`,  genera la matriz `$\mathbf{l}\mathbf{s} \in \mathbb{R}^{n \times n}$` de coeficientes de subsistencias:

$$
\begin{align*}
\mathbf{B} = \mathbf{A} + \mathbf{l}\mathbf{s} =
\begin{bmatrix}
a_{11} & \cdots & a_{1n} \\
\vdots & \ddots & \vdots \\
a_{n1} & \cdots & a_{nn}
\end{bmatrix}
+
\begin{bmatrix}
l_1 \\
\vdots \\
l_n
\end{bmatrix}
\begin{bmatrix}
s_1 & \cdots & s_n
\end{bmatrix}
=
\begin{bmatrix}
a_{11} + l_1 s_1 & \cdots & a_{1n} + l_1 s_n \\
\vdots & \ddots & \vdots \\
a_{n1} + l_n s_1 & \cdots & a_{nn} + l_n s_n
\end{bmatrix} \\tag{ec29-5}
\end{align*}
$$

A `$\mathbf{B}$` se le denomina **matriz sociotécnica** porque fusiona una realidad estrictamente tecnológica `($\mathbf{A}$)` con una realidad histórica e institucional: la canasta de subsistencia normal `($\mathbf{s}$)` de la clase trabajadora (Bolaños, 2012).

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-flujo-matrices-light.svg" alt="Descomposición física del producto en insumos, subsistencias y excedente junto a la condición de viabilidad de Perron-Frobenius." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-flujo-matrices-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición física del producto bruto en trigo y hierro (izquierda) y esquema de viabilidad de Perron–Frobenius para B = A + ls (derecha).</figcaption>
</figure>

### Paso 3: Aplicación Numérica Completa (Ejemplo 2 de Cartelier-Bolaños)

Consideremos la economía bisectorial de trigo (bien 1, en quintales) y hierro (bien 2, en toneladas) tomada de Cartelier (1981) y Bolaños (2012):

$$
\begin{align*}
3.587.500 \text{ trigo} \oplus 1.500.000 \text{ hierro} \oplus 100.000 \text{ trabajo} &\to 10.250.000 \text{ trigo} \\
3.895.000 \text{ trigo} \oplus 0 \text{ hierro} \oplus 40.000 \text{ trabajo} &\to 3.000.000 \text{ hierro} \\tag{ec29-6}
\end{align*}
$$

La canasta de subsistencia por unidad de trabajo es `$\mathbf{s} = [5.125 \;\; 0]$`, es decir, `$5\frac{1}{8}$` quintales de trigo y `$0$` toneladas de hierro. Calculamos los coeficientes dividiendo la fila 1 entre `$y_1 = 10.250.000$` y la fila 2 entre `$y_2 = 3.000.000$`:

$$
\begin{align*}
\mathbf{A} &=
\begin{bmatrix}
\frac{3.587.500}{10.250.000} & \frac{1.500.000}{10.250.000} \\
\frac{3.895.000}{3.000.000} & \frac{0}{3.000.000}
\end{bmatrix}
=
\begin{bmatrix}
\frac{7}{20} & \frac{6}{41} \\
\frac{779}{600} & 0
\end{bmatrix}
\approx
\begin{bmatrix}
0.3500 & 0.1463 \\
1.2983 & 0.0000
\end{bmatrix},
\qquad
\mathbf{l} =
\begin{bmatrix}
\frac{100.000}{10.250.000} \\
\frac{40.000}{3.000.000}
\end{bmatrix}
=
\begin{bmatrix}
\frac{2}{205} \\
\frac{1}{75}
\end{bmatrix} \\tag{ec29-7}
\end{align*}
$$

Ahora calculamos la matriz de subsistencias `$\mathbf{l}\mathbf{s}$` y la sumamos a `$\mathbf{A}$` para obtener `$\mathbf{B}$`:

$$
\begin{align*}
\mathbf{l}\mathbf{s} &=
\begin{bmatrix}
\frac{2}{205} \\
\frac{1}{75}
\end{bmatrix}
\begin{bmatrix}
\frac{41}{8} & 0
\end{bmatrix}
=
\begin{bmatrix}
\frac{1}{20} & 0 \\
\frac{41}{600} & 0
\end{bmatrix} \\
\mathbf{B} &= \mathbf{A} + \mathbf{l}\mathbf{s} =
\begin{bmatrix}
\frac{7}{20} + \frac{1}{20} & \frac{6}{41} + 0 \\
\frac{779}{600} + \frac{41}{600} & 0 + 0
\end{bmatrix}
=
\begin{bmatrix}
\frac{2}{5} & \frac{6}{41} \\
\frac{41}{30} & 0
\end{bmatrix}
\approx
\begin{bmatrix}
0.4000 & 0.1463 \\
1.3667 & 0.0000
\end{bmatrix} \\tag{ec29-8}
\end{align*}
$$

> **Intuición económica:** El coeficiente `$b_{21} = \frac{41}{30} \approx 1.3667$` indica que producir 1 tonelada de hierro exige, entre insumo directo `($1.2983$)` y alimentación de los obreros metalúrgicos `($0.0683$)`, un total de `$1.3667$` quintales de trigo. Todo el sistema está físicamente acoplado antes de que exista cualquier precio.

## Excedente Social, Viabilidad e Inversa de Leontief

### Determinación del Excedente Social `($\mathbf{E}$)`

Sea `$\mathbf{y} = [y_1, y_2, \dots, y_n]$` el **vector fila** de producciones brutas. El requerimiento total del bien `$j$` en toda la economía se obtiene sumando sobre las filas de `$\mathbf{y}\mathbf{B}$`: `$\sum_{i=1}^n y_i b_{ij}$`. Por lo tanto, el vector fila del **excedente social** o producto neto `$\mathbf{E} = [E_1, E_2, \dots, E_n]$` viene dado por:

$$
\begin{align*}
\mathbf{E} = \mathbf{y} - \mathbf{y}\mathbf{B} = \mathbf{y}[\mathbf{I} - \mathbf{B}] \\tag{ec29-9}
\end{align*}
$$

En nuestro ejemplo numérico con `$\mathbf{y} = [10.250.000 \;\; 3.000.000]$`:

$$
\begin{align*}
\mathbf{E} &=
\begin{bmatrix}
10.250.000 & 3.000.000
\end{bmatrix}
\begin{bmatrix}
1 - \frac{2}{5} & -\frac{6}{41} \\
-\frac{41}{30} & 1 - 0
\end{bmatrix}
=
\begin{bmatrix}
10.250.000 & 3.000.000
\end{bmatrix}
\begin{bmatrix}
\frac{3}{5} & -\frac{6}{41} \\
-\frac{41}{30} & 1
\end{bmatrix} \\
&= \begin{bmatrix}
6.150.000 - 4.100.000 & -1.500.000 + 3.000.000
\end{bmatrix}
= \begin{bmatrix}
2.050.000 \text{ trigo} & 1.500.000 \text{ hierro}
\end{bmatrix} \\tag{ec29-10}
\end{align*}
$$

### Inversa de Leontief y Teorema de Perron-Frobenius

Si fijamos exógenamente un vector de excedente deseado `$\mathbf{E} \ge \mathbf{0}$`, con `$E_i > 0$` para al menos un sector, podemos despejar las producciones brutas `$\mathbf{y}$` necesarias para sostener ese excedente:

$$
\begin{align*}
\mathbf{y} = \mathbf{E}[\mathbf{I} - \mathbf{B}]^{-1} \\tag{ec29-11}
\end{align*}
$$

La matriz `$[\mathbf{I} - \mathbf{B}]^{-1}$` es la **matriz inversa de Leontief**. Cada elemento `$\alpha_{ij}$` de su fila `$i$` mide los requerimientos **directos e indirectos** del bien `$j$` necesarios en toda la economía para entregar una unidad neta del bien `$i$` al excedente social.

Para que el vector solución `$\mathbf{y}$` sea económicamente viable (sin producciones negativas), todos los elementos de `$[\mathbf{I} - \mathbf{B}]^{-1}$` deben ser no negativos. Por el **Teorema de Perron-Frobenius** para matrices no negativas, esto se garantiza si y solo si el valor propio dominante `$\lambda_{\max}(\mathbf{B})$` es estrictamente menor que `$(1)$`:

$$
\begin{align*}
\det(\mathbf{I} - \mathbf{B}) > 0 \iff \lambda_{\max}(\mathbf{B}) < 1 \iff [\mathbf{I} - \mathbf{B}]^{-1} = \mathbf{I} + \mathbf{B} + \mathbf{B}^2 + \mathbf{B}^3 + \dots \ge \mathbf{0} \\tag{ec29-12}
\end{align*}
$$

Verifiquemos la viabilidad en nuestro ejemplo:

$$
\begin{align*}
\det(\mathbf{I} - \mathbf{B}) &= \left(\frac{3}{5}\right)(1) - \left(-\frac{6}{41}\right)\left(-\frac{41}{30}\right) = \frac{3}{5} - \frac{1}{5} = \frac{2}{5} = 0.4 > 0 \\
[\mathbf{I} - \mathbf{B}]^{-1} &= \frac{1}{2/5}
\begin{bmatrix}
1 & \frac{6}{41} \\
\frac{41}{30} & \frac{3}{5}
\end{bmatrix}
=
\begin{bmatrix}
2.5000 & 0.3659 \\
3.4167 & 1.5000
\end{bmatrix} \ge \mathbf{0} \\tag{ec29-13}
\end{align*}
$$

> **Error común:** Un estudiante suele pensar que si `$b_{21} = 1.3667 > 1$`, el sistema es inviable. Esto es falso: lo que importa no es que un coeficiente cruzado supere la unidad, sino que el producto propio neto supere los requerimientos circulares globales,`$\det(\mathbf{I}-\mathbf{B}) > 0$` y `$b_{ii} < 1$`, .

## Bienes Básicos, Utilización del Excedente y Crecimiento

| Clasificación | Criterio Técnico-Productivo | Papel en el Sistema Económico |
| :--- | :--- | :--- |
| **Bien básico (fundamental)** | Interviene directa o indirectamente en la producción de **todos** los bienes | Su ausencia paraliza el sistema; determina la tasa de ganancia y los precios básicos |
| **Bien no básico (no fundamental)** | No interviene en la producción de todos los bienes (ejemplo: bienes de lujo) | Desempeño pasivo; un impuesto o mejora técnica sobre él solo altera su propio precio |

El excedente social `$\mathbf{E}$` admite dos destinos fundamentales: consumo improductivo final `$\mathbf{F}$` y acumulación productiva `$\mathbf{G}$`, de modo que `$\mathbf{E} = \mathbf{G} + \mathbf{F}$`.

- **Reproducción simple `($\mathbf{E} = \mathbf{F}$)`:** Todo el excedente se consume improductivamente; el sistema se repite indefinidamente a la misma escala.
- **Reproducción ampliada (`$\mathbf{E} = \mathbf{G}$` o `$\mathbf{E} = \mathbf{G} + \mathbf{F}$`):** Parte o todo el excedente se invierte en medios de producción y subsistencias adicionales. La **tasa física de excedente** del bien `$j$` es `$e_j = E_j / \sum_{i=1}^n y_{ij}^+$`. Bajo rendimientos constantes, el sistema crece a la tasa mínima de excedente `$\min_j(e_j)$`, salvo que se reajuste la estructura productiva hasta igualar todas las tasas físicas sectoriales `($e_1 = e_2 = \dots = e_n = g^*$)`, caso que estudiaremos en profundidad con el modelo de Torrens (Spaventa, 1984; Bolaños, 2012).

> **Advertencia metodológica:** En un sistema **estrictamente viable sin excedente**,`$\mathbf{E} = \mathbf{0}$`, es decir, `$\mathbf{y}[\mathbf{I}-\mathbf{B}] = \mathbf{0}$` con `$\det(\mathbf{I}-\mathbf{B}) = 0$`, la proporción entre las producciones sectoriales es única (definida por una homotecia): cualquier alteración de escala en un sector destruiría la viabilidad del sistema. Solo la presencia de un excedente positivo otorga grados de libertad para cambiar la estructura productiva.

### Resolución Matricial en Python (`numpy`)

```python
import numpy as np

# Matriz técnica A, vector de trabajo l y canasta de subsistencia s (Ejemplo Maíz-Acero)
A = np.array([[0.40, 0.04],
              [1.60, 0.20]])
l = np.array([[0.08],
              [0.40]])
s = np.array([[2.0, 0.0]])
y = np.array([500.0, 50.0])

# Matriz sociotécnica B = A + l*s y excedente físico E = y(I - B)
B = A + l @ s
I = np.eye(2)
E = y @ (I - B)

# Condición de viabilidad de Perron-Frobenius: autovalor dominante lambda*(B) < 1
eigvals = np.linalg.eigvals(B)
lambda_dom = np.max(np.real(eigvals))
leontief_inv = np.linalg.inv(I - B)

print("Matriz B:\n", B)
print("Excedente E:", E)
print(f"Autovalor dominante: {lambda_dom:.4f} (< 1 => viable)")
print("Inversa de Leontief (I - B)^(-1):\n", np.round(leontief_inv, 4))
```

## Mini-glosario

- **Matriz técnica `($\mathbf{A}$)`:** Matriz cuadrada cuyos elementos `$a_{ij}$` indican la cantidad física del bien `$j$` requerida como medio de producción estricto por unidad del bien `$i$`.
- **Matriz sociotécnica `($\mathbf{B}$)`:** Matriz `$\mathbf{B} = \mathbf{A} + \mathbf{l}\mathbf{s}$` que consolida los requerimientos físicos de insumos materiales y las subsistencias laborales unitarias.
- **Excedente social `($\mathbf{E}$)`:** Vector de cantidades físicas de bienes que sobran tras reponer todo el consumo productivo del sistema `($\mathbf{E} = \mathbf{y}[\mathbf{I}-\mathbf{B}]$)`.
- **Inversa de Leontief `($[\mathbf{I}-\mathbf{B}]^{-1}$)`:** Matriz cuyos elementos miden los requerimientos totales (directos e indirectos) de bienes necesarios para obtener una unidad neta en el excedente.
- **Bien básico:** Mercancía que entra directa o indirectamente en la producción de todas las mercancías del sistema económico.

> **Siguiente paso:** En la **Clase 3** introduciremos los precios relativos sobre esta estructura matricial. Veremos por qué la teoría clásica abstrae el dinero inicialmente, cómo se homogenizan los trabajos concretos mediante el salario y cómo se formulan los sistemas matriciales de precios de equilibrio y desequilibrio.
