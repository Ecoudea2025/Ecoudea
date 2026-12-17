---
title: "Clase 07B: Límites al Infinito, Asíntotas y Continuidad"
course: "matematicas-i"
order: 12
classType: "clase"
description: "Teorema del emparedado, límites infinitos y asíntotas verticales, límites al infinito y asíntotas horizontales, continuidad y Teorema del Valor Intermedio."
math: true
unit: "Unidad 4: Límites y Continuidad"
conceptos: ["Teorema del emparedado", "Asíntotas", "Límites al infinito", "Continuidad", "Teorema del Valor Intermedio"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 07A](/cursos/matematicas-i/matematicas-i-clase-07a-limites-laterales-y-formas-indeterminadas) analizamos qué ocurre cuando $x$ se acerca a un punto finito $a$ con límite finito $L$. Ahora completamos la **Unidad 4** estudiando qué sucede cuando la función diverge ($\pm\infty$), cuando $x$ crece sin límite ($x \to \pm\infty$) y cuando una curva no presenta rupturas (**continuidad**).

En economía, los límites al infinito revelan el comportamiento de **estado estacionario** o de largo plazo (por ejemplo, el costo promedio cuando la escala crece indefinidamente), mientras que la continuidad y el Teorema del Valor Intermedio garantizan la existencia de precios de equilibrio.

## Definición de Variables y Supuestos

- $x = a$: posible **asíntota vertical** cuando al menos un límite lateral tiende a $+\infty$ o $-\infty$.
- $y = L$: posible **asíntota horizontal** cuando $\lim_{x \to \infty} f(x) = L$ o $\lim_{x \to -\infty} f(x) = L$.
- $[a, b]$: intervalo cerrado y acotado donde se verifica la continuidad para aplicar el Teorema del Valor Intermedio.

## Desarrollo Analítico y Visual

### Paso 1: Teorema del Emparedado (Compresión)

:::definicion Teorema de Compresión o del Emparedado

Si $g(x) \le f(x) \le h(x)$ para todo $x$ en un intervalo abierto que contiene a $a$ (salvo posiblemente en $a$), y además $\lim_{x \to a} g(x) = \lim_{x \to a} h(x) = L$, entonces:
$$
\lim_{x \to a} f(x) = L \tag{M1-7B.1}
$$

:::

Este resultado es indispensable cuando $f(x)$ oscila infinitamente cerca de $a$, de modo que la sustitución directa o la factorización no funcionan.

#### Ejemplo resuelto 1: Oscilación amortiguada en el origen

Calcule $\lim_{x \to 0} x^2 \sin\left(\frac{1}{x}\right)$.

Como $-1 \le \sin\left(\frac{1}{x}\right) \le 1$ para todo $x \ne 0$, al multiplicar por $x^2 > 0$ obtenemos:
$$
-x^2 \le x^2 \sin\left(\frac{1}{x}\right) \le x^2
$$
Dado que $\lim_{x \to 0} (-x^2) = 0$ y $\lim_{x \to 0} x^2 = 0$, el Teorema del Emparedado garantiza que $\lim_{x \to 0} x^2 \sin\left(\frac{1}{x}\right) = 0$.

### Paso 2: Límites Infinitos y Límites al Infinito

- **Límite infinito ($\lim_{x \to a} f(x) = \pm\infty$):** El límite *no existe* como número real porque $|f(x)|$ crece sin cota cerca de $x = a$. La recta vertical $x = a$ es una **asíntota vertical**.
- **Límite al infinito ($\lim_{x \to \pm\infty} f(x) = L$):** Describe la tendencia de largo plazo. La recta horizontal $y = L$ es una **asíntota horizontal**. Para funciones racionales o con radicales, dividimos numerador y denominador por la mayor potencia de $x$ del denominador.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/emparedado-asintotas-light.svg" alt="Teorema del emparedado en x²·sen(1/x) y asíntotas horizontales ±5 de 5x/√(x²+4)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/emparedado-asintotas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: compresión de x²·sen(1/x) hacia 0 (izquierda) y asíntotas horizontales opuestas y = ±5 en el infinito (derecha).</figcaption>
</figure>

#### Ejemplo resuelto 2: Asíntotas horizontales con radicales

Determine las asíntotas horizontales de $f(x) = \dfrac{5x}{\sqrt{x^2 + 4}}$.

Recordando que $\sqrt{x^2} = |x|$, dividimos numerador y denominador por $|x|$:
- **Cuando $x \to +\infty$** ($x > 0$, luego $|x| = x$):
  $$
  \lim_{x \to +\infty} \frac{5x}{\sqrt{x^2 + 4}} = \lim_{x \to +\infty} \frac{5x / x}{\sqrt{(x^2 + 4)/x^2}} = \lim_{x \to +\infty} \frac{5}{\sqrt{1 + 4/x^2}} = 5
  $$
- **Cuando $x \to -\infty$** ($x < 0$, luego $|x| = -x$):
  $$
  \lim_{x \to -\infty} \frac{5x}{\sqrt{x^2 + 4}} = \lim_{x \to -\infty} \frac{5x / (-x)}{\sqrt{(x^2 + 4)/x^2}} = \lim_{x \to -\infty} \frac{-5}{\sqrt{1 + 4/x^2}} = -5
  $$

> **Error común:** Sustituir automáticamente $\sqrt{x^2} = x$ cuando $x \to -\infty$. Si $x$ es negativo, $\sqrt{x^2} = -x > 0$; omitir ese signo menos hace perder la segunda asíntota horizontal $y = -5$.

> **Intuición económica:** Si el costo medio de producción es $CMe(q) = \frac{CF}{q} + c$, entonces $\lim_{q \to \infty} CMe(q) = c$: conforme aumenta la escala de producción, el costo fijo por unidad tiende a cero y el costo promedio converge al costo marginal constante $c$.

### Paso 3: Continuidad y Clasificación de Discontinuidades

:::definicion Continuidad en un punto

Una función $f$ es **continua en $x = a$** si cumple simultáneamente tres condiciones:
1. $f(a)$ está definido.
2. $\lim_{x \to a} f(x)$ existe.
3. $\lim_{x \to a} f(x) = f(a)$.

:::

Cuando falla al menos una condición, $f$ es discontinua en $a$:
- **Discontinuidad removible:** El límite existe finito, pero $f(a)$ no existe o $f(a) \ne \lim_{x \to a} f(x)$ (se corrige redefiniendo el punto).
- **Discontinuidad de salto:** Ambos límites laterales existen finitos, pero $\lim_{x \to a^-} f(x) \ne \lim_{x \to a^+} f(x)$.
- **Discontinuidad esencial (infinita):** Al menos uno de los laterales diverge a $\pm\infty$ (asíntota vertical).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/funcion-racional-hueco-light.svg" alt="Gráfica de la función racional (x^2-2x-3)/(x^2-1) con asíntota vertical x=1, horizontal y=1 y hueco en (-1, 2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/funcion-racional-hueco-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: discontinuidad removible en x = −1 (hueco) junto con discontinuidad infinita en x = 1 (asíntota vertical).</figcaption>
</figure>

#### Ejemplo resuelto 3: Ajuste de parámetro para lograr continuidad

Halle el valor de $k$ para que $f(x) = \begin{cases} kx^2 + 1 & \text{si } x \le 2 \\ 3x - 1 & \text{si } x > 2 \end{cases}$ sea continua en todo $\mathbb{R}$.

Cada rama polinomial es continua en su intervalo, así que basta garantizar la continuidad en $x = 2$:
1. $\lim_{x \to 2^-} f(x) = 4k + 1 = f(2)$.
2. $\lim_{x \to 2^+} f(x) = 3(2) - 1 = 5$.
3. Igualando ambos laterales: $4k + 1 = 5 \implies k = 1$.

### Paso 4: Teorema del Valor Intermedio (TVI)

Si $f$ es continua en el intervalo cerrado $[a, b]$ y $N$ es cualquier número entre $f(a)$ y $f(b)$, entonces existe al menos un $c \in (a, b)$ tal que $f(c) = N$. En particular, si $f(a)$ y $f(b)$ tienen signos opuestos ($f(a) \cdot f(b) < 0$), existe al menos una raíz $c \in (a, b)$ donde $f(c) = 0$.

> **Intuición económica:** Si la función de exceso de demanda $Z(p) = D(p) - S(p)$ es continua en $[p_1, p_2]$, con escasez a precio bajo ($Z(p_1) > 0$) y excedente a precio alto ($Z(p_2) < 0$), el TVI asegura que existe al menos un precio de equilibrio $p^* \in (p_1, p_2)$ donde el mercado se vacía ($Z(p^*) = 0$).

## Mini-glosario

- **Asíntota horizontal:** Recta $y = L$ a la cual se aproxima la gráfica de $f(x)$ cuando $x \to +\infty$ o $x \to -\infty$.
- **Discontinuidad removible:** Falla de continuidad donde el límite existe finito y basta redefinir $f(a)$ para volver continua la función.
- **Teorema del Valor Intermedio:** Garantía de que toda función continua sobre $[a, b]$ toma todos los valores comprendidos entre $f(a)$ y $f(b)$.

> **Siguiente paso:** En la [Clase 08: La Derivada, Recta Tangente y Reglas de Derivación](/cursos/matematicas-i/matematicas-i-clase-08-la-derivada-y-reglas) usamos el límite del cociente incremental para definir la derivada e iniciar el cálculo diferencial.
