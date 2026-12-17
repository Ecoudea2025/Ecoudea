---
title: "Clase 07A: Límites, Laterales y Formas Indeterminadas"
course: "matematicas-i"
order: 11
classType: "clase"
description: "Definición intuitiva y formal (ε-δ) de límite, límites laterales, álgebra de límites, indeterminaciones 0/0 y límites trigonométricos."
math: true
unit: "Unidad 4: Límites y Continuidad"
conceptos: ["Límite lateral", "Forma indeterminada 0/0", "Definición ε-δ", "Límites trigonométricos"]
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 05B](/cursos/matematicas-i/matematicas-i-clase-05b-funciones-y-transformaciones) y la [Clase 06B](/cursos/matematicas-i/matematicas-i-clase-06b-trigonometricas-e-inversas) identificamos funciones con huecos y asíntotas. Ahora introducimos el **límite**, la herramienta que describe el comportamiento de $f(x)$ alrededor de un punto $a$ sin exigir que $f(a)$ exista (Zill & Wright, 2011; Grajales et al., 2015).

El límite responde a una pregunta clave: ¿a qué altura $L$ se aproxima $f(x)$ cuando $x$ se acerca arbitrariamente a $a$ por ambos lados, manteniendo siempre $x \ne a$? Esta idea fundamenta tanto la continuidad como la definición misma de derivada y tasa marginal.

## Definición de Variables y Supuestos

- $a \in \mathbb{R}$: punto donde se analiza la tendencia de $x$ (no necesariamente perteneciente al dominio de $f$).
- $L, L_1, L_2 \in \mathbb{R}$: valores finitos a los que convergen $f(x)$ o sus límites laterales.
- $\varepsilon > 0$: tolerancia vertical alrededor de $L$ en la definición formal.
- $\delta > 0$: radio horizontal perforado alrededor de $a$ ($0 < |x - a| < \delta$).

## Desarrollo Analítico y Visual

### Paso 1: Enfoque Intuitivo, Límites Laterales y Existencia

:::definicion Límite bilateral y límites laterales

Decimos que $\lim_{x \to a} f(x) = L$ si los valores de $f(x)$ se acercan arbitrariamente a $L$ cuando $x$ se aproxima a $a$ por ambos lados, con $x \ne a$. El límite bilateral existe si y solo si ambos **límites laterales** existen y coinciden:
$$
\lim_{x \to a} f(x) = L \iff \lim_{x \to a^-} f(x) = L \quad \text{y} \quad \lim_{x \to a^+} f(x) = L \tag{M1-7A.1}
$$

:::

> **Error común:** Creer que la existencia de $\lim_{x \to a} f(x)$ depende del valor $f(a)$. En realidad, lo que ocurre exactamente en $x = a$ es irrelevante para el límite: $f(a)$ puede no estar definido (un hueco) o tomar un valor distinto de $L$ (un punto saltado), y aun así el límite existe si ambos laterales convergen al mismo $L$.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/limites-laterales-light.svg" alt="Comparación entre discontinuidad de salto (L⁻ ≠ L⁺) y discontinuidad removible (L⁻ = L⁺ ≠ f(a))." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/limites-laterales-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: inexistencia del límite por salto lateral (izquierda) frente a existencia con hueco removible (derecha).</figcaption>
</figure>

#### Ejemplo resuelto 1: Límite de una función por partes

Sea $f(x) = \begin{cases} x^2 + 1 & \text{si } x < 2 \\ 5 & \text{si } x = 2 \\ 7 - x & \text{si } x > 2 \end{cases}$. Determine si existe $\lim_{x \to 2} f(x)$.

1. Por la izquierda ($x < 2$): $\lim_{x \to 2^-} (x^2 + 1) = 2^2 + 1 = 5$.
2. Por la derecha ($x > 2$): $\lim_{x \to 2^+} (7 - x) = 7 - 2 = 5$.
3. Como ambos laterales coinciden en $5$, $\lim_{x \to 2} f(x) = 5$ (independientemente de lo que valga $f(2)$).

### Paso 2: Álgebra de Límites e Indeterminaciones $0/0$

Si $\lim_{x \to a} f(x) = L_1$ y $\lim_{x \to a} g(x) = L_2$ existen, entonces el límite de la suma, resta, producto y cociente es la suma, resta, producto y cociente de los límites (con $L_2 \ne 0$ en el cociente). Cuando la sustitución directa produce la **forma indeterminada** $0/0$, debemos reescribir algebraicamente la expresión para $x \ne a$ antes de evaluar:

1. **Factorización:** cancelar el factor común $(x - a)$ en cocientes polinomiales.
2. **Racionalización:** multiplicar numerador y denominador por el conjugado cuando intervienen radicales.

#### Ejemplo resuelto 2: Racionalización e indeterminación $0/0$

Calcule $\lim_{x \to 0} \dfrac{\sqrt{x^2 + 4} - 2}{x^2}$.

Al evaluar en $x = 0$ obtenemos $\frac{\sqrt{4} - 2}{0} = \frac{0}{0}$. Multiplicamos por el conjugado $\sqrt{x^2 + 4} + 2$:

$$
\begin{align*}
\lim_{x \to 0} \frac{\sqrt{x^2 + 4} - 2}{x^2} &= \lim_{x \to 0} \frac{\sqrt{x^2 + 4} - 2}{x^2} \cdot \frac{\sqrt{x^2 + 4} + 2}{\sqrt{x^2 + 4} + 2} \\
&= \lim_{x \to 0} \frac{(x^2 + 4) - 4}{x^2\left(\sqrt{x^2 + 4} + 2\right)} \\
&= \lim_{x \to 0} \frac{1}{\sqrt{x^2 + 4} + 2} = \frac{1}{2 + 2} = \frac{1}{4}
\end{align*} \tag{M1-7A.2}
$$

> **Advertencia metodológica:** Nunca separes el límite de una suma o producto si alguno de los límites individuales no existe. Por ejemplo, $\lim_{x \to 0} \left(\frac{1}{x} - \frac{1}{x}\right) = 0$, aunque $\lim_{x \to 0} \frac{1}{x}$ no exista.

### Paso 3: Límites Trigonométricos Especiales

Comparando las áreas de dos triángulos y un sector circular en el círculo unitario para $0 < x < \pi/2$, se deduce $\cos x < \frac{\sin x}{x} < 1$, de donde surgen los dos límites trigonométricos fundamentales:

$$
\lim_{x \to 0} \frac{\sin x}{x} = 1 \qquad \text{y} \qquad \lim_{x \to 0} \frac{1 - \cos x}{x} = 0 \tag{M1-7A.3}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/limite-senx-x-light.svg" alt="Gráfica de sen(x)/x acotada entre cos(x) y 1 alrededor de x=0, con discontinuidad removible en (0, 1)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/limite-senx-x-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: compresión geométrica de sen(x)/x hacia el hueco en (0, 1).</figcaption>
</figure>

#### Ejemplo resuelto 3: Ajuste de argumento en límites trigonométricos

Calcule $\lim_{x \to 0} \dfrac{\sin(5x)}{3x}$.

Multiplicamos y dividimos por $5$ para igualar el argumento del seno:
$$
\lim_{x \to 0} \frac{\sin(5x)}{3x} = \frac{5}{3} \lim_{x \to 0} \frac{\sin(5x)}{5x} = \frac{5}{3}(1) = \frac{5}{3}
$$

### Paso 4: Definición Formal $\varepsilon$-$\delta$

:::definicion Definición formal de límite

Decimos que $\lim_{x \to a} f(x) = L$ si para todo $\varepsilon > 0$ existe $\delta > 0$ tal que:
$$
0 < |x - a| < \delta \implies |f(x) - L| < \varepsilon \tag{M1-7A.4}
$$

:::

Geométricamente, para cualquier banda horizontal de tolerancia $(L - \varepsilon, L + \varepsilon)$, siempre es posible elegir un entorno perforado $(a - \delta, a + \delta)$ cuya gráfica quede íntegramente contenida dentro de la banda.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/limite-epsilon-delta-light.svg" alt="Banda horizontal (L-ε, L+ε) y entorno vertical (a-δ, a+δ) ilustrando la definición formal de límite." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/limite-epsilon-delta-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: relación geométrica entre la tolerancia vertical ε y el radio horizontal δ alrededor de (a, L).</figcaption>
</figure>

#### Ejemplo resuelto 4: Demostración lineal $\varepsilon$-$\delta$

Demuestre formalmente que $\lim_{x \to 3} (2x - 1) = 5$.

1. Dado $\varepsilon > 0$, buscamos $\delta > 0$ tal que si $0 < |x - 3| < \delta$ entonces $|(2x - 1) - 5| < \varepsilon$.
2. Simplificamos la distancia vertical: $|(2x - 1) - 5| = |2x - 6| = 2|x - 3|$.
3. Si exigimos $2|x - 3| < \varepsilon$, basta elegir $\delta = \frac{\varepsilon}{2}$. Entonces $0 < |x - 3| < \delta \implies 2|x - 3| < 2\left(\frac{\varepsilon}{2}\right) = \varepsilon$.

## Exploración Interactiva en Vivo

Laboratorio interactivo: ajusta la tolerancia $\varepsilon$ y observa cómo responde $\delta = \varepsilon/m$ (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=limites-epsilon-delta)):

<eco-lab model="limites-epsilon-delta" layout="3"></eco-lab>

## Mini-glosario

- **Límite lateral:** Tendencia de $f(x)$ cuando $x$ se acerca a $a$ exclusivamente por la izquierda ($x \to a^-$) o por la derecha ($x \to a^+$).
- **Forma indeterminada $0/0$:** Cociente donde numerador y denominador tienden a cero, requiriendo simplificación algebraica antes de evaluar.
- **Entorno perforado ($0 < |x - a| < \delta$):** Intervalo abierto alrededor de $a$ excluyendo el propio punto $a$.

> **Siguiente paso:** En la [Clase 07B: Límites al Infinito, Asíntotas y Continuidad](/cursos/matematicas-i/matematicas-i-clase-07b-limites-infinito-asintotas-continuidad) extendemos el límite al infinito, estudiamos el Teorema del Emparedado y formalizamos la continuidad y el Teorema del Valor Intermedio.
