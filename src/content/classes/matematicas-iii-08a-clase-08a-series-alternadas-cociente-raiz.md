---
title: "Clase 08A: Series Alternadas, Cociente y Raíz"
course: "matematicas-iii"
order: 11
classType: "clase"
description: "Criterio de Leibniz y cota de error para series alternadas, convergencia absoluta frente a condicional y pruebas del cociente y la raíz."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-7"
math: true
unit: "Unidad 3: Series Infinitas"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 07](/cursos/matematicas-iii/matematicas-iii-07-clase-07-criterios-de-convergencia-para-series-positivas) analizamos series de términos positivos. Ahora incorporamos series con signos alternados, factoriales y potencias `$n$`-ésimas (Zill & Wright, Sec. 9.6 y 9.7).

En evaluación financiera y análisis de balances, los flujos de caja de proyectos no convencionales alternan ingresos y egresos (`$+ , - , + , -$`), y la convergencia de un valor presente depende tanto de la magnitud decreciente de los flujos como de la cancelación entre signos opuestos.

## Definición de Variables y Supuestos

- `$\sum_{k=1}^\infty (-1)^{k+1} a_k$` con `$a_k > 0$`: serie alternada estándar.
- `$\lvert S_n - S \rvert$`: error absoluto al truncar la serie en la `$n$`-ésima suma parcial.

## Desarrollo Analítico y Visual

### Paso 1: Prueba de Leibniz y Cota de Error

Una serie alternada `$\sum_{k=1}^\infty (-1)^{k+1} a_k$` (`$a_k > 0$`) **converge** si satisface simultáneamente dos condiciones:
1. Monotonía decreciente: `$a_{k+1} \le a_k$` para todo `$k$` suficientemente grande.
2. Límite nulo: `$\lim_{k\to\infty} a_k = 0$`.

Además, si ambas condiciones se cumplen, el error cometido al aproximar la suma total `$S$` por `$S_n$` nunca supera el valor absoluto del primer término omitido:

$$
\lvert S_n - S \rvert \le a_{n+1}.
$$

**Ejemplo resuelto 1 (serie armónica alternada y cota de error):** Analizar `$\sum_{k=1}^\infty \frac{(-1)^{k+1}}{k}$` y hallar cuántos términos garantizan un error menor a `$0.01$`.

Con `$a_k = \frac{1}{k} > 0$`: (1) `$\frac{1}{k+1} < \frac{1}{k}$` (decreciente) y (2) `$\lim_{k\to\infty} \frac{1}{k} = 0$`. Por Leibniz, la serie converge (su suma exacta es `$\ln 2 \approx 0.6931$`). Para garantizar `$\lvert S_n - S \rvert \le a_{n+1} = \frac{1}{n+1} < 0.01$`, basta `$n + 1 > 100 \implies n \ge 100$` términos.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c08-serie-alternada-light.svg" alt="Sumas parciales de la serie armónica alternada oscilando hacia ln 2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c08-serie-alternada-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: oscilación de las sumas parciales Sₙ de la serie armónica alternada alrededor de ln 2, con cota de error |Sₙ − S| ≤ aₙ₊₁.</figcaption>
</figure>

### Paso 2: Convergencia Absoluta frente a Condicional

- `$\sum a_k$` es **absolutamente convergente** si `$\sum \lvert a_k \rvert$` converge. Toda serie absolutamente convergente es convergente (y su suma no cambia si se reordenan sus términos).
- `$\sum a_k$` es **condicionalmente convergente** si `$\sum a_k$` converge pero `$\sum \lvert a_k \rvert$` diverge.

**Ejemplo resuelto 2 (contraste directo):**
- `$\sum_{k=1}^\infty \frac{(-1)^{k+1}}{k^2}$` es **absolutamente convergente**, pues `$\sum \frac{1}{k^2}$` es una serie `$p$` con `$p = 2 > 1$`.
- `$\sum_{k=1}^\infty \frac{(-1)^{k+1}}{k}$` es **condicionalmente convergente**, pues converge por Leibniz mientras que `$\sum \frac{1}{k}$` (armónica) diverge.

> **Error común:** Concluir que una serie diverge automáticamente si la prueba de Leibniz falla porque `$a_{k+1} \le a_k$` no se cumple; la divergencia solo está garantizada por el criterio del término `$n$`-ésimo si `$\lim a_k \ne 0$`.

### Paso 3: Criterios del Cociente y de la Raíz

Son las herramientas más eficaces para series con factoriales `$k!$` o potencias `$k$`-ésimas:

- **Criterio del Cociente (D'Alembert):** sea `$L = \lim_{k\to\infty} \left\lvert \frac{a_{k+1}}{a_k} \right\rvert$`.
- **Criterio de la Raíz (Cauchy):** sea `$L = \lim_{k\to\infty} \sqrt[k]{\lvert a_k \rvert}$`.

En ambos criterios:
- Si `$L < 1$`, la serie **converge absolutamente**.
- Si `$L > 1$` o `$L = \infty$`, la serie **diverge**.
- Si `$L = 1$`, el criterio **no concluye** (usar otro criterio, como `$p$`-series o comparación).

**Ejemplo resuelto 3 (Criterio del Cociente con factoriales):** Evaluar `$\sum_{k=1}^\infty \frac{k^2 2^k}{k!}$`.

$$
L = \lim_{k\to\infty} \left\lvert \frac{(k+1)^2 2^{k+1}}{(k+1)!} \cdot \frac{k!}{k^2 2^k} \right\rvert = \lim_{k\to\infty} \frac{2}{k+1}\left(\frac{k+1}{k}\right)^2 = 0 \cdot 1 = 0 < 1.
$$

Por el criterio del cociente, la serie **converge absolutamente**.

**Ejemplo resuelto 4 (Criterio de la Raíz):** Evaluar `$\sum_{k=1}^\infty \left(\frac{2k + 1}{3k + 4}\right)^k$`.

$$
L = \lim_{k\to\infty} \sqrt[k]{\left(\frac{2k + 1}{3k + 4}\right)^k} = \lim_{k\to\infty} \frac{2k + 1}{3k + 4} = \frac{2}{3} < 1.
$$

Por el criterio de la raíz, la serie **converge absolutamente**.

> **Intuición económica:** El criterio del cociente mide la razón límite entre dos períodos consecutivos de un flujo. Si dicha razón es estrictamente menor que `1`, el crecimiento del numerador no logra compensar el descuento o amortiguación factorial del denominador.

## Mini-glosario

- **Convergencia absoluta**: propiedad de una serie cuya suma de valores absolutos `$\sum \lvert a_k \rvert$` converge.
- **Convergencia condicional**: convergencia que depende exclusivamente de la cancelación entre signos positivos y negativos.

> **Siguiente paso:** En la [Clase 08B: Series de Potencias y Operaciones Término a Término](/cursos/matematicas-iii/matematicas-iii-08b-clase-08b-series-de-potencias-y-operaciones-termino-a-termino) aplicaremos el cociente y la raíz para hallar el radio e intervalo de convergencia de series funcionales.
