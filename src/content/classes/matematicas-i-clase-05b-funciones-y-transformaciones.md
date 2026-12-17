---
title: "Clase 05B: Funciones Reales y Transformaciones"
course: "matematicas-i"
order: 8
classType: "clase"
description: "Definición de función, dominio natural, prueba de la recta vertical, funciones por partes, simetría, transformaciones geométricas y composición."
math: true
unit: "Unidad 3: Desigualdades y Funciones"
conceptos: ["Función real", "Dominio y rango", "Función mayor entero", "Transformaciones de funciones", "Composición"]
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 05A](/cursos/matematicas-i/matematicas-i-clase-05a-desigualdades-y-valor-absoluto) aprendimos a resolver desigualdades polinomiales y racionales. Ahora las usamos directamente para determinar el conjunto exacto de entradas válidas (el **dominio**) de cualquier función real.

Toda relación económica —como la demanda $q(p)$, el costo total $C(q)$ o la utilidad $U(x)$— se formaliza como una función. Saber leer su gráfica, detectar saltos o asíntotas y anticipar cómo se desplaza al cambiar un parámetro permite interpretar modelos sin depender de tablas numéricas extensas.

## Definición de Variables y Supuestos

- $f: X \to Y$: función real con dominio $\text{Dom}(f) \subseteq \mathbb{R}$ y rango $\text{Ran}(f) \subseteq \mathbb{R}$.
- $c > 0$: constante positiva usada para trasladar o escalar una gráfica.
- $(f \circ g)(x) = f(g(x))$: función compuesta donde la salida de $g$ alimenta a $f$.

## Desarrollo Analítico y Visual

### Paso 1: Función Real, Dominio Natural y Prueba de la Recta Vertical

:::definicion Función real y dominio natural

Una **función** $f: X \to Y$ asigna a cada elemento $x \in X$ un **único** valor $y = f(x) \in Y$. Cuando se da una fórmula algebraica sin especificar $X$, su **dominio natural** es el mayor subconjunto de $\mathbb{R}$ donde todas las operaciones están bien definidas:
1. Los denominadores deben ser distintos de cero.
2. Los radicandos de raíces de índice par ($\sqrt{\cdot}, \sqrt[4]{\cdot}$) deben ser $\ge 0$.

:::

Gráficamente, una curva en el plano cartesiano representa a una función $y = f(x)$ si y solo si supera la **prueba de la recta vertical**: ninguna recta vertical $x = k$ puede cortar la gráfica en más de un punto.

#### Ejemplo resuelto 1: Dominio natural con raíz y denominador

Halle el dominio natural de $f(x) = \dfrac{\sqrt{x + 3}}{x^2 - 4}$.

1. El radicando exige $x + 3 \ge 0 \implies x \ge -3$.
2. El denominador exige $x^2 - 4 \ne 0 \implies x \ne -2$ y $x \ne 2$.
3. Combinando ambas restricciones en $[-3, \infty)$ y excluyendo $-2$ y $2$:
   $$
   \text{Dom}(f) = [-3, -2) \cup (-2, 2) \cup (2, \infty)
   $$

### Paso 2: Funciones Definidas por Partes y Función Mayor Entero

Una función **definida por partes** aplica distintas fórmulas según el intervalo al que pertenezca $x$. Un caso fundamental es la **función mayor entero** (o función piso), denotada $\lfloor x \rfloor$, que asigna a cada $x \in \mathbb{R}$ el mayor número entero menor o igual que $x$ (por ejemplo, $\lfloor 2.9 \rfloor = 2$ y $\lfloor -1.2 \rfloor = -2$).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/funciones-mayor-entero-light.svg" alt="Panel doble: curva x = y^2 - 1 que falla la prueba de la recta vertical y función escalonada mayor entero." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/funciones-mayor-entero-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: prueba de la recta vertical (izquierda) y gráfica escalonada de la función mayor entero (derecha).</figcaption>
</figure>

> **Intuición económica:** Un impuesto sobre la renta por tramos marginales, una tarifa eléctrica escalonada o el costo de envío según rangos de peso son funciones definidas por partes donde la regla de cobro cambia bruscamente al superar ciertos umbrales.

### Paso 3: Simetría y Catálogo de Transformaciones

Antes de graficar una función complicada, conviene verificar su simetría:

- **Función par:** $f(-x) = f(x)$ para todo $x \in \text{Dom}(f)$. Su gráfica es simétrica respecto al **eje $y$** (ej. $x^2$, $|x|$).
- **Función impar:** $f(-x) = -f(x)$ para todo $x \in \text{Dom}(f)$. Su gráfica es simétrica respecto al **origen** (ej. $x^3$, $1/x$).

A partir de una función elemental conocida $y = f(x)$ y una constante $c > 0$, obtenemos nuevas gráficas combinando movimientos geométricos:

| Transformación | Efecto geométrico sobre $y = f(x)$ |
| :--- | :--- |
| $y = f(x) + c$ | Traslación vertical $c$ unidades hacia arriba |
| $y = f(x) - c$ | Traslación vertical $c$ unidades hacia abajo |
| $y = f(x - c)$ | Traslación horizontal $c$ unidades a la **derecha** |
| $y = f(x + c)$ | Traslación horizontal $c$ unidades a la **izquierda** |
| $y = -f(x)$ | Reflexión respecto al eje $x$ |
| $y = f(-x)$ | Reflexión respecto al eje $y$ |
| $y = c\,f(x)$ | Estiramiento vertical si $c > 1$; compresión si $0 < c < 1$ |
| $y = f(cx)$ | Compresión horizontal por factor $1/c$ si $c > 1$ |

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/transformaciones-raiz-light.svg" alt="Secuencia de transformaciones desde √x hasta y = 2 - 2√(x-3) con vértice en (3, 2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/transformaciones-raiz-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: secuencia paso a paso desde y = √x hasta y = 2 − 2√(x − 3) con vértice en (3, 2).</figcaption>
</figure>

#### Ejemplo resuelto 2: Trazado de $g(x) = 2 - 2\sqrt{x - 3}$

Partimos de la función básica $f(x) = \sqrt{x}$ cuyo vértice está en $(0, 0)$ y dominio $[0, \infty)$:

1. **Traslación horizontal:** $\sqrt{x - 3}$ mueve la curva $3$ unidades a la derecha; el vértice pasa a $(3, 0)$.
2. **Estiramiento y reflexión vertical:** $-2\sqrt{x - 3}$ duplica las ordenadas y las invierte hacia abajo respecto al eje $x$.
3. **Traslación vertical:** $+2$ sube toda la curva $2$ unidades; el vértice final queda en $(3, 2)$, con dominio $[3, \infty)$ y rango $(-\infty, 2]$.

> **Error común:** Pensar que $f(x - 3)$ desplaza la gráfica hacia la izquierda por el signo menos. En realidad, para obtener el mismo valor de salida que en $x = 0$, ahora debemos evaluar en $x = 3$, por lo que la curva se traslada $3$ unidades a la **derecha**.

### Paso 4: Operaciones Algebraicas, Composición y Funciones Racionales

Dadas dos funciones $f$ y $g$, el dominio de la suma $f + g$, la resta $f - g$ y el producto $fg$ es la intersección $\text{Dom}(f) \cap \text{Dom}(g)$. En el cociente $f/g$ se excluyen además los puntos donde $g(x) = 0$, lo cual puede generar **asíntotas verticales** o **discontinuidades removibles (huecos)** si el factor se cancela con el numerador.

:::definicion Composición de funciones

La **composición** $f \circ g$ se define mediante $(f \circ g)(x) = f(g(x))$. Su dominio consta de todos los $x \in \text{Dom}(g)$ tales que $g(x) \in \text{Dom}(f)$. En general, la composición **no es conmutativa**: $f \circ g \ne g \circ f$.

:::

#### Ejemplo resuelto 3: Dominio de una composición y función racional con hueco

1. Sean $f(x) = \sqrt{x - 1}$ y $g(x) = \dfrac{1}{x}$. Halle $(f \circ g)(x)$ y su dominio.
   $$
   (f \circ g)(x) = f\left(\frac{1}{x}\right) = \sqrt{\frac{1}{x} - 1} = \sqrt{\frac{1 - x}{x}}
   $$
   Exigimos $x \ne 0$ y $\frac{1 - x}{x} \ge 0$. Por tabla de signos (valores críticos $0$ abierto y $1$ cerrado), la fracción es $\ge 0$ únicamente en $(0, 1]$. Así, $\text{Dom}(f \circ g) = (0, 1]$.

2. Simplifique $h(x) = \dfrac{x^2 - 2x - 3}{x^2 - 1} = \dfrac{(x - 3)(x + 1)}{(x - 1)(x + 1)}$.
   Para $x \ne -1$ se cancela $(x + 1)$ y queda $h(x) = \frac{x - 3}{x - 1}$. Esto produce un **hueco** en $x = -1$ con altura $\frac{-1 - 3}{-1 - 1} = 2$, una **asíntota vertical** en $x = 1$ y una **asíntota horizontal** en $y = 1$.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/funcion-racional-hueco-light.svg" alt="Gráfica de la función racional (x^2-2x-3)/(x^2-1) con asíntota vertical x=1, horizontal y=1 y hueco en (-1, 2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/funcion-racional-hueco-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: asíntota vertical x = 1, asíntota horizontal y = 1 y discontinuidad removible en (-1, 2).</figcaption>
</figure>

> **Intuición económica:** Si el ingreso $R(q)$ depende de la cantidad vendida $q$, y la producción $q(L)$ depende del número de trabajadores $L$, la composición $(R \circ q)(L) = R(q(L))$ representa el **ingreso del producto** como función directa del empleo.

## Exploración Interactiva en Vivo

Laboratorio interactivo: ajusta amplitud, reflexión y traslaciones $(a, h, k)$ en tiempo real (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=transformaciones-funciones)):

<eco-lab model="transformaciones-funciones" layout="3"></eco-lab>

## Mini-glosario

- **Prueba de la recta vertical:** Criterio geométrico que determina si una curva en el plano define una función $y = f(x)$.
- **Función par / impar:** Simetría respecto al eje $y$ ($f(-x) = f(x)$) o respecto al origen ($f(-x) = -f(x)$).
- **Composición:** Encadenamiento $(f \circ g)(x) = f(g(x))$ que aplica $f$ sobre el resultado de $g$.

> **Siguiente paso:** En la [Clase 06A: Funciones Exponenciales y Logarítmicas](/cursos/matematicas-i/matematicas-i-clase-06a-exponenciales-y-logaritmos) estudiamos el crecimiento compuesto, el número $e$ y las propiedades de los logaritmos.
