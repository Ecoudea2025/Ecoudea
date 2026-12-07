---
title: "Clase 10A: Integrales Iteradas, Fubini e Inversión del Orden"
course: "matematicas-iii"
order: 14
classType: "clase"
description: "Integración parcial, Teorema de Fubini en regiones rectangulares y generales Tipo I y Tipo II, volúmenes entre superficies e inversión del orden de integración."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-9"
math: true
unit: "Unidad 4: Cálculo Integral en Varias Variables"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 09](/cursos/matematicas-iii/matematicas-iii-09-clase-09-series-de-taylor-maclaurin-y-serie-binomial) cerramos la Unidad 3 con series de Taylor y serie binomial. Ahora iniciamos la **Unidad 4: Cálculo Integral en Varias Variables**, extendiendo la integral definida al plano `$xy$` para calcular volúmenes, valores promedio y agregados bidimensionales (Zill & Wright, Sec. 14.1–14.3).

Muchas veces una integral iterada escrita en el orden `$dy\,dx$` resulta imposible de evaluar de forma elemental (como `$\int e^{y^2}\,dy$`), pero al dibujar la región e invertir los límites a `$dx\,dy$`, aparece un factor `$x$` o `$y$` que habilita una sustitución inmediata.

## Definición de Variables y Supuestos

- `$R \subset \mathbb{R}^2$`: región plana cerrada y acotada sobre la cual se integra `$f(x, y)$`.
- **Región Tipo I:** `$a \le x \le b$`, `$g_1(x) \le y \le g_2(x)$` (barrido interno vertical `$dy$`).
- **Región Tipo II:** `$c \le y \le d$`, `$h_1(y) \le x \le h_2(y)$` (barrido interno horizontal `$dx$`).

## Desarrollo Analítico y Visual

### Paso 1: Integración Parcial y Teorema de Fubini

En una **integral iterada**, la integral interna trata a la otra variable como constante. Por el **Teorema de Fubini**, si `$f(x, y)$` es continua sobre el rectángulo `$R = [a, b] \times [c, d]$`:

$$
\iint_R f(x, y)\,dA = \int_a^b \int_c^d f(x, y)\,dy\,dx = \int_c^d \int_a^b f(x, y)\,dx\,dy.
$$

Si `$f(x, y) \ge 0$` sobre `$R$`, la integral doble mide exactamente el **volumen** del sólido bajo la superficie `$z = f(x, y)$` y sobre `$R$`. Si `$f(x, y) = 1$`, la integral entrega el **área** de `$R$`.

**Ejemplo resuelto 1 (región Tipo I y volumen):** Calcular el volumen del sólido bajo `$z = 4 - x - y$` sobre la región `$R$` acotada por `$y = x^2$` y `$y = 2x$`.

1. **Intersecciones:** `$x^2 = 2x \implies x = 0$` y `$x = 2$`. En `$[0, 2]$`, `$2x \ge x^2$`, luego `$R$` es Tipo I: `$0 \le x \le 2$`, `$x^2 \le y \le 2x$`.
2. **Evaluación iterada:**
   $$
   \begin{align*}
   V &= \int_0^2 \int_{x^2}^{2x} (4 - x - y)\,dy\,dx = \int_0^2 \left[(4 - x)y - \frac{y^2}{2}\right]_{x^2}^{2x}\,dx \\
   &= \int_0^2 \left[8x - 2x^2 - 2x^2 - \left(4x^2 - x^3 - \frac{x^4}{2}\right)\right]\,dx \\
   &= \int_0^2 \left(8x - 8x^2 + x^3 + \frac{1}{2}x^4\right)\,dx = \left[4x^2 - \frac{8}{3}x^3 + \frac{1}{4}x^4 + \frac{1}{10}x^5\right]_0^2 \\
   &= 16 - \frac{64}{3} + 4 + \frac{32}{10} = \frac{28}{15} \approx 1.867.
   \end{align*}
   $$

### Paso 2: Inversión del Orden de Integración

Cuando una integral iterada contiene un integrando sin antiderivada elemental en la variable interna, seguimos tres pasos estrictos:
1. **Leer las desigualdades** de la integral original y **dibujar la región `$R$`** identificando todas sus fronteras.
2. **Cambiar el sentido del barrido** (de vertical `$dy$` a horizontal `$dx$`, o viceversa) determinando las nuevas cotas izquierda-derecha y abajo-arriba.
3. **Evaluar** la nueva integral iterada.

**Ejemplo resuelto 2 (inversión de límites):** Evaluar `$\int_0^2 \int_{x^2}^4 x e^{y^2}\,dy\,dx$` (Zill & Wright, Sec. 14.3, Ej. 5).

Como `$e^{y^2}$` no tiene antiderivada elemental en `$y$`, dibujamos `$R$`: `$0 \le x \le 2$` y `$x^2 \le y \le 4$`. Al invertir al **Tipo II** (barrido horizontal `$dx$`):
- `$y$` varía desde `$0$` hasta `$4$`.
- Para cada `$y$` fijo, `$x$` entra en `$x = 0$` y sale en la parábola `$x = \sqrt{y}$`.

$$
\begin{align*}
\int_0^2 \int_{x^2}^4 x e^{y^2}\,dy\,dx &= \int_0^4 \int_0^{\sqrt{y}} x e^{y^2}\,dx\,dy = \int_0^4 e^{y^2} \left[\frac{x^2}{2}\right]_0^{\sqrt{y}}\,dy \\
&= \frac{1}{2}\int_0^4 y e^{y^2}\,dy = \frac{1}{4}\big[e^{y^2}\big]_0^4 = \frac{1}{4}\big(e^{16} - 1\big).
\end{align*}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c10-regiones-tipo1-tipo2-light.svg" alt="Regiones Tipo I con barrido dy y Tipo II con barrido dx para Teorema de Fubini." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c10-regiones-tipo1-tipo2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: regiones de integración Tipo I con barrido vertical dy (izquierda) y Tipo II con barrido horizontal dx sobre y = x² (derecha).</figcaption>
</figure>

> **Error común:** Intercambiar simplemente los límites de integración sin dibujar la región. Invertir `$\int_0^2 \int_{x^2}^4$` a `$\int_{x^2}^4 \int_0^2$` es inválido porque deja una variable `$x$` en los límites externos, cuando los límites de la integral exterior siempre deben ser constantes numéricas.

### Paso 3: Valor Promedio Bidimensional

El valor promedio de una función integrable `$f(x, y)$` sobre una región `$R$` de área `$A(R) = \iint_R 1\,dA$` es:

$$
\bar{f} = \frac{1}{A(R)} \iint_R f(x, y)\,dA.
$$

> **Intuición económica:** Si `$f(x, y)$` representa el precio por metro cuadrado de suelo urbano en una ciudad rectangular o poligonal `$R$`, el valor promedio `$\bar{f}$` corresponde al precio medio del suelo en todo el distrito, ponderado de manera continua por el área.

## Mini-glosario

- **Teorema de Fubini**: teorema que garantiza la igualdad de los dos órdenes de integración iterada para funciones continuas.
- **Inversión del orden de integración**: cambio entre descripción Tipo I (`$dy\,dx$`) y Tipo II (`$dx\,dy$`) mediante el dibujo de la región `$R$`.

> **Siguiente paso:** En la [Clase 10B: Coordenadas Polares y Aplicaciones a Probabilidad y Economía](/cursos/matematicas-iii/matematicas-iii-10b-clase-10b-coordenadas-polares-probabilidad-y-economia) transformaremos integrales dobles a polares y aplicaremos integrales iteradas a densidades conjuntas y economía urbana.
