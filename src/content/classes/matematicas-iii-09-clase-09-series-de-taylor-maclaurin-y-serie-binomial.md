---
title: "Clase 09: Series de Taylor, Maclaurin y Serie Binomial"
course: "matematicas-iii"
order: 9
classType: "clase"
description: "Polinomios y series de Taylor y Maclaurin, forma de Lagrange del residuo, integrales no elementales, serie binomial y aplicaciones económicas como la regla del 70."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-8"
math: true
interactive: true
unit: "Unidad 3: Series Infinitas"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 08](/cursos/matematicas-iii/matematicas-iii-08-clase-08-series-alternadas-cociente-raiz-y-potencias) vimos cómo derivar e integrar series de potencias. Ahora cerramos la **Unidad 3** —subtemas `3.9` y `3.10`— respondiendo cómo representar cualquier función suave mediante **series de Taylor y Maclaurin** y extendiendo el teorema del binomio a exponentes reales arbitrarios —Zill & Wright, Sec. 9.10–9.11—.

La idea central de **Aproximación Local** que articula todo el ciclo de Matemáticas I, II y III alcanza aquí su forma general: pasar de aproximaciones lineales y cuadráticas a polinomios de grado `$n$` con cota exacta de error.

## Definición de Variables y Supuestos

- `$P_n(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x - a)^k$`: polinomio de Taylor de grado `$n$` centrado en `$a$`.
- `$R_n(x) = f(x) - P_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$`: residuo de Lagrange, con `$c$` entre `$a$` y `$x$`.
- `$\binom{r}{k} = \frac{r(r-1)\cdots(r-k+1)}{k!}$`: coeficiente binomial generalizado para `$r \in \mathbb{R}$`.

## Desarrollo Analítico y Visual

Deducimos las series de Taylor y Maclaurin, acotamos el error mediante el resto de Lagrange, evaluamos integrales no elementales y aplicamos la serie binomial.

### Paso 1: Series de Taylor y Maclaurin y Residuo de Lagrange

Si `$f$` posee derivadas de todos los órdenes en un intervalo alrededor de `$a$`, su **serie de Taylor** centrada en `$a$` —y de **Maclaurin** cuando `$a = 0$`— es —Zill & Wright, Teor. 9.10.1–9.10.3—:

$$
f(x) = \sum_{k=0}^\infty \frac{f^{(k)}(a)}{k!}(x - a)^k, \qquad \text{siempre que } \lim_{n\to\infty} R_n(x) = 0.
$$

Las expansiones de Maclaurin fundamentales que todo economista debe reconocer son:

| Función | Serie de Maclaurin | Intervalo de convergencia |
| :--- | :--- | :--- |
| `$e^x$` | `$\sum_{k=0}^\infty \frac{x^k}{k!} = 1 + x + \frac{x^2}{2!} + \cdots$` | `$(-\infty, \infty)$` |
| `$\cos x$` | `$\sum_{k=0}^\infty \frac{(-1)^k x^{2k}}{(2k)!} = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$` | `$(-\infty, \infty)$` |
| `$\sin x$` | `$\sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k+1)!} = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots$` | `$(-\infty, \infty)$` |
| `$\ln(1+x)$` | `$\sum_{k=0}^\infty \frac{(-1)^k x^{k+1}}{k+1} = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$` | `$(-1, 1]$` |

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c09-taylor-cos-light.svg" alt="Aproximaciones de Maclaurin P0, P2, P4 y P10 para f(x) = cos x." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c09-taylor-cos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: aproximaciones sucesivas de Maclaurin P₀, P₂, P₄ y P₁₀ ensanchando el intervalo de ajuste sobre cos x.</figcaption>
</figure>

### Paso 2: Integrales No Elementales, Límites y la Regla del 70

Funciones como `$e^{-x^2}$` —densidad normal— o `$\sin(x^2)$` carecen de antiderivada elemental, pero sus integrales definidas se aproximan con precisión arbitraria integrando término a término su serie de Maclaurin —Zill & Wright, Ej. 6—:

$$
\int_0^1 \sin(x^2)\,dx = \int_0^1 \left(x^2 - \frac{x^6}{3!} + \frac{x^{10}}{5!} - \cdots\right)dx = \frac{1}{3} - \frac{1}{7\cdot 3!} + \frac{1}{11\cdot 5!} - \cdots \approx 0.3103.
$$

> **Intuición económica:** En finanzas, la **regla del 70** estima los años `$m$` para duplicar un capital invertido a tasa anual `$r$`: como `$(1 + r)^m = 2$`, el tiempo exacto es `$m = \frac{\ln 2}{\ln(1 + r)}$`. Aproximando `$\ln(1 + r) \approx r$` mediante el primer término de Maclaurin y `$\ln 2 \approx 0.693 \approx 0.70$`, se obtiene `$m \approx \frac{70}{100r}$` —Zill & Wright, Cap. 9 Rev. Ej. 30—.

### Paso 3: Serie Binomial y Aplicaciones Macroeconómicas

Para cualquier número real `$r$` y `$\lvert x \rvert < 1$`, la **serie del binomio** generaliza el binomio de Newton —Zill & Wright, Teor. 9.11.1—:

$$
(1 + x)^r = \sum_{k=0}^\infty \binom{r}{k} x^k = 1 + rx + \frac{r(r-1)}{2!}x^2 + \frac{r(r-1)(r-2)}{3!}x^3 + \cdots
$$

Si la función tiene forma `$(a + x)^r$`, se factoriza `$a^r$` previamente: `$\sqrt{4 + x} = 2\left(1 + \frac{x}{4}\right)^{1/2}$`, convergente para `$\lvert x \rvert < 4$`.

> **Common misconception:** Aplicar la serie binomial directamente sobre `$(4 + x)^{1/2}$` sin factorizar el `4`, o usar la expansión fuera de su radio de convergencia `$\lvert x/a \rvert < 1$`.

> **Intuición económica:** En microeconomía y teoría del crecimiento, la aproximación de segundo orden de funciones de utilidad CRRA `$U(c) = \frac{c^{1-\gamma}}{1-\gamma}$` o funciones de producción CES `$\big(\alpha K^\rho + (1-\alpha)L^\rho\big)^{1/\rho}$` alrededor del estado estacionario se obtiene directamente vía serie de Taylor o serie binomial, permitiendo linealizar dinámicamente modelos DSGE y medir aversión relativa al riesgo.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c09-taylor-utilidad-light.svg" alt="Utilidad logarítmica ln(1+c) comparada con aproximaciones lineal y cuadrática." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c09-taylor-utilidad-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: utilidad logarítmica ln(1 + c) frente a P₁(c) = c y P₂(c) = c − c²/2; la brecha |R₁(c)| captura la prima por riesgo.</figcaption>
</figure>


### Simulador Interactivo: Polinomios de Maclaurin y Error de Lagrange

Incrementa el grado $n$ del polinomio $P_n(x)$ y mueve el punto $x^*$ para ver cómo disminuye el error $|R_n(x^*)|$ dentro de $R = 1$:

<eco-lab model="taylor-maclaurin-aproximacion" layout="3"></eco-lab>

## Mini-glosario

- **Polinomio de Taylor `$P_n(x)$`**: suma parcial de grado `$n$` de la serie de Taylor que iguala valor y primeras `$n$` derivadas de `$f$` en `$a$`.
- **Residuo de Lagrange**: término de error exacto `$R_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$`.
- **Serie del binomio**: expansión de `$(1 + x)^r$` en potencias de `$x$` para cualquier exponente real `$r$` sobre `$\lvert x \rvert < 1$`.

> **What's next:** En la [Clase 10](/cursos/matematicas-iii/matematicas-iii-10-clase-10-integrales-dobles-polares-y-aplicaciones-economicas) entramos a la **Unidad 4: Cálculo Integral de Funciones en Varias Variables**, integrando sobre regiones generales y coordenadas polares con aplicaciones a probabilidad y economía.
