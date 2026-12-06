---
title: "Clase 08: Series Alternadas, Cociente, Raíz y Potencias"
course: "matematicas-iii"
order: 8
classType: "clase"
description: "Prueba de Leibniz para series alternadas, convergencia absoluta y condicional, criterios del cociente y la raíz, radio e intervalo de convergencia y operaciones con series de potencias."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-7"
math: true
unit: "Unidad 3: Series Infinitas"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 07](/cursos/matematicas-iii/matematicas-iii-07-clase-07-criterios-de-convergencia-para-series-positivas) evaluamos series de términos positivos. Ahora cubrimos los subtemas `3.5` a `3.8` de la Unidad 3: **series con términos de signo variable**, los criterios universales del **cociente y de la raíz**, y las **series de potencias** con sus operaciones de derivación e integración término a término —Zill & Wright, Sec. 9.6–9.9—.

## Definición de Variables y Supuestos

- `$\sum_{k=1}^\infty (-1)^{k+1} a_k$`: serie alternante con `$a_k > 0$`.
- `$\sum_{k=0}^\infty c_k (x - a)^k$`: serie de potencias centrada en `$a$`.
- `$R \ge 0$` o `$R = \infty$`: radio de convergencia de la serie de potencias.

## Desarrollo Analítico y Visual

Estudiamos la convergencia de series alternadas con su cota de error, distinguimos convergencia absoluta de condicional, aplicamos los criterios de D'Alembert y Cauchy, y calculamos intervalos de convergencia.

### Paso 1: Series Alternadas, Cota de Error y Convergencia Absoluta

Por el **teorema de la serie alternante —Leibniz—**, si `$a_k > 0$`, `$\lim_{n\to\infty} a_n = 0$` y `$0 < a_{k+1} \le a_k$`, entonces `$\sum_{k=1}^\infty (-1)^{k+1} a_k$` **converge** —Zill & Wright, Teor. 9.7.1—. Además, las sumas parciales oscilan alrededor de la suma `$S$` —Fig. 9.7.1— garantizando la cota de error:

$$
\lvert S_n - S \rvert \le a_{n+1}.
$$

Una serie arbitraria `$\sum a_k$` es **absolutamente convergente** si `$\sum \lvert a_k \rvert$` converge —lo cual implica que `$\sum a_k$` converge—; y es **condicionalmente convergente** si `$\sum a_k$` converge pero `$\sum \lvert a_k \rvert$` diverge, como la serie armónica alternante `$\sum_{k=1}^\infty \frac{(-1)^{k+1}}{k} = \ln 2$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c08-serie-alternada-light.svg" alt="Sumas parciales de la serie armónica alternada oscilando hacia ln 2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c08-serie-alternada-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: oscilación de las sumas parciales Sₙ de la serie armónica alternada alrededor de ln 2, con cota de error |Sₙ − S| ≤ aₙ₊₁.</figcaption>
</figure>

### Paso 2: Criterio del Cociente y Criterio de la Raíz

Para series con factoriales, potencias `$k$`-ésimas o signos mezclados, calculamos `$L$` mediante el **criterio del cociente —proporciones—** o el **criterio de la raíz** —Zill & Wright, Teor. 9.7.4–9.7.5—:

$$
L = \lim_{n\to\infty} \left\lvert \frac{a_{n+1}}{a_n} \right\rvert \qquad \text{o} \qquad L = \lim_{n\to\infty} \lvert a_n \rvert^{1/n}.
$$

- Si `$L < 1$`, la serie **converge absolutamente**.
- Si `$L > 1$` o `$L = \infty$`, la serie **diverge**.
- Si `$L = 1$`, la prueba **no concluye** y debe usarse otro criterio.

> **Intuición económica:** En modelos de ciclos financieros donde los flujos netos alternan entre aportes y retiros (`$(-1)^k a_k$`), la convergencia absoluta garantiza que el valor presente del portafolio es invariante ante reordenamientos de fechas de liquidación, mientras que la convergencia condicional depende críticamente del orden temporal.

### Paso 3: Series de Potencias, Radio e Intervalo de Convergencia

Al aplicar el criterio del cociente a `$\sum_{k=0}^\infty c_k(x - a)^k$`, existen solo tres posibilidades —Zill & Wright, Teor. 9.8.1—: converge únicamente en `$x = a$` (`$R = 0$`), converge en todo `$\mathbb{R}$` (`$R = \infty$`), o converge absolutamente en `$(a - R, a + R)$` con `$R > 0$`.

> **Common misconception:** Dejar el intervalo de convergencia abierto `$(a - R, a + R)$` sin evaluar los extremos `$x = a - R$` y `$x = a + R$`. El criterio del cociente siempre da `$L = 1$` en los extremos, por lo que es obligatorio sustituir ambos valores y analizarlos con series `$p$`, comparación o Leibniz.

Hallemos el intervalo de convergencia de `$\sum_{k=1}^\infty \frac{(x - 5)^k}{k 3^k}$` —Zill & Wright, Ej. 4, Fig. 9.8.3—:

$$
\lim_{n\to\infty} \left\lvert \frac{(x-5)^{n+1}}{(n+1)3^{n+1}} \cdot \frac{n 3^n}{(x-5)^n} \right\rvert = \frac{\lvert x - 5 \rvert}{3} < 1 \implies \lvert x - 5 \rvert < 3 \implies 2 < x < 8.
$$

En `$x = 2$` resulta `$\sum_{k=1}^\infty \frac{(-1)^k}{k}$` —converge por Leibniz—; en `$x = 8$` resulta `$\sum_{k=1}^\infty \frac{1}{k}$` —armónica divergente—. Así, el intervalo de convergencia es `$[2, 8)$` con radio `$R = 3$`.

### Paso 4: Operaciones sobre Series de Potencias

Dentro de `$(a - R, a + R)$`, una serie de potencias `$f(x) = \sum_{k=0}^\infty c_k(x - a)^k$` puede **derivarse e integrarse término a término** conservando el mismo radio `$R$` —aunque los extremos pueden perder o ganar convergencia, Zill & Wright, Teor. 9.9.1–9.9.2—. Partiendo de la serie geométrica `$\frac{1}{1+t} = \sum_{k=0}^\infty (-1)^k t^k$` para `$\lvert t \rvert < 1$` e integrando de `$0$` a `$x$` se obtiene:

$$
\ln(1 + x) = \int_0^x \frac{dt}{1 + t} = \sum_{k=0}^\infty \frac{(-1)^k}{k+1} x^{k+1} = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots, \qquad x \in (-1, 1].
$$

> **Intuición económica:** La expansión `$\ln(1 + r) = r - \frac{r^2}{2} + \frac{r^3}{3} - \cdots$` justifica por qué para tasas de interés bajas `$r \ll 1$`, la tasa continua equivalente `$\ln(1 + r)$` coincide en primer orden con `$r$` y tiene un sesgo cuadrático `$-\frac{r^2}{2}$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c08-radio-potencias-light.svg" alt="Intervalo de convergencia [2, 8) y sumas parciales de 1/(1-x)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c08-radio-potencias-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: intervalo de convergencia [2, 8) con centro a = 5 y radio R = 3 (izquierda), y convergencia de Taylor de 1/(1−x) en |x| < 1 (derecha).</figcaption>
</figure>

## Mini-glosario

- **Convergencia absoluta**: propiedad de `$\sum a_k$` cuando `$\sum \lvert a_k \rvert$` también converge.
- **Radio de convergencia `$R$`**: semiancho del intervalo alrededor de `$a$` donde la serie de potencias converge absolutamente.
- **Integración término a término**: antiderivación de cada monomio `$c_k(x - a)^k$` conservando el radio `$R$` de la serie original.

> **What's next:** En la [Clase 09](/cursos/matematicas-iii/matematicas-iii-09-clase-09-series-de-taylor-maclaurin-y-serie-binomial) cerramos la Unidad 3 con **series de Taylor y Maclaurin**, el **residuo de Lagrange** y la **serie binomial**.
