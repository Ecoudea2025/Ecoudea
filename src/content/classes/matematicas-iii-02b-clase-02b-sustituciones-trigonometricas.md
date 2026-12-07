---
title: "Clase 02B: Sustituciones Trigonométricas"
course: "matematicas-iii"
order: 3
classType: "clase"
description: "Eliminación de radicales cuadráticos mediante sustituciones seno, tangente y secante, restricciones angulares, completación de cuadrados y triángulos de referencia."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-2"
math: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 02A](/cursos/matematicas-iii/matematicas-iii-02a-clase-02a-potencias-e-integrales-trigonometricas) aprendimos a integrar potencias de seno, coseno, tangente y secante. Ahora aplicamos esas herramientas para resolver integrales que contienen radicales cuadráticos `$\sqrt{a^2 - x^2}$`, `$\sqrt{a^2 + x^2}$` y `$\sqrt{x^2 - a^2}$` (Zill & Wright, Sec. 7.5).

Cuando un integrando involucra distancias euclidianas, elipses, áreas circulares o funciones de utilidad con raíces cuadráticas, la sustitución algebraica simple falla si falta el factor `$2x$` afuera del radical. La **sustitución trigonométrica** reemplaza la variable `$x$` por una función trigonométrica de un ángulo `$\theta$` para transformar la diferencia o suma de cuadrados bajo la raíz en un cuadrado perfecto.

## Definición de Variables y Supuestos

- `$a > 0$`: constante real positiva que define la escala geométrica del radical.
- `$\theta$`: ángulo auxiliar restringido al intervalo donde la sustitución es biyectiva y el radical conserva signo positivo.

## Desarrollo Analítico y Visual

### Paso 1: Las Tres Sustituciones y sus Restricciones Angulares

| Radical | Sustitución | Identidad usada | Restricción de `$\theta$` | Signo del radical |
| :--- | :--- | :--- | :--- | :--- |
| `$\sqrt{a^2 - x^2}$` | `$x = a\sin\theta$`, `$dx = a\cos\theta\,d\theta$` | `$1 - \sin^2\theta = \cos^2\theta$` | `$-\frac{\pi}{2} \le \theta \le \frac{\pi}{2}$` | `$\sqrt{a^2-x^2} = a\cos\theta \ge 0$` |
| `$\sqrt{a^2 + x^2}$` | `$x = a\tan\theta$`, `$dx = a\sec^2\theta\,d\theta$` | `$1 + \tan^2\theta = \sec^2\theta$` | `$-\frac{\pi}{2} < \theta < \frac{\pi}{2}$` | `$\sqrt{a^2+x^2} = a\sec\theta > 0$` |
| `$\sqrt{x^2 - a^2}$` | `$x = a\sec\theta$`, `$dx = a\sec\theta\tan\theta\,d\theta$` | `$\sec^2\theta - 1 = \tan^2\theta$` | `$0 \le \theta < \frac{\pi}{2}$` si `$x \ge a$`; `$\pi \le \theta < \frac{3\pi}{2}$` si `$x \le -a$` | `$\sqrt{x^2-a^2} = a\tan\theta \ge 0$` |

> **Error común:** Suponer que `$\sqrt{\tan^2\theta} = \tan\theta$` sin verificar el signo cuando `$x \le -a$`. Si el intervalo de integración es negativo (como `$[-2, -1]$`), debemos elegir `$\theta \in [\pi, \frac{3\pi}{2})$` o `$(\frac{\pi}{2}, \pi]$` según corresponda para que la raíz cuadrada principal siga siendo no negativa.

### Paso 2: Ejemplos Completos y Triángulos de Referencia

**Ejemplo resuelto 1 (sustitución seno):** Evaluar `$\int \frac{\sqrt{9 - x^2}}{x^2}\,dx$`.

Aquí `$a = 3$`, por lo que elegimos `$x = 3\sin\theta$` con `$dx = 3\cos\theta\,d\theta$` y `$\sqrt{9 - x^2} = 3\cos\theta$`:

$$
\begin{align*}
\int \frac{\sqrt{9 - x^2}}{x^2}\,dx &= \int \frac{3\cos\theta}{9\sin^2\theta}(3\cos\theta\,d\theta) = \int \cot^2\theta\,d\theta \\
&= \int (\csc^2\theta - 1)\,d\theta = -\cot\theta - \theta + C.
\end{align*}
$$

Construimos el **triángulo de referencia** a partir de `$\sin\theta = \frac{x}{3}$` (cateto opuesto `$x$`, hipotenusa `$3$`, cateto adyacente `$\sqrt{9-x^2}$`), de donde `$\cot\theta = \frac{\sqrt{9 - x^2}}{x}$` y `$\theta = \arcsin\left(\frac{x}{3}\right)$`:

$$
\int \frac{\sqrt{9 - x^2}}{x^2}\,dx = -\frac{\sqrt{9 - x^2}}{x} - \arcsin\!\left(\frac{x}{3}\right) + C.
$$

**Ejemplo resuelto 2 (sustitución secante con `$x < 0$`):** Evaluar `$\int_{-2}^{-1} \frac{\sqrt{x^2 - 1}}{x}\,dx$`.

Con `$a = 1$` y `$x \in [-2, -1]$`, usamos `$x = \sec\theta$` con `$\theta \in [\pi, 3\pi/2)$`, donde `$\sec\theta < 0$` y `$\tan\theta \ge 0$`, garantizando `$\sqrt{x^2 - 1} = \tan\theta \ge 0$`. Al cambiar límites: `$x = -2 \implies \theta = \frac{4\pi}{3}$` y `$x = -1 \implies \theta = \pi$`:

$$
\begin{align*}
\int_{-2}^{-1} \frac{\sqrt{x^2 - 1}}{x}\,dx &= \int_{4\pi/3}^{\pi} \frac{\tan\theta}{\sec\theta}(\sec\theta\tan\theta\,d\theta) = \int_{4\pi/3}^{\pi} \tan^2\theta\,d\theta \\
&= \big[\tan\theta - \theta\big]_{4\pi/3}^{\pi} = (0 - \pi) - \left(\sqrt{3} - \frac{4\pi}{3}\right) = \frac{\pi}{3} - \sqrt{3} \approx -0.6848.
\end{align*}
$$

El signo negativo refleja geométricamente que `$f(x) = \frac{\sqrt{x^2 - 1}}{x} \le 0$` sobre todo el intervalo `$[-2, -1]$` (Zill & Wright, Fig. 7.5.6).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c02-triangulos-sustitucion-light.svg" alt="Tres triángulos de referencia para sustituciones trigonométricas y gráfica de f(x) = sqrt(x^2-1)/x en [-2, -1]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c02-triangulos-sustitucion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: triángulos rectángulos de referencia para las tres sustituciones (izquierda) y función f(x) = √(x²−1)/x con área negativa en [−2, −1] (derecha).</figcaption>
</figure>

### Paso 3: Completación de Cuadrados

Si el radicando es un trinomio cuadrático `$ax^2 + bx + c$` con `$b \ne 0$`, primero **completamos el cuadrado** para llevarlo a una de las tres formas canónicas.

**Ejemplo resuelto 3 (completación de cuadrados):** Evaluar `$\int \frac{dx}{\sqrt{x^2 + 4x + 8}}$`.

Completamos el cuadrado: `$x^2 + 4x + 8 = (x + 2)^2 + 4 = u^2 + 2^2$` con `$u = x + 2$`, `$du = dx$`. Aplicamos `$u = 2\tan\theta$`, `$du = 2\sec^2\theta\,d\theta$` y `$\sqrt{u^2 + 4} = 2\sec\theta$`:

$$
\begin{align*}
\int \frac{dx}{\sqrt{(x+2)^2 + 4}} &= \int \frac{2\sec^2\theta\,d\theta}{2\sec\theta} = \int \sec\theta\,d\theta \\
&= \ln\lvert \sec\theta + \tan\theta \rvert + C = \ln\left\lvert \frac{\sqrt{(x+2)^2 + 4}}{2} + \frac{x + 2}{2} \right\rvert + C \\
&= \ln\left\lvert x + 2 + \sqrt{x^2 + 4x + 8} \right\rvert + C_1.
\end{align*}
$$

> **Intuición económica:** En modelos de localización espacial (ciudad circular de radio `$R$`), calcular la distancia promedio de los consumidores al centro comercial requiere evaluar `$\int_0^R r\sqrt{R^2 - r^2}\,dr$` o integrales sobre cuerdas de radio `$\sqrt{R^2 - x^2}$`, donde las sustituciones trigonométricas entregan el costo total de transporte exacto.

## Mini-glosario

- **Triángulo de referencia**: triángulo rectángulo auxiliar construido desde la sustitución trigonométrica para regresar a la variable original `$x$`.
- **Completación de cuadrados**: reescritura algebraica de `$ax^2 + bx + c$` en la forma `$a(x - h)^2 + k$` previa a una sustitución trigonométrica.

> **Siguiente paso:** En la [Clase 03: Integración por Fracciones Parciales](/cursos/matematicas-iii/matematicas-iii-03-clase-03-integracion-por-fracciones-parciales) descompondremos funciones racionales en sumas de fracciones simples, técnica clave para modelos logísticos.
