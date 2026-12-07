---
title: "Práctica 03: Parcial 3 —Sucesiones y Series de Potencias—"
course: "matematicas-iii"
order: 18
classType: "practica"
math: true
description: "Simulacro del Parcial 3: sucesiones, series geométrica y telescópica, criterios de convergencia, series alternadas y series de potencias."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-iii-8"
exam_patterns:
  - "Elección estratégica del criterio óptimo de convergencia para series numéricas"
  - "Cálculo exacto de suma en series geométricas, telescópicas y multiplicador"
  - "Determinación de radio e intervalo de convergencia evaluando ambos extremos"
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre la **Unidad 3, temas 1 a 8** —30%, Semana 12—: sucesiones, series geométrica y telescópica, criterio de la integral, comparación, alternadas, cociente, raíz y operaciones sobre series de potencias.

### Ejercicio Modelo Resuelto (Intervalo de Convergencia Completo)

Determine el radio e intervalo de convergencia de `$\sum_{k=1}^\infty \frac{(-1)^k (x + 2)^k}{k 4^k}$`.

1. **Criterio del cociente**: `$\lim_{n\to\infty} \left\lvert \frac{(x+2)^{n+1}}{(n+1)4^{n+1}} \cdot \frac{n 4^n}{(x+2)^n} \right\rvert = \frac{\lvert x + 2 \rvert}{4} < 1 \implies \lvert x + 2 \rvert < 4 \implies -6 < x < 2$`, con `$R = 4$`.
2. **Extremo izquierdo `$x = -6$`**: `$\sum_{k=1}^\infty \frac{(-1)^k (-4)^k}{k 4^k} = \sum_{k=1}^\infty \frac{1}{k}$` —armónica divergente—.
3. **Extremo derecho `$x = 2$`**: `$\sum_{k=1}^\infty \frac{(-1)^k 4^k}{k 4^k} = \sum_{k=1}^\infty \frac{(-1)^k}{k}$` —armónica alternante convergente—.
4. **Conclusión**: el intervalo de convergencia es `$(-6, 2]$`.

> **Consejo de parcial:** Nunca concluyas que una serie converge solo porque `$\lim_{n\to\infty} a_n = 0$`, ni omitas probar los extremos del intervalo de convergencia cuando `$0 < R < \infty$`.

## Problemas Propuestos

Resuelve cada ejercicio identificando explícitamente el criterio aplicado y justificando sus hipótesis antes de consultar el solucionario.

### Problema 1: Sucesiones Recursivas y Serie Telescópica

Demuestre que `$\{a_n\}$` definida por `$a_1 = 1$`, `$a_{n+1} = \frac{1}{3}a_n + 4$` converge y halle su límite. Luego calcule la suma exacta de `$\sum_{k=1}^\infty \frac{2}{k(k + 2)}$`.

### Problema 2: Batería de Criterios de Convergencia

Clasifique cada serie como **absolutamente convergente**, **condicionalmente convergente** o **divergente**:
1. `$\sum_{k=1}^\infty \frac{k^2 + 1}{k^3 + 2k + 5}$`
2. `$\sum_{k=1}^\infty \frac{(-1)^{k+1} \sqrt{k}}{k + 1}$`
3. `$\sum_{k=1}^\infty \frac{k!}{e^{k^2}}$`

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p03-alternada-k2-light.svg" alt="Sumas parciales alternantes de (-1)^(k+1)/k^2 convergiendo a pi^2/12." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p03-alternada-k2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: convergencia oscilante de las sumas parciales Sₙ de ∑ (−1)^(k+1)/k² hacia π²/12 ≈ 0.8225.</figcaption>
</figure>

### Problema 3: Radio, Intervalo de Convergencia y Multiplicador Económico

Halle el intervalo de convergencia de `$\sum_{k=0}^\infty \frac{k + 1}{2^k}(x - 1)^k$`. Además, si una economía tiene propensión marginal a consumir `$c = 0.75$` y tasa impositiva sobre el ingreso `$t = 0.20$`, halle el incremento total del PIB ante `$\Delta G = 50$` usando una serie geométrica.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p03-intervalo-multiplicador-light.svg" alt="Intervalo de convergencia (-1, 3) y convergencia del multiplicador 50(0.6)^k." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p03-intervalo-multiplicador-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: intervalo abierto (−1, 3) con R = 2 (arriba) y convergencia de la serie geométrica del multiplicador hacia S = 125 (abajo).</figcaption>
</figure>

### Problema 4: Representación en Serie de Potencias por Integración

A partir de `$\frac{1}{1 + x^2} = \sum_{k=0}^\infty (-1)^k x^{2k}$` para `$\lvert x \rvert < 1$`, obtenga la serie de potencias de `$\arctan x$` y úsela para aproximar `$\int_0^{0.5} \arctan x\,dx$` con error menor que `$10^{-3}$`.

### Problema 5: Verdadero, Falso o Incierto (V/F/I) sobre Convergencia

Determine si cada afirmación es verdadera (V) o falsa (F) y justifique:
1. Si `$\lim_{k\to\infty} a_k = 0$`, entonces `$\sum_{k=1}^\infty a_k$` necesariamente converge.
2. Si `$\sum_{k=1}^\infty a_k$` converge absolutamente, entonces `$\sum_{k=1}^\infty a_k^2$` también converge.

### Problema 6: Criterio de la Integral y Comparación del Límite

Determine la convergencia de: (a) `$\sum_{k=2}^\infty \frac{1}{k(\ln k)^2}$` y (b) `$\sum_{k=1}^\infty \frac{\sqrt{k^2 + 1}}{k^3 + 2}$`.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: Por inducción `$0 < a_n < 6$` y `$a_{n+1} - a_n = 4 - \frac{2}{3}a_n > 0$`, luego es creciente y acotada superiormente por `6`; por el teorema de convergencia monótona converge a `$L = \frac{1}{3}L + 4 \implies L = 6$`. Para la serie telescópica: `$\frac{2}{k(k+2)} = \frac{1}{k} - \frac{1}{k+2}$`, luego `$S_n = 1 + \frac{1}{2} - \frac{1}{n+1} - \frac{1}{n+2} \to \frac{3}{2}$`.
- **Problema 2**:
  1. Comparación del límite con `$\sum \frac{1}{k}$` da límite `1`, luego **diverge**.
  2. La serie de valores absolutos se comporta como `$\sum \frac{1}{k^{1/2}}$` —diverge—; sin embargo, `$a_n = \frac{\sqrt{n}}{n+1} \to 0$` y decrece para `$n \ge 2$`, luego por Leibniz **converge condicionalmente**.
  3. Por criterio del cociente: `$\lim_{n\to\infty} \frac{(n+1)!}{e^{(n+1)^2}} \cdot \frac{e^{n^2}}{n!} = \lim_{n\to\infty} \frac{n+1}{e^{2n+1}} = 0 < 1$`, luego **converge absolutamente**.
- **Problema 3**: Por cociente, `$\frac{\lvert x - 1 \rvert}{2} < 1 \implies (-1, 3)$` con `$R = 2$`. En `$x = -1$` y `$x = 3$` el término general es `$\pm(k + 1)$`, que no tiende a `0`, por lo que diverge en ambos extremos; intervalo `$(-1, 3)$`. En el modelo económico, la propensión efectiva al gasto es `$r = c(1 - t) = 0.75(0.80) = 0.60$`, luego `$\Delta Y = \sum_{k=0}^\infty 50(0.60)^k = \frac{50}{1 - 0.60} = 125$`.
- **Problema 4**: Integrando término a término desde `0` hasta `$x$` se obtiene `$\arctan x = \sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{2k+1}$`. Integrando nuevamente en `$[0, 0.5]$`: `$\sum_{k=0}^\infty \frac{(-1)^k (0.5)^{2k+2}}{(2k+1)(2k+2)}$`. El término `$k = 0$` es `$\frac{0.25}{2} = 0.125$` y el término `$k = 1$` tiene magnitud `$\frac{0.0625}{12} \approx 0.0052$`, mientras `$k = 2$` vale `$\frac{0.5^6}{30} \approx 0.00052 < 10^{-3}$`, luego `$S_1 = 0.125 - 0.0052 = 0.1198$` cumple la precisión pedida.
- **Problema 5**:
  1. **Falso:** contraejemplo clásico, la serie armónica `$\sum \frac{1}{k}$` tiene `$\lim \frac{1}{k} = 0$` pero diverge.
  2. **Verdadero:** si `$\sum \lvert a_k \rvert$` converge, entonces `$\lvert a_k \rvert \to 0$`, por lo que `$\lvert a_k \rvert < 1$` para `$k$` grande y `$0 \le a_k^2 \le \lvert a_k \rvert$`, convergiendo por comparación directa.
- **Problema 6**:
  - (a) Por criterio de la integral con `$u = \ln x$`: `$\int_2^\infty \frac{dx}{x(\ln x)^2} = \big[-\frac{1}{\ln x}\big]_2^\infty = \frac{1}{\ln 2}$`, luego **converge**.
  - (b) Comparación del límite con `$\sum \frac{1}{k^2}$` (`$p = 2 > 1$`): `$\lim \frac{k^2\sqrt{k^2+1}}{k^3+2} = 1 > 0$`, luego **converge**.

> **Errores frecuentes:** Aplicar la prueba de la razón o raíz a una serie `$p$` donde siempre da `$L = 1$`, u olvidar el factor `$(1 - t)$` al calcular la razón común del multiplicador keynesiano con impuestos.

## Ejercicios Reto Adicionales

### Reto 1: Criterio de la Raíz con Potencia Cuadrática
Determine si `$\sum_{k=1}^\infty \left(\frac{k}{k + 1}\right)^{k^2}$` converge o diverge usando el criterio de la raíz.

### Reto 2: Serie de Potencias con Extremos Mixtos
Halle el radio e intervalo de convergencia completo de `$\sum_{k=1}^\infty \frac{(-1)^k (x + 2)^k}{k \cdot 4^k}$`.

### Solucionario de Retos
- **Reto 1**: `$\lim_{k\to\infty} \sqrt[k]{\left(\frac{k}{k+1}\right)^{k^2}} = \lim_{k\to\infty} \left(1 + \frac{1}{k}\right)^{-k} = e^{-1} < 1$`, por lo tanto **converge**.
- **Reto 2**: Por cociente, `$\frac{\lvert x+2 \rvert}{4} < 1 \implies (-6, 2)$`, `$R = 4$`. En `$x = -6$`: `$\sum \frac{(-1)^k (-4)^k}{k \cdot 4^k} = \sum \frac{1}{k}$` (diverge). En `$x = 2$`: `$\sum \frac{(-1)^k}{k}$` (converge por Leibniz). Intervalo final: `$(-6, 2]$`.
