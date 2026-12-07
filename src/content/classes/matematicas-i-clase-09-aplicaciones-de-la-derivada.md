---
title: "Clase 09: Aplicaciones de la Derivada: Análisis y Optimización"
course: "matematicas-i"
order: 14
classType: "clase"
description: "Razones relacionadas, extremos, Teorema del Valor Medio, L'Hôpital, concavidad, optimización, diferenciales y Newton."
math: true
unit: "Unidad 5: La Derivada y sus Aplicaciones"
conceptos: ["Teorema del Valor Medio", "Regla de L'Hôpital", "Concavidad e inflexión", "Método de Newton"]
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 08](/cursos/matematicas-i/matematicas-i-clase-08-la-derivada-y-reglas) construimos el repertorio técnico para calcular `$f'(x)$` y `$f''(x)$`. En esta clase cerramos el ciclo del cálculo diferencial usando esas derivadas para **interpretar el movimiento, trazar curvas exactas, levantar indeterminaciones complejas y resolver problemas de optimización** (Zill & Wright, 2011).

En economía y administración, casi toda decisión racional se formula como la búsqueda de un extremo bajo restricciones: maximizar el beneficio de una firma, minimizar el costo de un envase o del cercado de un terreno, o aproximar el impacto de un choque pequeño en una variable mediante diferenciales.

## Definición de Variables y Supuestos

- `$s(t), v(t) = s'(t), a(t) = v'(t)$`: posición, velocidad y aceleración en movimiento rectilíneo.
- `$c \in \text{Dom}(f)$`: **número crítico** donde `$f'(c) = 0$` o `$f'(c)$` no existe.
- `$L(x) = f(a) + f'(a)(x - a)$`: **linealización** o aproximación lineal local de `$f$` en `$a$`.
- `$\Delta y, dy = f'(x)\,dx$`: incremento exacto frente a diferencial de la variable dependiente.
- `$x_n$`: sucesión de aproximaciones generadas por el método de Newton-Raphson.

## Desarrollo Analítico y Visual

Aplicamos las herramientas del cálculo diferencial al movimiento, las tasas acopladas, el trazado completo de curvas, la optimización económica y la aproximación numérica.

### Paso 1: Movimiento Rectilíneo y Razones de Cambio Relacionadas

En movimiento rectilíneo, un objeto **acelera** cuando `$v(t)$` y `$a(t)$` tienen el **mismo signo** y **desacelera** cuando tienen **signos opuestos**. De forma más general, si varias cantidades cambian con el tiempo `$t$` y están ligadas por una ecuación geométrica o física, al derivar implícitamente respecto a `$t$` se obtiene una ecuación de **razones relacionadas**.

Por ejemplo, en un globo esférico de volumen `$V = \frac{4}{3}\pi r^3$`, derivar respecto a `$t$` vincula ambas tasas mediante `$\frac{dV}{dt} = 4\pi r^2 \frac{dr}{dt}$`. Si se conoce `$\frac{dV}{dt}$` y el radio instantáneo `$r$`, queda determinada la tasa de expansión del radio.

### Paso 2: Extremos, Teorema de Rolle y Teorema del Valor Medio

Un **extremo absoluto** de `$f$` es su valor mayor o menor en todo el dominio. Si `$f$` es continua sobre un intervalo cerrado `$[a, b]$`, el **Teorema del Valor Extremo** garantiza que alcanza tanto un máximo absoluto como un mínimo absoluto, los cuales ocurren exclusivamente en los **puntos frontera** `$a, b$` o en un **número crítico** `$c \in (a, b)$` (donde `$f'(c) = 0$` o `$f'(c)$` no existe).

Si `$f$` es continua en `$[a, b]$` y diferenciable en `$(a, b)$`, el **Teorema del Valor Medio (TVM)** asegura que existe al menos un `$c \in (a, b)$` donde la tangente es paralela a la secante extrema:

$$
f'(c) = \frac{f(b) - f(a)}{b - a} \tag{M1-9.1}
$$

El caso particular `$f(a) = f(b) = 0$` (con `$f'(c) = 0$`) corresponde al **Teorema de Rolle**. Del TVM se deduce la prueba fundamental de monotonía: `$f'(x) > 0$` implica `$f$` creciente y `$f'(x) < 0$` implica `$f$` decreciente.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/tvm-extremos-light.svg" alt="Ilustración del Teorema del Valor Medio con recta secante y tangentes paralelas en c₁ y c₂." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/tvm-extremos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Teorema del Valor Medio: existen puntos interiores donde la tangente es paralela a la secante.</figcaption>
</figure>

### Paso 3: Regla de L'Hôpital para Formas Indeterminadas

Si `$\lim_{x \to a} \frac{f(x)}{g(x)}$` presenta la forma indeterminada `$0/0$` o `$\infty/\infty$` y `$\lim_{x \to a} \frac{f'(x)}{g'(x)}$` existe (o es `$\pm\infty$`), entonces:

$$
\lim_{x \to a} \frac{f(x)}{g(x)} = \lim_{x \to a} \frac{f'(x)}{g'(x)} \tag{M1-9.2}
$$

Las otras cinco indeterminaciones ($\infty - \infty$, $0 \cdot \infty$, $0^0$, $\infty^0$, $1^\infty$) se reducen a `$0/0$` o `$\infty/\infty$` mediante denominador común, reescritura `$f \cdot g = f / (1/g)$` o tomando logaritmo natural `$\ln y = g(x) \ln f(x)$`.

> **Error común:** Aplicar la regla del cociente dentro de L'Hôpital. L'Hôpital exige el **cociente de las derivadas** `$f'(x)/g'(x)$`, nunca la derivada del cociente; además, está prohibido aplicarla si el límite original no es indeterminado (por ejemplo, `$\frac{\cos x}{x}$` en `$x \to 0$` es `$1/0$`, no `$0/0$`).

### Paso 4: Criterios de la Primera y Segunda Derivada y Concavidad

Para clasificar un número crítico `$c$` y trazar la gráfica completa de `$f$` disponemos de dos pruebas complementarias:

| Criterio | Condición Analítica en `$c$` | Conclusión Geométrica |
| :--- | :--- | :--- |
| Primera derivada | `$f'$` cambia de `$+$` a `$-$` (o de `$-$` a `$+$`) en `$c$` | Máximo relativo (o mínimo relativo) |
| Primera derivada | `$f'$` conserva el mismo signo a ambos lados de `$c$` | No hay extremo relativo |
| Segunda derivada | `$f'(c) = 0$` y `$f''(c) < 0$` (o `$f''(c) > 0$`) | Máximo relativo (o mínimo relativo) |
| Segunda derivada | `$f'(c) = 0$` y `$f''(c) = 0$` | Prueba no concluyente; usar primera derivada |

Si `$f''(x) > 0$` sobre un intervalo, las pendientes crecen y la gráfica es **cóncava hacia arriba**; si `$f''(x) < 0$`, es **cóncava hacia abajo**. Un punto `$(c, f(c))$` donde existe recta tangente y cambia la concavidad se denomina **punto de inflexión** (requiere `$f''(c) = 0$` o `$f''(c)$` inexistente).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/concavidad-inflexion-light.svg" alt="Curva en forma de S con región cóncava hacia abajo (f'' < 0) y cóncava hacia arriba (f'' > 0) separadas en el punto de inflexión." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/concavidad-inflexion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: cambio de concavidad en el punto de inflexión (c, f(c)).</figcaption>
</figure>

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/signo-derivadas-alineado-light.svg" alt="Panel triple alineado verticalmente de f(x), f'(x) y f''(x) mostrando la correspondencia entre extremos, inflexión y signos." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/signo-derivadas-alineado-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: alineación vertical entre f(x), su primera derivada f'(x) y su segunda derivada f''(x).</figcaption>
</figure>

### Paso 5: Optimización Aplicada con Restricciones

Resolver un problema de optimización consiste en expresar la función objetivo en una sola variable mediante su restricción, identificar su dominio real y hallar el extremo absoluto en dicho intervalo (cerrado o abierto, usando el Teorema del Único Número Crítico cuando el intervalo no es cerrado).

> **Intuición económica:** Para una firma cuyo beneficio es `$\Pi(q) = I(q) - C(q)$` con `$q \ge 0$`, la condición de primer orden `$\Pi'(q^*) = 0$` equivale exactamente a `$I'(q^*) = C'(q^*)$` (**ingreso marginal igual a costo marginal**), mientras que la condición de segundo orden `$\Pi''(q^*) < 0$` exige que el costo marginal corte al ingreso marginal desde abajo `$(C''(q^*) > I''(q^*))$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/optimizacion-cerca-light.svg" alt="Función de costo de cerca L(x) = 2x + 4500/x con asíntota inclinada L = 2x y mínimo en (15√10, 60√10)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/optimizacion-cerca-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: minimización de la longitud de cerca L(x) sobre el dominio (0, ∞).</figcaption>
</figure>

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/beneficio-marginal-light.svg" alt="Panel doble de maximización de beneficio: ingreso total I(q), costo total C(q) y beneficio Π(q) arriba; ingreso marginal IMg y costo marginal CMg abajo." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/beneficio-marginal-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: maximización del beneficio donde IMg(q*) = CMg(q*) y CMg corta desde abajo.</figcaption>
</figure>

### Paso 6: Linealización, Diferenciales y Método de Newton

La **linealización** de `$f$` en `$a$` es su recta tangente `$L(x) = f(a) + f'(a)(x - a)$`, que aproxima `$f(x) \approx L(x)$` para `$x$` cercano a `$a$`. En notación de diferenciales, con `$dx = \Delta x$`, el cambio exacto `$\Delta y = f(x + \Delta x) - f(x)$` se aproxima por la variación sobre la tangente:

$$
\Delta y \approx dy = f'(x)\,dx \tag{M1-9.3}
$$

Por su parte, cuando una ecuación `$f(x) = 0$` no tiene solución algebraica cerrada (como `$x^3 - x + 1 = 0$` o `$2x = \tan x$`), el **Método de Newton-Raphson** parte de una conjetura inicial `$x_0$` e itera las intersecciones con el eje `$x$` de las rectas tangentes sucesivas:

$$
x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}, \qquad f'(x_n) \ne 0 \tag{M1-9.4}
$$

> **Advertencia metodológica:** El método de Newton falla si en alguna iteración `$f'(x_n) = 0$` (tangente horizontal paralela al eje `$x$`) o si `$x_0$` se elige lejos de la raíz y la sucesión oscila o diverge.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/diferencial-newton-light.svg" alt="Panel doble: aproximación diferencial (Δy vs dy) y convergencia del método de Newton a la raíz c." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/diferencial-newton-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: interpretación geométrica del diferencial dy y aproximación de raíces por método de Newton.</figcaption>
</figure>

## Exploración Interactiva en Vivo

Laboratorio interactivo: explora $f(x)$, $f'(x)$ y $f''(x)$ alrededor de máximos, mínimos e inflexión (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=derivada-optimizacion)):

<eco-lab model="derivada-optimizacion" layout="3"></eco-lab>

## Mini-glosario

- **Número crítico:** Punto `$c \in \text{Dom}(f)$` donde `$f'(c) = 0$` o `$f'(c)$` no existe; todo extremo relativo ocurre necesariamente en uno.
- **Punto de inflexión:** Punto de continuidad con recta tangente definida donde la gráfica cambia su concavidad.
- **Diferencial `$dy$`:** Producto `$f'(x)\,dx$` que mide el desplazamiento vertical sobre la recta tangente ante un incremento `$dx$`.
- **Método de Newton:** Algoritmo iterativo de convergencia cuadrática que aproxima raíces reales mediante ceros de rectas tangentes sucesivas.
- **Ingreso y costo marginal:** Derivadas `$I'(q)$` y `$C'(q)$` cuya igualdad fija la condición de primer orden para maximizar el beneficio.

> **Siguiente paso:** Pon a prueba todo el bloque de límites, derivadas y aplicaciones resolviendo la [Práctica 05 (Parcial 5): Derivadas y Aplicaciones](/cursos/matematicas-i/matematicas-i-practica-05-parcial-5-derivadas-y-aplicaciones).
