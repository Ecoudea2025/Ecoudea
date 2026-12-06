---
title: "Clase 04: Antiderivadas, Área y Sumas de Riemann"
course: "matematicas-ii"
order: 4
classType: "clase"
description: "Antiderivadas e integral indefinida, notación sigma, aproximación de áreas, sumas de Riemann e integral definida."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-3"
math: true
interactive: true
unit: "Unidad 1: Aplicaciones a la Derivada"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Cerrada la Unidad 1 en la [Clase 03](/cursos/matematicas-ii/matematicas-ii-03-clase-03-optimizacion-economica-y-teorema-valor-medio), iniciamos el cálculo integral —Unidad 1.8 y Unidad 2.1–2.2— respondiendo el problema inverso: reconstruir una función total a partir de su tasa marginal y medir áreas bajo curvas mediante límites de sumas (Zill & Wright, Sec. 5.1, 5.3, 5.4).

En economía, si conocemos el costo marginal `$C'(q)$` y el costo fijo `$C(0) = CF$`, la antiderivada recupera el costo total `$C(q)$`. De forma paralela, la integral definida permite acumular flujos continuos de ingresos o excedentes sobre un intervalo `$[a, b]$`.

## Definición de Variables y Supuestos

- `$F(x)$`: **antiderivada** de `$f$` en `$I$` si `$F'(x) = f(x)$` para todo `$x \in I$`.
- `$C \in \mathbb{R}$`: constante arbitraria de integración en `$\int f(x)\,dx = F(x) + C$`.
- `$P = \{x_0, x_1, \dots, x_n\}$`: partición de `$[a, b]$` con norma `$\|P\| = \max_k \Delta x_k$`.
- `$x_k^* \in [x_{k-1}, x_k]$`: punto muestra dentro del `$k$`-ésimo subintervalo.

## Desarrollo Analítico y Visual

Estudiamos la familia de antiderivadas, el álgebra sigma para sumas finitas y el límite de las sumas de Riemann.

### Paso 1: Antiderivadas, Integral Indefinida y Problema con Valor Inicial

Por el Teorema del Valor Medio, dos antiderivadas de una misma función sobre un intervalo difieren a lo sumo en una constante `$C$`. Así, la **integral indefinida** representa toda una familia de curvas trasladadas verticalmente:

$$
\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \quad \text{para } n \ne -1, \qquad \int \frac{1}{x}\,dx = \ln|x| + C \tag{m2-04-1}
$$

Cuando se fija una **condición inicial** `$y(x_0) = y_0$`, queda determinada una única **solución particular**.

> **Espacio para gráfica 1:** (Basada en Zill, Fig. 5.1.1 y 5.1.2). Familia de parábolas cúbicas `$y = x^3 - 3x + C$` para `$C \in \{-2, 0, 2, 4, 6\}$` en tonos suaves, destacando en rojo la única solución particular `$y = x^3 - 3x + 4$` que pasa por la condición inicial `$(1, 2)$`.

> **Intuición económica:** La constante de integración `$C$` en `$\int C'(q)\,dq$` corresponde exactamente al **costo fijo** `$CF = C(0)$` que la firma asume incluso con producción nula.

### Paso 2: Notación Sigma y Problema del Área

Para aproximar el área bajo una función continua no negativa `$y = f(x)$` sobre `$[a, b]$`, dividimos el intervalo en `$n$` subintervalos de ancho uniforme `$\Delta x = \frac{b-a}{n}$` con puntos fronterizos derechos `$x_k^* = a + k\,\Delta x$` y sumamos rectángulos usando las identidades sigma:

$$
\sum_{k=1}^n k = \frac{n(n+1)}{2}, \qquad \sum_{k=1}^n k^2 = \frac{n(n+1)(2n+1)}{6}, \qquad \sum_{k=1}^n k^3 = \frac{n^2(n+1)^2}{4} \tag{m2-04-2}
$$

Al hacer `$n \to \infty$`, el área exacta es `$A = \lim_{n \to \infty} \sum_{k=1}^n f(x_k^*)\Delta x$`.

> **Espacio para gráfica 2:** (Basada en Zill, Fig. 5.3.5 y 5.3.7). Panel doble. Panel izquierdo: curva `$y = 4 - x^2$` sobre `$[-1, 2]$` con `$n = 6$` rectángulos circunscritos usando puntos fronterizos derechos `$x_k^*$`. Panel derecho: ilustración general de `$n$` rectángulos bajo `$y = f(x)$` destacando el `$k$`-ésimo rectángulo de ancho `$\Delta x$` y altura `$f(x_k^*)$`.

### Paso 3: Sumas de Riemann e Integral Definida

Si `$f$` puede tomar valores positivos y negativos sobre `$[a, b]$`, la **integral definida** es el límite de las **sumas de Riemann** cuando la norma de la partición tiende a cero:

$$
\int_a^b f(x)\,dx = \lim_{\|P\| \to 0} \sum_{k=1}^n f(x_k^*)\,\Delta x_k \tag{m2-04-3}
$$

Toda función continua en `$[a, b]$`, o acotada con un número finito de discontinuidades, es integrable en `$[a, b]$`.

> **Common misconception:** Creer que `$\int_a^b f(x)\,dx$` siempre representa un área positiva. Si `$f(x)$` cambia de signo en `$[a, b]$`, la integral definida entrega el **área neta con signo**: las regiones por encima del eje `$x$` suman y las que están por debajo restan.

> **Espacio para gráfica 3:** (Basada en Zill, Fig. 5.4.12 y 5.4.13). Gráfica de `$y = x^3$` sobre `$[-2, 1]$` con el área negativa `$A_1$` bajo el eje `$x$` sobre `$[-2, 0]$` en tinta roja sólida y el área positiva `$A_2$` sobre `$[0, 1]$` en tinta azul sólida, ilustrando `$\int_{-2}^1 x^3\,dx = -A_1 + A_2 = -\frac{15}{4}$`.

> **Intuición económica:** Si `$f(t)$` representa el flujo neto de caja en el instante `$t$` —negativo durante la inversión inicial y positivo tras el punto de equilibrio—, la integral definida mide la acumulación neta acumulada de capital sobre `$[a, b]$`.


### Simulador Interactivo: Sumas de Riemann e Integral

Aumenta el número de rectángulos $n$ y el límite superior $b$ para visualizar la convergencia de la suma de Riemann hacia la integral definida:

<eco-lab model="riemann-tfc-excedentes" layout="3"></eco-lab>

## Mini-glosario

- **Antiderivada:** Función `$F$` tal que `$F'(x) = f(x)$`; su expresión general incluye la constante arbitraria `$+ C$`.
- **Suma de Riemann:** Suma finita `$\sum_{k=1}^n f(x_k^*)\Delta x_k$` asociada a una partición `$P$` y a puntos muestra `$x_k^*$`.
- **Área neta con signo:** Diferencia entre el área sobre el eje `$x$` y el área bajo el eje `$x$` entregada por `$\int_a^b f(x)\,dx$`.

> **What's next:** En la [Clase 05: Teorema Fundamental, Sustitución y Área entre Curvas](/cursos/matematicas-ii/matematicas-ii-05-clase-05-teorema-fundamental-sustitucion-y-area-entre-curvas) conectamos la derivada con la integral mediante el Teorema Fundamental del Cálculo y calculamos áreas y excedentes entre curvas.
