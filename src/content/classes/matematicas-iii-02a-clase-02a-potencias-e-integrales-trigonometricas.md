---
title: "Clase 02A: Potencias e Integrales Trigonométricas"
course: "matematicas-iii"
order: 2
classType: "clase"
description: "Integrales de potencias de seno y coseno, identidades de ángulo mitad, y los tres casos de tangente y secante con ejemplos resueltos paso a paso."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-1"
math: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 01](/cursos/matematicas-iii/matematicas-iii-01-clase-01-reglas-basicas-e-integracion-por-partes) dominamos la integración por partes y los flujos cíclicos. Ahora iniciamos el estudio de integrales trigonométricas (Zill & Wright, Sec. 7.4), preparando las identidades que harán posible la sustitución trigonométrica en la siguiente clase.

En modelos de ciclos económicos, series de Fourier y fluctuaciones estacionales, aparecen productos y potencias de funciones periódicas como `$\int \sin^m x \cos^n x\,dx$` y `$\int \tan^m x \sec^n x\,dx$`. La clave no consiste en memorizar fórmulas aisladas, sino en reconocer qué factor tiene exponente impar o par para reservar un diferencial exacto `$du$`.

## Definición de Variables y Supuestos

- `$m, n \in \mathbb{Z}_{\ge 0}$`: exponentes enteros no negativos en productos trigonométricos.
- Identidad pitagórica fundamental: `$\sin^2 x + \cos^2 x = 1$`, junto con `$1 + \tan^2 x = \sec^2 x$`.
- Identidades de ángulo mitad: `$\sin^2 x = \frac{1 - \cos(2x)}{2}$` y `$\cos^2 x = \frac{1 + \cos(2x)}{2}$`.

## Desarrollo Analítico y Visual

### Paso 1: Integrales de la Forma `$\int \sin^m x \cos^n x\,dx$`

Esta familia se resuelve en dos regímenes según la paridad de `$m$` y `$n$`:

1. **Al menos un exponente es impar positivo:** se separa **un factor** del término con potencia impar para formar el diferencial (`$\cos x\,dx$` o `$\sin x\,dx$`), y el resto de potencias pares se convierte mediante `$\sin^2 x + \cos^2 x = 1$`.
   - *Por qué funciona:* al quedar un polinomio en `$u = \sin x$` o `$u = \cos x$` multiplicado por su derivada exacta, la integral se reduce a potencias elementales.

**Ejemplo resuelto (exponente impar):** Evaluar `$\int \sin^3 x \cos^2 x\,dx$`.

Como `$m = 3$` es impar, reservamos `$\sin x\,dx$` y reescribimos `$\sin^2 x = 1 - \cos^2 x$`:

$$
\begin{align*}
\int \sin^3 x \cos^2 x\,dx &= \int (1 - \cos^2 x)\cos^2 x \sin x\,dx \\
&= \int (1 - u^2) u^2 (-du) \qquad (u = \cos x, \; du = -\sin x\,dx) \\
&= \int (u^4 - u^2)\,du = \frac{u^5}{5} - \frac{u^3}{3} + C \\
&= \frac{1}{5}\cos^5 x - \frac{1}{3}\cos^3 x + C.
\end{align*}
$$

2. **Ambos exponentes `$m$` y `$n$` son pares no negativos:** ningún factor impar queda libre, por lo que aplicamos las **identidades de ángulo mitad** para reducir el grado a la mitad de forma reiterada.

**Ejemplo resuelto (ambos pares):** Calcular el área bajo `$\sin^2 x$` en `$[0, \pi]$` y hallar `$\int \sin^2 x \cos^2 x\,dx$`.

Para `$A = \int_0^\pi \sin^2 x\,dx$`:

$$
\int_0^\pi \frac{1 - \cos(2x)}{2}\,dx = \left[\frac{x}{2} - \frac{\sin(2x)}{4}\right]_0^\pi = \frac{\pi}{2} - 0 = \frac{\pi}{2}.
$$

Y para `$\int \sin^2 x \cos^2 x\,dx$`, aplicamos ángulo doble `$\sin x \cos x = \frac{1}{2}\sin(2x)$`:

$$
\begin{align*}
\int \sin^2 x \cos^2 x\,dx &= \frac{1}{4}\int \sin^2(2x)\,dx = \frac{1}{4}\int \frac{1 - \cos(4x)}{2}\,dx \\
&= \frac{1}{8}x - \frac{1}{32}\sin(4x) + C.
\end{align*}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c02a-angulo-mitad-light.svg" alt="Identidad de ángulo mitad comparando sin^2(x) y cos^2(x) alrededor de 0.5 en [0, pi]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c02a-angulo-mitad-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: identidad de ángulo mitad; tanto sin² x como cos² x oscilan simétricamente alrededor de 1/2, acumulando área π/2 en [0, π].</figcaption>
</figure>

> **Error común:** Intentar sustituir `$u = \sin x$` en `$\int \sin^2 x\,dx$` sin tener el factor `$\cos x$` en el diferencial. Cuando todos los exponentes son pares, la sustitución simple no funciona y es obligatorio usar ángulo mitad.

### Paso 2: Área entre Curvas Trigonométricas

Cuando dos potencias trigonométricas se cruzan, primero igualamos las funciones para hallar los límites de intersección (Zill & Wright, Fig. 7.4.3). Para el área encerrada entre `$y = \cos^3 x$` y `$y = \sin^3 x$` en `$[-3\pi/4, \pi/4]$`:

$$
A = \int_{-3\pi/4}^{\pi/4} \big(\cos^3 x - \sin^3 x\big)\,dx = \int_{-3\pi/4}^{\pi/4} \big[(1 - \sin^2 x)\cos x - (1 - \cos^2 x)\sin x\big]\,dx = \frac{5\sqrt{2}}{3}.
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c02-cos3-sin3-light.svg" alt="Área encerrada entre y = cos^3(x) y y = sin^3(x) en [-3pi/4, pi/4]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c02-cos3-sin3-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: región encerrada entre cos³ x y sin³ x entre los puntos de corte x = −3π/4 y x = π/4.</figcaption>
</figure>

### Paso 3: Los Tres Casos de `$\int \tan^m x \sec^n x\,dx$`

El emparejamiento diferencial se basa en `$\frac{d}{dx}(\tan x) = \sec^2 x$` y `$\frac{d}{dx}(\sec x) = \sec x \tan x$`:

| Caso | Condición | Factor reservado para `$du$` | Sustitución e identidad |
| :--- | :--- | :--- | :--- |
| **Caso 1** | `$n$` es par positivo (`$n = 2k$`) | `$\sec^2 x\,dx$` | `$u = \tan x$`, usar `$\sec^2 x = 1 + \tan^2 x$` |
| **Caso 2** | `$m$` es impar positivo y `$n \ge 1$` | `$\sec x \tan x\,dx$` | `$u = \sec x$`, usar `$\tan^2 x = \sec^2 x - 1$` |
| **Caso 3** | `$m$` es par positivo y `$n = 0$`, o `$m=0, n$` impar | Ninguna inmediata | Convertir `$\tan^2 x = \sec^2 x - 1$` o integrar por partes (`$\int \sec^3 x\,dx$`) |

**Ejemplo resuelto (Caso 1, `$n$` par):** Evaluar `$\int \tan^2 x \sec^4 x\,dx$`.

Reservamos `$\sec^2 x\,dx$` y convertimos el otro `$\sec^2 x$` en `$1 + \tan^2 x$`:

$$
\begin{align*}
\int \tan^2 x \sec^4 x\,dx &= \int \tan^2 x (1 + \tan^2 x)\sec^2 x\,dx \\
&= \int u^2(1 + u^2)\,du \qquad (u = \tan x, \; du = \sec^2 x\,dx) \\
&= \frac{1}{3}\tan^3 x + \frac{1}{5}\tan^5 x + C.
\end{align*}
$$

**Ejemplo resuelto (Caso 2, `$m$` impar y `$n \ge 1$`):** Evaluar `$\int \tan^3 x \sec^3 x\,dx$`.

Reservamos `$\sec x \tan x\,dx$` y expresamos `$\tan^2 x = \sec^2 x - 1$`:

$$
\begin{align*}
\int \tan^3 x \sec^3 x\,dx &= \int (\sec^2 x - 1)\sec^2 x (\sec x \tan x\,dx) \\
&= \int (u^4 - u^2)\,du \qquad (u = \sec x, \; du = \sec x \tan x\,dx) \\
&= \frac{1}{5}\sec^5 x - \frac{1}{3}\sec^3 x + C.
\end{align*}
$$

**Ejemplo resuelto (Caso 3, `$\int \sec^3 x\,dx$`):** Integrando por partes con `$u = \sec x$`, `$dv = \sec^2 x\,dx$` (`$du = \sec x \tan x\,dx$`, `$v = \tan x$`):

$$
\begin{align*}
\int \sec^3 x\,dx &= \sec x \tan x - \int \sec x \tan^2 x\,dx \\
&= \sec x \tan x - \int \sec x (\sec^2 x - 1)\,dx \\
&= \sec x \tan x - \int \sec^3 x\,dx + \ln\lvert \sec x + \tan x \rvert.
\end{align*}
$$

Despejando la integral cíclica:

$$
\int \sec^3 x\,dx = \frac{1}{2}\sec x \tan x + \frac{1}{2}\ln\lvert \sec x + \tan x \rvert + C.
$$

> **Intuición económica:** La integral `$\int \sec^3 x\,dx$` aparece directamente al calcular la longitud de arco de curvas de costos cuadráticas o trayectorias parabólicas de crecimiento tras aplicar una sustitución trigonométrica.

## Mini-glosario

- **Identidades de ángulo mitad**: fórmulas `$\sin^2 x = \frac{1 - \cos 2x}{2}$` y `$\cos^2 x = \frac{1 + \cos 2x}{2}$` para integrar potencias pares.
- **Integral de secante cúbica**: integral cíclica fundamental que aparece tras sustituciones trigonométricas de tipo `$\sqrt{x^2 + a^2}$`.

> **Siguiente paso:** En la [Clase 02B: Sustituciones Trigonométricas](/cursos/matematicas-iii/matematicas-iii-02b-clase-02b-sustituciones-trigonometricas) utilizaremos estas técnicas para eliminar radicales cuadráticos mediante triángulos de referencia.
