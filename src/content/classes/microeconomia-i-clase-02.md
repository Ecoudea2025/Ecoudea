---
title: "Clase 02: Herramientas Matemáticas para la Optimización Microeconómica"
course: "microeconomia-i"
order: 2
classType: "clase"
description: "Cálculo de optimización libre y restringida con multiplicadores de Lagrange, Teorema de la Envolvente, concavidad, cuasicontracción y funciones homogéneas."
unit: "Unidad 1: Introducción a la Microeconomía"
math: true
conceptos: ["Lagrangiano", "Multiplicador", "Convexidad", "Homoteticidad"]
---

La formalización de las decisiones racionales de consumidores y empresas exige traducir el principio de optimización al lenguaje del cálculo diferencial (Nicholson y Snyder, 2018). Esta sesión sistematiza las condiciones de optimalidad sin restricciones y con restricciones de igualdad, el significado económico del multiplicador de Lagrange, el Teorema de la Envolvente y las propiedades estructurales de concavidad y homogeneidad.

## Optimización sin restricciones: CPO y CSO

Considérese un agente que elige una variable `$x \in \mathbb{R}$` para maximizar una función diferenciable `$f(x)$`. Una condición necesaria de primer orden (CPO) para un máximo o mínimo interior en `$x^*$` es que la derivada primera se anule:

$$
\begin{align*}
f'(x^*) &= 0
\end{align*}
$$

Para garantizar que el punto estacionario `$x^*$` corresponde efectivamente a un máximo local, se evalúa la condición suficiente de segundo orden (CSO), la cual exige que la función sea localmente cóncava en `$x^*$`, es decir, `$f''(x^*) < 0$` (y en el caso de `$n$` variables, que la matriz hessiana `$H(x^*)$` sea definida negativa, lo que en dos variables equivale a `$f_{11} < 0$`, `$f_{22} < 0$` y `$f_{11}f_{22} - f_{12}^2 > 0$` en este caso) (Nicholson y Snyder, 2018).

> **Intuición económica:** La CPO establece que en el óptimo el beneficio marginal de incrementar la actividad se iguala exactamente a su costo marginal, de modo que el cambio neto marginal es nulo. La CSO asegura que a la derecha del óptimo el beneficio marginal cae por debajo del costo marginal, evitando elegir un mínimo.

## Optimización con restricciones y el método de Lagrange

En microeconomía, las elecciones rara vez son libres: el consumidor enfrenta un presupuesto limitado y la empresa enfrenta una meta de producción o una restricción tecnológica. Sea el problema de maximizar `$f(x_1, x_2)$` sujeto a la restricción de igualdad `$g(x_1, x_2) = c$` (Nicholson y Snyder, 2018). El método de Lagrange construye la función auxiliar (lagrangiano):

$$
\begin{align*}
\mathcal{L}(x_1, x_2, \lambda) &= f(x_1, x_2) + \lambda \bigl(c - g(x_1, x_2)\bigr)
\end{align*}
$$

donde `$\lambda$` es el multiplicador de Lagrange. Las condiciones de primer orden del lagrangiano son:

$$
\begin{align*}
\frac{\partial \mathcal{L}}{\partial x_1} &= \frac{\partial f}{\partial x_1} - \lambda \frac{\partial g}{\partial x_1} = 0 \\
\frac{\partial \mathcal{L}}{\partial x_2} &= \frac{\partial f}{\partial x_2} - \lambda \frac{\partial g}{\partial x_2} = 0 \\
\frac{\partial \mathcal{L}}{\partial \lambda} &= c - g(x_1, x_2) = 0
\end{align*}
$$

Dividiendo las dos primeras ecuaciones entre sí, se elimina el multiplicador `$\lambda$` y se obtiene la condición fundamental de tangencia:

$$
\begin{align*}
\frac{\partial f / \partial x_1}{\partial f / \partial x_2} &= \frac{\partial g / \partial x_1}{\partial g / \partial x_2}
\end{align*}
$$

Despejando `$\lambda$` en ambas ecuaciones se observa además que `$\lambda = \frac{f_1}{g_1} = \frac{f_2}{g_2}$`: en el óptimo, la ganancia adicional por unidad de restricción relajada debe ser idéntica en todas las variables de decisión. Como se verifica mediante el Teorema de la Envolvente, `$\lambda^*$` mide exactamente el precio sombra de la restricción, es decir, cuánto aumenta el valor óptimo de la función objetivo cuando la constante `$c$` aumenta en una unidad marginal.

## El Teorema de la Envolvente

Con frecuencia necesitamos conocer cómo cambia el valor óptimo de un problema cuando varía un parámetro exógeno `$a$`, sin recalcular toda la solución desde cero. Sea `$V(a) = \max_x f(x, a)$`, donde `$x^*(a)$` es la solución óptima que satisface la CPO `$f_x(x^*(a), a) = 0$`. Al derivar `$V(a) = f(x^*(a), a)$` respecto de `$a$` por la regla de la cadena, resulta:

$$
\begin{align*}
\frac{dV(a)}{da} &= \frac{\partial f}{\partial x}\frac{dx^*}{da} + \frac{\partial f}{\partial a} = 0 \cdot \frac{dx^*}{da} + \frac{\partial f}{\partial a} = \left.\frac{\partial f(x, a)}{\partial a}\right|_{x = x^*(a)}
\end{align*}
$$

El primer término desaparece porque en el óptimo `$x^*(a)$` la derivada parcial respecto a `$x$` es cero. En un problema con restricción, el mismo razonamiento aplicado al lagrangiano garantiza que `$\frac{dV(c)}{dc} = \left.\frac{\partial \mathcal{L}}{\partial c}\right|_{(x^*, \lambda^*)} = \lambda^*$` (Mas-Colell et al., 1995).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-02-optimizacion-envolvente-light.svg" alt="Ilustración del Teorema de la Envolvente sobre una familia de funciones objetivo" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-02-optimizacion-envolvente-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: ilustración del Teorema de la Envolvente sobre una familia de funciones objetivo.</figcaption>
</figure>

> **Error común:** Pensar que al aplicar el Teorema de la Envolvente se debe derivar primero respecto a `$x^*$` y luego sumar la derivada directa. Precisamente porque `$x^*(a)$` ya es óptimo, los efectos indirectos de primer orden sobre `$x^*$` se anulan y solo sobrevive el efecto directo del parámetro.

## Concavidad, cuasicóncavidad y homogeneidad

Para asegurar la unicidad y regularidad de las soluciones microeconómicas se utilizan cuatro propiedades estructurales de las funciones:

1. **Concavidad:** Una función `$f(x)$` es cóncava si para todo par de puntos `$x, y$` y todo `$t \in [0, 1]$` se cumple `$f(tx + (1-t)y) \ge t f(x) + (1-t)f(y)$`. Geométricamente, la cuerda entre dos puntos de la gráfica queda por debajo de la función. Toda función cóncava garantiza que cualquier punto estacionario es máximo global.
2. **Cuasicóncavidad:** Una función es cuasicóncava si sus conjuntos de contorno superior `$\{x : f(x) \ge k\}$` son convexos. Esta propiedad es menos exigente que la concavidad y se preserva bajo cualquier transformación monótona creciente, razón por la cual caracteriza las preferencias convexas del consumidor (Varian, 2014).
3. **Funciones homogéneas:** Una función `$f(x_1, x_2)$` es homogénea de grado `$k$` si para todo escalar `$t > 0$` se verifica `$f(t x_1, t x_2) = t^k f(x_1, x_2)$`. Por el Teorema de Euler, si `$f$` es homogénea de grado `$k$`, entonces `$x_1 f_1 + x_2 f_2 = k f(x_1, x_2)$`. Las funciones de demanda marshallianas son homogéneas de grado 0 en precios e ingreso, mientras que la función de gasto es homogénea de grado 1 en precios.
4. **Funciones homotéticas:** Una función es homotética si puede escribirse como `$h(f(x_1, x_2))$`, donde `$h$` es estrictamente creciente y `$f$` es homogénea. Su propiedad geométrica clave es que la pendiente de sus curvas de nivel depende únicamente de la proporción `$x_2 / x_1$`, manteniendo constante la tasa marginal de sustitución a lo largo de cualquier rayo que parte del origen (Nicholson y Snyder, 2018).

## Mini-glosario

- **Lagrangiano:** Función auxiliar que combina la función objetivo y las restricciones multiplicadas por variables duales para resolver problemas de optimización restringida.
- **Multiplicador:** Variable dual , `$\lambda$`, asociada a una restricción en el lagrangiano, interpretable como el valor marginal o precio sombra de relajar dicha restricción.
- **Convexidad:** Propiedad geométrica de un conjunto según la cual el segmento que une dos puntos cualesquiera del conjunto pertenece íntegramente a él.
- **Homoteticidad:** Propiedad de una función de utilidad o producción cuyas curvas de nivel son expansiones radiales unas de otras desde el origen.

> **Siguiente clase:** En la Clase 3 iniciaremos la Unidad 2 (Teoría del Consumidor) construyendo formalmente el conjunto y la recta presupuestaria, el bien compuesto y su estática comparativa.
