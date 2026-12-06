---
title: "Clase 07: Límites, Continuidad y Comportamiento Asintótico"
course: "matematicas-i"
order: 7
classType: "clase"
description: "Límites laterales, indeterminaciones, teorema de compresión, definición épsilon-delta, asíntotas y continuidad."
math: true
unit: "Unidad 4: Límites y Continuidad"
conceptos: ["Límite lateral", "Teorema del emparedado", "Definición ε-δ", "Continuidad"]
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 06](/cursos/matematicas-i/matematicas-i-clase-06-funciones-trigonometricas-inversas-exp-log) identificamos huecos y asíntotas en funciones racionales y trascendentes. Ahora introducimos el **límite**, la herramienta que describe el comportamiento de `$f(x)$` en una vecindad de `$a$` sin exigir que `$a$` pertenezca al dominio (Zill & Wright, 2011; Grajales et al., 2015).

El límite responde una pregunta precisa: ¿a qué altura `$L$` se acerca `$f(x)$` cuando `$x$` se aproxima arbitrariamente a `$a$` por ambos lados, manteniendo `$x \ne a$`? En economía, esta idea permite evaluar el comportamiento de costos medios cuando la producción tiende a cero o a escala infinita, y fundamenta la definición misma de tasa marginal.

## Definición de Variables y Supuestos

- `$a \in \mathbb{R}$`: punto de acumulación donde se analiza la tendencia de `$x$`.
- `$L, L_1, L_2 \in \mathbb{R}$`: valores finitos a los que convergen `$f(x)$` o sus límites laterales.
- `$\varepsilon > 0$`: tolerancia vertical alrededor de `$L$` en la definición formal.
- `$\delta > 0$`: radio horizontal perforado alrededor de `$a$` mediante la vecindad perforada `$0 < |x - a| < \delta$`.
- `$M, N$`: cotas reales usadas para formalizar límites infinitos como `$f(x) > M$` y límites en el infinito como `$x > N$`.

## Desarrollo Analítico y Visual

En esta sección transitamos desde la lectura numérica y gráfica de los límites hacia su demostración algebraica, trigonométrica y topológica.

### Paso 1: Enfoque Intuitivo, Límites Laterales y Existencia

Decimos que `$\lim_{x \to a} f(x) = L$` si los valores de `$f(x)$` se hacen arbitrariamente cercanos a `$L$` al tomar `$x$` suficientemente próximo a `$a$`, pero distinto de `$a$`. El límite bilateral existe si y solo si ambos **límites laterales** existen y coinciden:

$$
\lim_{x \to a} f(x) = L \iff \lim_{x \to a^-} f(x) = L \quad \text{y} \quad \lim_{x \to a^+} f(x) = L \tag{M1-7.1}
$$

> **Common misconception:** Creer que la existencia de `$\lim_{x \to a} f(x)$` depende del valor `$f(a)$`. El valor en el punto `$a$` es completamente irrelevante para el límite: `$f(a)$` puede no existir, coincidir con `$L$`, o tomar un valor distinto de `$L$` (como un punto saltado).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/limites-laterales-light.svg" alt="Comparación entre discontinuidad de salto (L⁻ ≠ L⁺) y discontinuidad removible (L⁻ = L⁺ ≠ f(a))." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/limites-laterales-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: existencia del límite según la coincidencia de los límites laterales.</figcaption>
</figure>

### Paso 2: Álgebra de Límites e Indeterminaciones `$0/0$`

Si `$\lim_{x \to a} f(x) = L_1$` y `$\lim_{x \to a} g(x) = L_2$` existen, entonces el límite de la suma, producto y cociente es la suma, producto y cociente de los límites —con `$L_2 \ne 0$` en el cociente—. Cuando la sustitución directa arroja la **forma indeterminada** `$0/0$`, el límite aún puede existir y se resuelve mediante manipulación algebraica válida para `$x \ne a$`:

1. **Factorización:** Cancelar el factor común `$(x - a)$` en funciones racionales.
2. **Racionalización:** Multiplicar numerador y denominador por el conjugado cuando intervienen raíces cuadradas.

Veamos un ejemplo clásico de racionalización en `$x \to 0$`:

$$
\begin{align*}
\lim_{x \to 0} \frac{\sqrt{x^2 + 4} - 2}{x^2} &= \lim_{x \to 0} \frac{\sqrt{x^2 + 4} - 2}{x^2} \cdot \frac{\sqrt{x^2 + 4} + 2}{\sqrt{x^2 + 4} + 2} \\
&= \lim_{x \to 0} \frac{(x^2 + 4) - 4}{x^2\left(\sqrt{x^2 + 4} + 2\right)} \\
&= \lim_{x \to 0} \frac{1}{\sqrt{x^2 + 4} + 2} = \frac{1}{2 + 2} = \frac{1}{4}
\end{align*} \tag{M1-7.2}
$$

> **Advertencia metodológica:** Nunca separes el límite de una suma o producto si alguno de los límites individuales no existe. Por ejemplo, `$\lim_{x \to 0} \left(\frac{1}{x} - \frac{1}{x}\right) = 0$`, pero `$\lim_{x \to 0} \frac{1}{x}$` no existe.

### Paso 3: Teorema de Compresión y Límites Trigonométricos Especiales

Si `$g(x) \le f(x) \le h(x)$` para todo `$x$` en un intervalo abierto que contiene a `$a$` (salvo quizá en `$a$`— y `$\lim_{x \to a} g(x) = \lim_{x \to a} h(x) = L$`, entonces por el **Teorema de Compresión (o del Emparedado)**:

$$
\lim_{x \to a} f(x) = L \tag{M1-7.3}
$$

Este teorema demuestra que `$\lim_{x \to 0} x^2 \sin(1/x) = 0$` porque `$-x^2 \le x^2 \sin(1/x) \le x^2$`, y además permite probar geométricamente en el círculo unitario (comparando áreas de triángulos y sector circular para `$0 < t < \pi/2$`— los dos límites trigonométricos fundamentales:

$$
\lim_{x \to 0} \frac{\sin x}{x} = 1 \qquad \text{y} \qquad \lim_{x \to 0} \frac{1 - \cos x}{x} = 0 \tag{M1-7.4}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/emparedado-asintotas-light.svg" alt="Teorema del emparedado en x²·sen(1/x) y asíntotas horizontales ±5 de 5x/√(x²+4)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/emparedado-asintotas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: compresión de x²·sen(1/x) hacia 0 y asíntotas horizontales en el infinito.</figcaption>
</figure>

### Paso 4: Límites Infinitos, Límites al Infinito y Asíntotas

Un **límite infinito** `$\lim_{x \to a} f(x) = \pm \infty$` significa que el límite **no existe** porque la función crece o decrece sin cota cerca de `$x = a$`; geométricamente, `$x = a$` es una **asíntota vertical**. En cambio, un **límite en el infinito** `$\lim_{x \to \pm\infty} f(x) = L$` indica que la curva se estabiliza cerca de la **asíntota horizontal** `$y = L$`.

Para funciones con radicales en el infinito es crucial recordar que `$\sqrt{x^2} = |x|$`, lo cual genera signos opuestos cuando `$x \to +\infty$` frente a `$x \to -\infty$`:

$$
\lim_{x \to \infty} \frac{5x}{\sqrt{x^2 + 4}} = 5, \qquad \lim_{x \to -\infty} \frac{5x}{\sqrt{x^2 + 4}} = -5 \tag{M1-7.5}
$$

> **Intuición económica:** Un límite al infinito modela el comportamiento de estado estacionario: si `$C_{\text{med}}(q) = \frac{CF}{q} + c$` es el costo medio, entonces `$\lim_{q \to \infty} C_{\text{med}}(q) = c$`, pues el costo fijo por unidad se diluye conforme crece la escala de producción.

*(Ver la figura `emparedado-asintotas` mostrada arriba para esta comparación.)*

### Paso 5: Enfoque Formal `$\varepsilon$`-`$\delta$`

Para demostrar con rigor que `$\lim_{x \to a} f(x) = L$` se exige que para todo `$\varepsilon > 0$` exista `$\delta > 0$` tal que:

$$
0 < |x - a| < \delta \implies |f(x) - L| < \varepsilon \tag{M1-7.6}
$$

Geométricamente, cualquier franja horizontal de radio `$\varepsilon$` alrededor de `$L$` puede encerrarse eligiendo una franja vertical suficientemente estrecha de radio `$\delta$` alrededor de `$a$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/limite-epsilon-delta-light.svg" alt="Banda horizontal (L-ε, L+ε) y entorno vertical (a-δ, a+δ) ilustrando la definición formal de límite." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/limite-epsilon-delta-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: definición ε-δ de límite alrededor del punto (a, L).</figcaption>
</figure>

### Paso 6: Continuidad y Teorema del Valor Intermedio

Una función `$f$` es **continua en `$a$`** si cumple simultáneamente tres condiciones:

1. `$f(a)$` está definido.
2. `$\lim_{x \to a} f(x)$` existe.
3. `$\lim_{x \to a} f(x) = f(a)$`.

Si falla alguna condición, `$f$` es discontinua en `$a$`. Las discontinuidades se clasifican en **infinitas** (asíntota vertical), **de salto finito** (límites laterales finitos pero distintos) y **removibles** (el límite existe, pero difiere de `$f(a)$` o `$f(a)$` no existe).

Si `$f$` es continua en el intervalo cerrado `$[a, b]$` y `$f(a) \ne f(b)$`, el **Teorema del Valor Intermedio (TVI)** garantiza que para todo número `$N$` entre `$f(a)$` y `$f(b)$` existe al menos un `$c \in (a, b)$` tal que `$f(c) = N$`. En particular, si `$f(a)$` y `$f(b)$` tienen signos opuestos, existe al menos una raíz `$c \in (a, b)$` con `$f(c) = 0$`, base del **método de bisección**.

> **Intuición económica:** El TVI garantiza la existencia de precios de equilibrio: si el exceso de demanda `$Z(p) = D(p) - S(p)$` es continuo, positivo a un precio bajo `$p_a$` y negativo a un precio alto `$p_b$`, existe necesariamente al menos un precio de equilibrio `$p^* \in (p_a, p_b)$` donde `$Z(p^*) = 0$`.

## Exploración Interactiva en Vivo

Laboratorio interactivo: ajusta la tolerancia $\varepsilon$ y observa cómo responde $\delta = \varepsilon/m$ (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=limites-epsilon-delta)):

<eco-lab model="limites-epsilon-delta" layout="3"></eco-lab>

## Mini-glosario

- **Límite lateral:** Tendencia de `$f(x)$` cuando `$x$` se acerca a `$a$` exclusivamente por la izquierda `$(x \to a^-)$` o por la derecha `$(x \to a^+)$`.
- **Forma indeterminada `$0/0$`:** Cociente cuyos numerador y denominador tienden a cero, requiriendo factorización, racionalización o identidades para revelar su límite.
- **Discontinuidad de salto:** Ruptura donde ambos límites laterales existen como números reales, pero `$\lim_{x \to a^-} f(x) \ne \lim_{x \to a^+} f(x)$`.
- **Teorema del Valor Intermedio:** Propiedad topológica de las funciones continuas sobre `$[a, b]$` que asegura la existencia de todo valor intermedio entre `$f(a)$` y `$f(b)$`.

> **What's next:** En la [Clase 08: La Derivada, Recta Tangente y Reglas de Derivación](/cursos/matematicas-i/matematicas-i-clase-08-la-derivada-y-reglas) aplicamos el límite del cociente diferencial para definir la derivada e iniciar el cálculo diferencial.
