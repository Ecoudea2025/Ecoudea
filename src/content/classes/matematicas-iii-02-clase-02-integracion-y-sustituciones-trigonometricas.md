---
title: "Clase 02: Integrales y Sustituciones Trigonométricas"
course: "matematicas-iii"
order: 2
classType: "clase"
description: "Potencias de funciones trigonométricas, identidades de ángulo mitad y sustituciones trigonométricas para radicales cuadráticos."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-1"
math: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 01](/cursos/matematicas-iii/matematicas-iii-01-clase-01-reglas-basicas-e-integracion-por-partes) dominamos la integración por partes. Ahora avanzamos a los subtemas `1.3` y `1.4` de la Unidad 1: **integrales trigonométricas** y **sustituciones trigonométricas**, indispensables para evaluar integrales con radicales cuadráticos como `$\sqrt{a^2 - u^2}$` y `$\sqrt{a^2 + u^2}$` (Zill & Wright, Sec. 7.4–7.5).

## Definición de Variables y Supuestos

- `$m, n \in \mathbb{Z}^+$`: exponentes de funciones trigonométricas en productos.
- `$a > 0$`: constante positiva en formas radicales cuadráticas.
- `$\theta$`: ángulo agudo auxiliar en el triángulo rectángulo de referencia.

## Desarrollo Analítico y Visual

Clasificamos los casos de potencias trigonométricas y construimos las tres sustituciones trigonométricas estándar junto con sus triángulos de retorno a la variable original.

### Paso 1: Potencias de Seno, Coseno, Tangente y Secante

Para `$\int \sin^m x \cos^n x\,dx$` distinguimos dos estrategias (Zill & Wright, Sec. 7.4):

1. **Al menos un exponente impar**: se separa un factor `$\sin x\,dx$` o `$\cos x\,dx$` como diferencial y se convierte el resto usando `$\sin^2 x + \cos^2 x = 1$`.
2. **Ambos exponentes pares no negativos**: se reduce el grado mediante las identidades de ángulo mitad `$\sin^2 x = \frac{1}{2}(1 - \cos 2x)$` y `$\cos^2 x = \frac{1}{2}(1 + \cos 2x)$`.

Para `$\int \tan^m x \sec^n x\,dx$`, si `$n$` es par se reserva `$\sec^2 x\,dx$` para `$u = \tan x$`; si `$m$` es impar se reserva `$\sec x \tan x\,dx$` para `$u = \sec x$`; y si `$m$` es par con `$n$` impar se convierte todo a secantes y se integra por partes como `$\int \sec^3 x\,dx$`.

> **Intuición económica:** En series de tiempo económicas con estacionalidad semestral o anual —modeladas con combinaciones de `$\sin(\omega t)$` y `$\cos(\omega t)$`—, la varianza acumulada y la ortogonalidad de armónicos dependen directamente de integrar productos `$\sin(mx)\cos(nx)$` y potencias pares.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c02-cos3-sin3-light.svg" alt="Área encerrada entre y = cos^3(x) y y = sin^3(x) en [-3pi/4, pi/4]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c02-cos3-sin3-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: región encerrada entre cos³ x y sin³ x entre los puntos de corte x = −3π/4 y x = π/4.</figcaption>
</figure>

### Paso 2: Las Tres Sustituciones Trigonométricas

Cuando el integrando contiene potencias enteras de `$\sqrt{a^2 - u^2}$`, `$\sqrt{a^2 + u^2}$` o `$\sqrt{u^2 - a^2}$`, eliminamos el radical usando identidades pitagóricas (Zill & Wright, Sec. 7.5, Fig. 7.5.1):

| Forma en el integrando | Sustitución | Restricción de `$\theta$` | Simplificación del radical |
| :--- | :--- | :--- | :--- |
| `$\sqrt{a^2 - u^2}$` | `$u = a\sin\theta$` | `$-\frac{\pi}{2} \le \theta \le \frac{\pi}{2}$` | `$a\cos\theta$` |
| `$\sqrt{a^2 + u^2}$` | `$u = a\tan\theta$` | `$-\frac{\pi}{2} < \theta < \frac{\pi}{2}$` | `$a\sec\theta$` |
| `$\sqrt{u^2 - a^2}$` | `$u = a\sec\theta$` | `$0 \le \theta < \frac{\pi}{2}$` o `$\frac{\pi}{2} < \theta \le \pi$` | `$a\lvert \tan\theta \rvert$` |

> **Common misconception:** Olvidar el signo de `$\tan\theta$` al evaluar integrales definidas con `$\sqrt{u^2 - a^2}$` en intervalos negativos como `$[-2, -1]$`. En `$\frac{\pi}{2} < \theta \le \pi$`, `$\tan\theta \le 0$`, por lo que `$\sqrt{\tan^2\theta} = \lvert \tan\theta \rvert = -\tan\theta$` (Zill & Wright, Ej. 6, Fig. 7.5.6).

### Paso 3: Triángulo de Referencia y Completación de Cuadrados

Evaluemos `$\int \frac{dx}{(x^2 + 8x + 25)^{3/2}}$` completando primero el cuadrado: `$x^2 + 8x + 25 = (x + 4)^2 + 3^2$`. Tomando `$x + 4 = 3\tan\theta$` y `$dx = 3\sec^2\theta\,d\theta$`:

$$
\begin{align*}
\int \frac{dx}{\big[(x+4)^2 + 9\big]^{3/2}} &= \int \frac{3\sec^2\theta\,d\theta}{(9\sec^2\theta)^{3/2}} = \frac{1}{9}\int \cos\theta\,d\theta \\
&= \frac{1}{9}\sin\theta + C = \frac{x + 4}{9\sqrt{x^2 + 8x + 25}} + C.
\end{align*}
$$

El retorno desde `$\sin\theta$` se lee directamente en el triángulo rectángulo con cateto opuesto `$x + 4$`, cateto adyacente `$3$` e hipotenusa `$\sqrt{(x+4)^2 + 9}$`.

> **Intuición económica:** En modelos de economía espacial —como el área de mercado circular de un productor o la distancia euclidiana promedio desde un centro urbano—, las fronteras `$y = \sqrt{R^2 - x^2}$` generan integrales del tipo `$\int \sqrt{R^2 - x^2}\,dx$` cuya resolución exacta exige sustitución trigonométrica seno.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c02-triangulos-sustitucion-light.svg" alt="Tres triángulos de sustitución trigonométrica y gráfica de sqrt(x^2-1)/x." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c02-triangulos-sustitucion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: triángulos rectángulos de referencia para sustituciones trigonométricas (izquierda) y función f(x) = √(x²−1)/x con área negativa en [−2, −1] (derecha).</figcaption>
</figure>

## Mini-glosario

- **Identidad de ángulo mitad**: fórmula `$\sin^2 x = \frac{1-\cos 2x}{2}$` o `$\cos^2 x = \frac{1+\cos 2x}{2}$` que reduce potencias pares a grado uno.
- **Triángulo de referencia**: triángulo rectángulo auxiliar que traduce cualquier función trigonométrica de `$\theta$` de vuelta a expresiones algebraicas en `$x$`.

> **What's next:** En la [Clase 03](/cursos/matematicas-iii/matematicas-iii-03-clase-03-integracion-por-fracciones-parciales) estudiaremos la descomposición en **fracciones parciales** para integrar cualquier función racional propia o impropia.
