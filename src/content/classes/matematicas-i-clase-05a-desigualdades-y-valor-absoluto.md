---
title: "Clase 05A: Desigualdades y Valor Absoluto"
course: "matematicas-i"
order: 7
classType: "clase"
description: "Orden en los reales, desigualdades lineales, polinomiales y racionales (método de signos), y ecuaciones e inecuaciones con valor absoluto."
math: true
unit: "Unidad 3: Desigualdades y Funciones"
conceptos: ["Desigualdades", "Método del cementerio", "Valor absoluto", "Desigualdad triangular"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con la geometría del plano de la [Clase 04](/cursos/matematicas-i/matematicas-i-clase-04-plano-cartesiano-recta-y-circunferencia) abierta, iniciamos la **Unidad 3 (Desigualdades y Funciones)**. Las ecuaciones nos dan puntos exactos de equilibrio; las desigualdades, en cambio, delimitan regiones completas de factibilidad.

En economía y cálculo, las desigualdades determinan los **dominios naturales** de las funciones con radicales o logaritmos, el rango de producción donde una empresa obtiene beneficios positivos ($\Pi(q) > 0$) y las franjas de proximidad $\varepsilon$-$\delta$ que definen formalmente los límites.

## Definición de Variables y Supuestos

- $a, b, c \in \mathbb{R}$: números reales y extremos de intervalos abiertos $(a, b)$, cerrados $[a, b]$ o semiabiertos.
- $|x|$: valor absoluto de $x$, interpretado geométricamente como la distancia de $x$ al origen en la recta real.
- $P(x), Q(x)$: expresiones algebraicas (polinomios) cuyo cociente $P(x)/Q(x)$ cambia de signo en sus valores críticos.

## Desarrollo Analítico y Visual

### Paso 1: Axiomas de Orden y Desigualdades Lineales

La recta real está totalmente ordenada mediante la relación $<$. Si $a < b$, el número $a$ se ubica a la izquierda de $b$. Al operar con desigualdades se conservan las reglas algebraicas habituales con **una precaución crítica**:

1. **Suma y resta:** Si $a < b$, entonces $a + c < b + c$ para cualquier $c \in \mathbb{R}$.
2. **Multiplicación o división por positivo:** Si $a < b$ y $c > 0$, entonces $ac < bc$.
3. **Multiplicación o división por negativo:** Si $a < b$ y $c < 0$, **el sentido se invierte**: $ac > bc$.

#### Ejemplo resuelto 1: Desigualdad lineal doble

Resuelva $-5 \le 2x - 3 < 7$ y exprese la solución en notación de intervalo.

1. Sumamos $3$ en los tres miembros para aislar $2x$:
   $$
   -5 + 3 \le 2x < 7 + 3 \implies -2 \le 2x < 10
   $$

2. Dividimos entre $2 > 0$ (el sentido se conserva):
   $$
   -1 \le x < 5
   $$

3. En notación de intervalo, la solución es $[-1, 5)$.

### Paso 2: Desigualdades Polinomiales y Racionales (Método de Signos)

Cuando una desigualdad es cuadrática, de grado superior o racional, no basta con despejar $x$ linealmente. Para resolver $P(x) \ge 0$ o $\frac{P(x)}{Q(x)} \le 0$ seguimos el **método de signos** (conocido también como *método del cementerio*):

1. Llevar todos los términos a un lado dejando **cero** en el otro.
2. Factorizar completamente numerador y denominador (sin cancelar factores ni multiplicar por el denominador).
3. Hallar los **valores críticos**: las raíces del numerador (donde la expresión vale $0$) y del denominador (donde es indefinida y **siempre** quedan abiertos en el intervalo).
4. Ubicar los valores críticos en la recta real y evaluar el signo de cada factor en los intervalos resultantes.

#### Ejemplo resuelto 2: Desigualdad racional paso a paso

Resuelva $\dfrac{x}{x - 2} \le 3$.

1. **Llevar todo a un lado y unificar en una sola fracción:**
   $$
   \frac{x}{x - 2} - 3 \le 0 \implies \frac{x - 3(x - 2)}{x - 2} \le 0 \implies \frac{-2x + 6}{x - 2} \le 0
   $$
   Factorizando $-2$ en el numerador (o multiplicando por $-1/2$, lo que invierte la desigualdad):
   $$
   \frac{x - 3}{x - 2} \ge 0
   $$

2. **Valores críticos:** $x = 3$ (anula el numerador, se incluye por $\ge$) y $x = 2$ (anula el denominador, **siempre excluido**).
3. **Tabla de signos en $(-\infty, 2)$, $(2, 3)$ y $(3, \infty)$:**
   - Para $x < 2$ (ej. $x = 0$): $(-)/(-) = (+)$. Cumple $\ge 0$.
   - Para $2 < x < 3$ (ej. $x = 2.5$): $(-)/(+) = (-)$. No cumple.
   - Para $x > 3$ (ej. $x = 4$): $(+)/(+) = (+)$. Cumple $\ge 0$.
4. **Conjunto solución:** $(-\infty, 2) \cup [3, \infty)$.

> **Error común:** Cancelar un denominador variable multiplicando ambos lados de $\frac{x}{x - 2} \le 3$ por $(x - 2)$. Como el signo de $(x - 2)$ cambia según si $x > 2$ o $x < 2$, esa multiplicación invierte indebidamente la desigualdad en la mitad del dominio y pierde la rama $(-\infty, 2)$.

> **Intuición económica:** Suponga que el costo promedio de producir $q > 0$ unidades es $CMe(q) = \frac{100 + 2q}{q}$. Hallar los niveles de producción donde $CMe(q) \le 4$ equivale a resolver la desigualdad racional $\frac{100 + 2q}{q} - 4 \le 0$, lo cual determina la escala mínima eficiente $q \ge 50$ para cubrir los costos fijos por unidad.

### Paso 3: Valor Absoluto, Propiedades y Desigualdad Triangular

:::definicion Valor absoluto

Para todo $x \in \mathbb{R}$, el valor absoluto se define por partes como:
$$
|x| = \begin{cases} x & \text{si } x \ge 0 \\ -x & \text{si } x < 0 \end{cases} \tag{M1-5A.1}
$$
Geométricamente, $|x - c|$ representa la **distancia** entre $x$ y el centro $c$ sobre la recta real.

:::

Para todo $a > 0$, las desigualdades con valor absoluto se traducen directamente en intervalos centrados:

$$
|u| < a \iff -a < u < a, \qquad |u| > a \iff u < -a \;\lor\; u > a \tag{M1-5A.2}
$$

Además, para cualesquiera $a, b \in \mathbb{R}$ se cumple la **desigualdad triangular**:

$$
|a + b| \le |a| + |b| \tag{M1-5A.3}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/valor-absoluto-recta-light.svg" alt="Comparación geométrica en la recta real entre |x - 2| < 3 (intervalo abierto (-1, 5)) y |x - 2| >= 3 (colas exteriores)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/valor-absoluto-recta-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: interpretación del valor absoluto como distancia al centro c = 2 para entornos acotados y colas exteriores.</figcaption>
</figure>

#### Ejemplo resuelto 3: Desigualdad con valor absoluto

Resuelva $|2x - 5| \le 7$ y compare con $|2x - 5| > 7$.

- **Caso acotado ($|2x - 5| \le 7$):** equivale a $-7 \le 2x - 5 \le 7$. Sumando $5$ obtenemos $-2 \le 2x \le 12$, y dividiendo entre $2$ resulta $-1 \le x \le 6$, es decir, $[-1, 6]$.
- **Caso exterior ($|2x - 5| > 7$):** equivale a $2x - 5 < -7$ o $2x - 5 > 7$. Despejando cada rama obtenemos $x < -1$ o $x > 6$, es decir, $(-\infty, -1) \cup (6, \infty)$. Note que ambos conjuntos son exactamente complementarios en $\mathbb{R}$.

#### Ejemplo resuelto 4: Ecuación con doble valor absoluto por casos

Resuelva $|x - 1| + |x + 2| = 5$.

Los valores críticos donde cambian de signo los interiores son $x = -2$ y $x = 1$. Dividimos la recta en tres regiones:

1. **Si $x < -2$:** ambos interiores son negativos, luego $-(x - 1) - (x + 2) = 5 \implies -2x - 1 = 5 \implies x = -3$. Como $-3 < -2$, es solución válida.
2. **Si $-2 \le x < 1$:** $x - 1 < 0$ y $x + 2 \ge 0$, luego $-(x - 1) + (x + 2) = 5 \implies 3 = 5$, absurdo (no hay soluciones aquí).
3. **Si $x \ge 1$:** ambos son no negativos, luego $(x - 1) + (x + 2) = 5 \implies 2x + 1 = 5 \implies x = 2$. Como $2 \ge 1$, es solución válida.

Por tanto, el conjunto solución es $\{-3, 2\}$.

## Mini-glosario

- **Valor crítico:** Punto donde un factor del numerador o del denominador se anula y puede provocar un cambio de signo en la expresión racional.
- **Método de signos:** Procedimiento de evaluación por intervalos a partir de la factorización completa de una desigualdad comparada con cero.
- **Desigualdad triangular:** Propiedad métrica $|a + b| \le |a| + |b|$ que garantiza que la longitud directa nunca supera la suma de los trayectos.

> **Siguiente paso:** En la [Clase 05B: Funciones Reales y Transformaciones](/cursos/matematicas-i/matematicas-i-clase-05b-funciones-y-transformaciones) aplicamos las desigualdades para hallar dominios naturales, estudiar funciones por partes y construir gráficas mediante transformaciones geométricas.
