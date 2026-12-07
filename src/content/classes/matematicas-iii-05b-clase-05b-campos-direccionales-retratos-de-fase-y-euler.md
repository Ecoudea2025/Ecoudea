---
title: "Clase 05B: Campos Direccionales, Retratos de Fase y Método de Euler"
course: "matematicas-iii"
order: 8
classType: "clase"
description: "Construcción de campos de direcciones, clasificación de equilibrios autónomos en retratos de fase y método numérico de Euler con tabla paso a paso."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-5a"
math: true
interactive: true
unit: "Unidad 2: Ecuaciones Diferenciales"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 05A](/cursos/matematicas-iii/matematicas-iii-05a-clase-05a-edos-separables-logistica-y-lineales) resolvimos EDOs separables y lineales de forma exacta. Sin embargo, muchas ecuaciones reales no tienen antiderivada elemental, por lo que recurrimos al análisis geométrico y numérico (Zill & Wright, Sec. 8.2, 8.4 y 8.5).

Incluso sin conocer la fórmula cerrada de `$y(x)$`, la ecuación `$\frac{dy}{dx} = f(x, y)$` nos entrega la pendiente exacta de la curva solución en cada punto del plano, permitiendo trazar trayectorias cualitativas y aproximaciones discretas.

## Definición de Variables y Supuestos

- `$f(x, y)$`: campo de pendientes evaluado en cada punto `$(x, y)$`.
- `$y^*$` punto de equilibrio autónomo: raíz de `$f(y^*) = 0$` en una ecuación `$\frac{dy}{dx} = f(y)$`.
- `$h > 0$`: tamaño de paso en el método numérico de Euler.

## Desarrollo Analítico y Visual

### Paso 1: Campos Direccionales e Isoclinas

Un **campo de direcciones** dibuja pequeños segmentos con pendiente `$m = f(x, y)$` sobre una malla del plano `$xy$`. Las curvas donde `$f(x, y) = c$` (constante) se denominan **isoclinas** y permiten construir el campo rápidamente. Toda solución del problema de valor inicial debe ser tangente a los segmentos que atraviesa.

Para `$\frac{dy}{dx} = x - y$` (Clase 05A, Ejemplo 2), las rectas `$x - y = c$` son isoclinas con pendiente `$c$`. Observamos cómo todas las trayectorias (`$C > 0$`, `$C = 0$`, `$C < 0$`) son atraídas asintóticamente hacia la solución lineal `$y = x - 1$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c05-campo-direcciones-light.svg" alt="Campo de direcciones de dy/dx = x - y y curvas solución convergiendo hacia y = x - 1." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c05-campo-direcciones-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: campo de direcciones de dy/dx = x − y con soluciones convergiendo asintóticamente hacia la recta estacionaria y = x − 1.</figcaption>
</figure>

### Paso 2: Retratos de Fase y Clasificación de Equilibrios Autónomos

En una EDO autónoma `$\frac{dy}{dx} = f(y)$`, el **retrato de fase** unidimensional sobre el eje `$y$` clasifica cada equilibrio `$f(y^*) = 0$` según el signo de `$f(y)$` a izquierda y derecha:

| Signo a la izquierda (`$y < y^*$`) | Signo a la derecha (`$y > y^*$`) | Clasificación | Comportamiento dinámico |
| :--- | :--- | :--- | :--- |
| `$+$` (sube hacia `$y^*$`) | `$-$` (baja hacia `$y^*$`) | **Atractor (asintóticamente estable)** | Toda perturbación cercana regresa a `$y^*$` |
| `$-$` (se aleja hacia abajo) | `$+$` (se aleja hacia arriba) | **Repelente (inestable)** | Cualquier perturbación se aleja de `$y^*$` |
| `$+$` y `$+$` (o `$-$` y `$-$`) | Igual signo en ambos lados | **Semiestable** | Atrae de un lado y repele del otro |

**Ejemplo resuelto 1 (retrato de fase logístico):** Clasificar los equilibrios de `$\frac{dy}{dx} = y(4 - y)$`.

Igualamos a cero: `$y(4 - y) = 0 \implies y_1 = 0$` y `$y_2 = 4$`.
- Para `$y < 0$`, `$f(y) < 0$` (flecha hacia abajo).
- Para `$0 < y < 4$`, `$f(y) > 0$` (flecha hacia arriba).
- Para `$y > 4$`, `$f(y) < 0$` (flecha hacia abajo).

En consecuencia, `$y = 0$` es **repelente** (inestable) y `$y = 4$` es **atractor** (asintóticamente estable).

### Paso 3: Método de Euler y Análisis de Error

El **método de Euler** aproxima la solución de `$\frac{dy}{dx} = f(x, y)$`, `$y(x_0) = y_0$`, avanzando a lo largo de la recta tangente en incrementos `$h$`:

$$
x_{n+1} = x_n + h, \qquad y_{n+1} = y_n + h\,f(x_n, y_n).
$$

**Ejemplo resuelto 2 (tabla paso a paso):** Aproximar `$y(2)$` para `$\frac{dy}{dx} = 0.2 x y$` con `$y(1) = 1$` usando `$h = 0.25$` (4 pasos) y comparar con la solución exacta `$y(x) = e^{0.1(x^2 - 1)}$` (Zill & Wright, Sec. 8.5).

| `$n$` | `$x_n$` | `$y_n$` (Euler) | `$f(x_n, y_n) = 0.2 x_n y_n$` | `$y_{n+1} = y_n + 0.25 f(x_n, y_n)$` | Exacta `$e^{0.1(x_n^2-1)}$` | Error `$\lvert y_{\text{ex}} - y_n \rvert$` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0` | `1.00` | `1.0000` | `0.2000` | `1.0500` | `1.0000` | `0.0000` |
| `1` | `1.25` | `1.0500` | `0.2625` | `1.1156` | `1.0579` | `0.0079` |
| `2` | `1.50` | `1.1156` | `0.3347` | `1.1993` | `1.1331` | `0.0175` |
| `3` | `1.75` | `1.1993` | `0.4198` | `1.3042` | `1.2291` | `0.0298` |
| `4` | `2.00` | `1.3042` | `—` | `—` | `1.3499` | `0.0457` |

Al ser la solución exacta convexa (`$y'' > 0$`), las rectas tangentes de Euler quedan siempre por debajo de la curva real, subestimando el valor en `$x = 2$` por `$0.0457$`. Reducir `$h$` a la mitad reduce este error global aproximadamente a la mitad.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c05-logistica-euler-light.svg" alt="Retrato de fase logístico y comparación entre solución exacta y método de Euler." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c05-logistica-euler-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: retrato de fase logístico con atractor y = a/b (izquierda) y aproximación poligonal de Euler con paso h = 0.25 frente a la solución exacta (derecha).</figcaption>
</figure>

> **Error común:** Evaluar `$f$` en `$(x_{n+1}, y_n)$` en lugar de `$(x_n, y_n)$`, o acumular errores de redondeo intermedios en las tablas de Euler.

### Simulador Interactivo: EDO Logística y Método de Euler

Modifica la condición inicial `$y_0$`, la capacidad de carga `$K$` y el paso `$h$` para comparar la solución exacta con la poligonal de Euler:

<eco-lab model="euler-edo-campo" layout="3"></eco-lab>

## Mini-glosario

- **Campo de direcciones**: representación geométrica de las pendientes `$f(x, y)$` en el plano `$xy$`.
- **Retrato de fase**: diagrama unidimensional de estabilidad para EDOs autónomas.
- **Método de Euler**: algoritmo numérico de primer orden que aproxima soluciones mediante segmentos tangentes de paso `$h$`.

> **Siguiente paso:** En la [Clase 06: Sucesiones y Series Geométrica y Telescópica](/cursos/matematicas-iii/matematicas-iii-06-clase-06-sucesiones-y-series-geometrica-y-telescopica) iniciamos la Unidad 3 estudiando procesos discretos infinitos y el multiplicador keynesiano.
