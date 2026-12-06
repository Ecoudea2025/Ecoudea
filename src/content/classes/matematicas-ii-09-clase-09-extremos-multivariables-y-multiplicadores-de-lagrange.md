---
title: "Clase 09: Extremos Multivariables y Multiplicadores de Lagrange"
course: "matematicas-ii"
order: 9
classType: "clase"
description: "Puntos críticos, criterio de las segundas derivadas parciales, puntos silla, extremos absolutos y optimización restringida con multiplicadores de Lagrange."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-8"
math: true
interactive: true
unit: "Unidad 4: Varias Variables"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 08](/cursos/matematicas-ii/matematicas-ii-08-clase-08-funciones-varias-variables-limites-y-parciales) definimos derivadas parciales y el vector gradiente `$\nabla f$`. Ahora cerramos la **Unidad 4** y el curso aplicando estas herramientas a la **optimización libre y restringida** en varias variables, el corazón matemático de la microeconomía del consumidor y la firma (Zill & Wright, Sec. 13.8, 13.10).

## Definición de Variables y Supuestos

- `$(a, b)$`: punto crítico interior donde `$\nabla f(a, b) = \mathbf{0}$`, es decir `$f_x(a, b) = 0$` y `$f_y(a, b) = 0$`.
- `$D(a, b) = f_{xx}(a, b) f_{yy}(a, b) - [f_{xy}(a, b)]^2$`: determinante Hessiano de segundo orden.
- `$g(x, y) = c$`: restricción de igualdad con `$\nabla g(x, y) \neq \mathbf{0}$`.
- `$\lambda$`: multiplicador de Lagrange o precio sombra de la restricción.

## Desarrollo Analítico y Visual

Clasificamos puntos críticos mediante el determinante Hessiano, analizamos extremos absolutos en regiones cerradas y acotadas, y deducimos el método de los multiplicadores de Lagrange.

### Paso 1: Puntos Críticos y Criterio de las Segundas Derivadas Parciales

Si `$f(x, y)$` tiene un extremo relativo en un punto interior `$(a, b)$` y sus primeras derivadas parciales existen, necesariamente `$\nabla f(a, b) = \langle 0, 0 \rangle$`. Para clasificar dicho punto crítico evaluamos el discriminante Hessiano `$D = f_{xx} f_{yy} - f_{xy}^2$` en `$(a, b)$` (Zill & Wright, Sec. 13.8):

| Condición sobre `$D(a, b)$` | Condición sobre `$f_{xx}(a, b)$` | Clasificación en `$(a, b)$` |
| :--- | :--- | :--- |
| `$D > 0$` | `$f_{xx} > 0$` | **Mínimo relativo** |
| `$D > 0$` | `$f_{xx} < 0$` | **Máximo relativo** |
| `$D < 0$` | Cualquiera | **Punto silla** |
| `$D = 0$` | Cualquiera | **La prueba no concluye** |

Calculemos y clasifiquemos los puntos críticos de `$f(x, y) = x^3 + y^3 - 3xy$`:

$$
\begin{align*}
f_x &= 3x^2 - 3y = 0 \implies y = x^2, \\
f_y &= 3y^2 - 3x = 0 \implies x^4 - x = x(x^3 - 1) = 0.
\end{align*}
$$

Obtenemos dos puntos críticos: `$(0, 0)$` y `$(1, 1)$`. Sus segundas parciales son `$f_{xx} = 6x$`, `$f_{yy} = 6y$` y `$f_{xy} = -3$`, de modo que `$D(x, y) = 36xy - 9$`:

- En `$(0, 0)$`: `$D(0, 0) = -9 < 0$`, luego `$(0, 0)$` es un **punto silla**.
- En `$(1, 1)$`: `$D(1, 1) = 27 > 0$` y `$f_{xx}(1, 1) = 6 > 0$`, luego `$(1, 1)$` es un **mínimo relativo** con `$f(1, 1) = -1$`.

> **Intuición económica:** En una empresa multiproducto con beneficio `$\pi(q_1, q_2)$`, las condiciones `$\pi_{q_1} = 0$` y `$\pi_{q_2} = 0$` igualan el ingreso marginal al costo marginal en cada línea. El criterio `$D > 0$` con `$\pi_{q_1 q_1} < 0$` garantiza que los rendimientos decrecientes conjuntos aseguran un máximo estricto y no una silla donde convendría expandir un bien y contraer el otro.

> **Common misconception:** Asumir que `$f_{xx} < 0$` y `$f_{yy} < 0$` bastan por sí solos para tener un máximo. Si la interacción cruzada `$\lvert f_{xy} \rvert$` es demasiado grande, `$D = f_{xx} f_{yy} - f_{xy}^2$` puede volverse negativo y generar un punto silla.

> **Espacio para gráfica 1:** Gráfica dual en `style.py` basada en Zill & Wright, Fig. 13.8.2 y Fig. 13.8.3. Panel izquierdo: superficie 3D de un paraboloide elíptico cóncavo hacia abajo mostrando un máximo relativo con plano tangente horizontal. Panel derecho: superficie hiperbólica `$z = x^2 - y^2$` centrada en `$(0, 0)$` destacando el punto silla en `rojo`, la dirección de ascenso en `azul` y la de descenso en `naranja`.

### Paso 2: Extremos Absolutos en Conjuntos Cerrados y Acotados

Por el **Teorema del Valor Extremo multivariable**, toda función continua `$f(x, y)$` sobre una región cerrada y acotada `$R \subset \mathbb{R}^2$` alcanza su máximo y su mínimo absolutos (Zill & Wright, Fig. 13.8.6). El procedimiento consiste en evaluar `$f$` en todos los puntos críticos interiores a `$R$`, analizar cada segmento o arco de la **frontera** `$\partial R$` parametrizándolo a una variable, e incluir los vértices de la frontera antes de comparar valores.

### Paso 3: Multiplicadores de Lagrange (Optimización Restringida)

Para optimizar `$f(x, y)$` sujeta a la restricción `$g(x, y) = c$`, en el punto óptimo la curva de nivel de `$f$` debe ser **tangente** a la curva restricción `$g(x, y) = c$`. Como el gradiente es ortogonal a cada curva de nivel, ambos gradientes deben ser paralelos (Zill & Wright, Fig. 13.10.2–13.10.4):

$$
\nabla f(x, y) = \lambda \nabla g(x, y), \qquad g(x, y) = c.
$$

Equivalentemente, se plantean las derivadas parciales de la función **Lagrangiana** `$\mathcal{L}(x, y, \lambda) = f(x, y) - \lambda\big(g(x, y) - c\big)$` igualadas a cero:

$$
\begin{align*}
f_x(x, y) &= \lambda g_x(x, y), \\
f_y(x, y) &= \lambda g_y(x, y), \\
g(x, y) &= c.
\end{align*}
$$

Resolvamos el problema clásico del consumidor con utilidad Cobb-Douglas `$U(x, y) = x^\alpha y^\beta$` (`$\alpha, \beta > 0$`) sujeta al presupuesto `$p_x x + p_y y = I$`:

$$
\begin{align*}
\alpha x^{\alpha - 1} y^\beta &= \lambda p_x, \\
\beta x^\alpha y^{\beta - 1} &= \lambda p_y, \\
p_x x + p_y y &= I.
\end{align*}
$$

Dividiendo las dos primeras ecuaciones eliminamos `$\lambda$` y obtenemos la condición de tangencia económica:

$$
\frac{\alpha y}{\beta x} = \frac{p_x}{p_y} \implies p_y y = \frac{\beta}{\alpha} p_x x.
$$

Sustituyendo en la restricción presupuestaria despejamos las **demandas marshallianas**:

$$
x^* = \frac{\alpha}{\alpha + \beta}\frac{I}{p_x}, \qquad y^* = \frac{\beta}{\alpha + \beta}\frac{I}{p_y}, \qquad \lambda^* = \frac{\partial U^*}{\partial I}.
$$

> **Intuición económica:** La condición `$\frac{U_x}{U_y} = \frac{p_x}{p_y}$` iguala la Tasa Marginal de Sustitución a los precios relativos, mientras que `$\lambda^*$` mide la **utilidad marginal del ingreso**: cuántas unidades adicionales de utilidad genera un peso extra en el presupuesto `$I$`.

> **Espacio para gráfica 2:** Gráfica en `style.py` basada en Zill & Wright, Fig. 13.10.3 y Fig. 13.10.4. Plano `$xy$` mostrando la recta presupuestaria `$2x + 4y = 24$` en `rojo` y tres curvas de indiferencia `$U(x, y) = x^{0.5} y^{0.5} = c$` en `azul` para `$c = 3, \sqrt{18}, 5$`. Señalar el punto óptimo tangente `$(x^*, y^*) = (6, 3)$` con los vectores `$\nabla U$` y `$\lambda \nabla g$` colineales y perpendiculares a la recta.


### Simulador Interactivo: Multiplicadores de Lagrange

Observa la tangencia entre la curva de nivel $U(x,y)$ y la restricción $p_x x + p_y y = M$, junto con la función de valor $U^*(M)$ y $\lambda^*$:

<eco-lab model="lagrange-curvas-nivel" layout="3"></eco-lab>

## Mini-glosario

- **Determinante Hessiano**: expresión `$D = f_{xx}f_{yy} - f_{xy}^2$` que determina la curvatura local de `$f$` en un punto crítico.
- **Punto silla**: punto crítico donde `$f$` crece en una dirección y decrece en otra, caracterizado por `$D < 0$`.
- **Multiplicador de Lagrange**: escalar `$\lambda$` que relaciona `$\nabla f = \lambda \nabla g$` e indica la sensibilidad del óptimo ante relajaciones marginales de la restricción.

> **What's next:** Pon en práctica todo el curso con las cuatro prácticas de parcial, comenzando por la [Práctica 01: Parcial 1 —Newton, Análisis Gráfico y Optimización—](/cursos/matematicas-ii/matematicas-ii-10-practica-01-parcial-1-newton-analisis-grafico-y-optimizacion).
