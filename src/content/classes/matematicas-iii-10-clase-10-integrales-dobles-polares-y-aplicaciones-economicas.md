---
title: "Clase 10: Integrales Dobles, Polares y Aplicaciones Económicas"
course: "matematicas-iii"
order: 10
classType: "clase"
description: "Integrales iteradas en regiones rectangulares y generales, Teorema de Fubini, volúmenes, cambio a coordenadas polares y aplicaciones a probabilidad y economía."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-9"
math: true
interactive: true
unit: "Unidad 4: Cálculo Integral en Varias Variables"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 09](/cursos/matematicas-iii/matematicas-iii-09-clase-09-series-de-taylor-maclaurin-y-serie-binomial) cerramos la Unidad 3 con series de Taylor y serie binomial. Ahora desarrollamos completa la **Unidad 4 —Cálculo Integral de Funciones en Varias Variables—**, extendiendo la integral definida al plano bidimensional para calcular volúmenes, probabilidades conjuntas y agregados económicos espaciales (Zill & Wright, Cap. 14, Sec. 14.1–14.3, 14.5).

## Definición de Variables y Supuestos

- `$R \subset \mathbb{R}^2$`: región cerrada y acotada de integración en el plano `$xy$`.
- `$dA = dy\,dx$` o `$dx\,dy$`: diferencial de área en coordenadas cartesianas.
- `$dA = r\,dr\,d\theta$`: diferencial de área en coordenadas polares, con jacobiano `$r \ge 0$`.
- `$f_{X,Y}(x, y) \ge 0$`: función de densidad conjunta de dos variables aleatorias continuas.

## Desarrollo Analítico y Visual

Formulamos el Teorema de Fubini para regiones tipo I y tipo II, practicamos la inversión del orden de integración, introducimos coordenadas polares y resolvemos aplicaciones probabilísticas y económicas.

### Paso 1: Integrales Iteradas y Teorema de Fubini

Si `$f(x, y) \ge 0$` es continua sobre `$R$`, la integral doble `$\iint_R f(x, y)\,dA$` mide el **volumen** bajo la superficie `$z = f(x, y)$` sobre `$R$` (y cuando `$f(x, y) = 1$`, mide el **área** de `$R$`, Zill & Wright, Sec. 14.1).

Por el **Teorema de Fubini** (Zill & Wright, Teor. 14.3.1), toda región plana regular se integra iteradamente en dos órdenes:

1. **Región Tipo I** `$a \le x \le b, \; g_1(x) \le y \le g_2(x)$`: barrido vertical primero en `$y$`, luego horizontal en `$x$`: `$\int_a^b \int_{g_1(x)}^{g_2(x)} f(x, y)\,dy\,dx$`.
2. **Región Tipo II** `$c \le y \le d, \; h_1(y) \le x \le h_2(y)$`: barrido horizontal primero en `$x$`, luego vertical en `$y$`: `$\int_c^d \int_{h_1(y)}^{h_2(y)} f(x, y)\,dx\,dy$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c10-regiones-tipo1-tipo2-light.svg" alt="Regiones Tipo I (barrido dy) y Tipo II (barrido dx) para teorema de Fubini." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c10-regiones-tipo1-tipo2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: regiones de integración Tipo I con barrido vertical dy (izquierda) y Tipo II con barrido horizontal dx en y = x² (derecha).</figcaption>
</figure>

### Paso 2: Inversión del Orden de Integración

Muchas integrales iteradas parecen imposibles en un orden —como `$\int_0^2 \int_{x^2}^4 x e^{y^2}\,dy\,dx$`, porque `$e^{y^2}$` no tiene antiderivada elemental en `$y$`—. Dibujando `$R$` e invirtiendo a Tipo II —`$0 \le y \le 4, \; 0 \le x \le \sqrt{y}$`, Zill & Wright, Ej. 5— la integral se resuelve al instante:

$$
\begin{align*}
\iint_R x e^{y^2}\,dA &= \int_0^4 \int_0^{\sqrt{y}} x e^{y^2}\,dx\,dy \\
&= \int_0^4 \frac{1}{2}y e^{y^2}\,dy = \left[\frac{1}{4}e^{y^2}\right]_0^4 = \frac{1}{4}(e^{16} - 1).
\end{align*}
$$

> **Common misconception:** Invertir el orden de integración intercambiando simplemente los límites de las dos integrales sin volver a despejar las fronteras sobre el dibujo de `$R$`. Si los límites dependen de variables, intercambiar `$dx\,dy$` exige reescribir las desigualdades que definen `$R$`.

### Paso 3: Integrales Dobles en Coordenadas Polares

Cuando `$R$` es circular o el integrando contiene `$x^2 + y^2$`, pasamos a coordenadas polares `$x = r\cos\theta$`, `$y = r\sin\theta$`, `$x^2 + y^2 = r^2$`, sin olvidar el **factor jacobiano `$r$`** (Zill & Wright, Sec. 14.5, Fig. 14.5.1):

$$
\iint_R f(x, y)\,dA = \int_\alpha^\beta \int_{g_1(\theta)}^{g_2(\theta)} f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta.
$$

Por ejemplo, sobre el sector en el primer cuadrante entre `$y = x$` y el eje `$y$` dentro de `$x^2 + y^2 = 8$` (Zill & Wright, Ej. 2, Fig. 14.5.4):

$$
\int_0^2 \int_x^{\sqrt{8-x^2}} \frac{1}{5 + x^2 + y^2}\,dy\,dx = \int_{\pi/4}^{\pi/2} \int_0^{\sqrt{8}} \frac{r}{5 + r^2}\,dr\,d\theta = \frac{\pi}{8}\ln\frac{13}{5}.
$$

### Paso 4: Aplicaciones a la Probabilidad y a las Ciencias Económicas

En **probabilidad bivariada** —base de la econometría—, una función de densidad conjunta `$f_{X,Y}(x, y) \ge 0$` cumple `$\iint_{\mathbb{R}^2} f_{X,Y}(x, y)\,dA = 1$`. La probabilidad de un evento `$A \subset \mathbb{R}^2$` y el valor esperado conjunto son:

$$
P\big((X, Y) \in A\big) = \iint_A f_{X,Y}(x, y)\,dA, \qquad E[g(X, Y)] = \iint_{\mathbb{R}^2} g(x, y) f_{X,Y}(x, y)\,dA.
$$

En **economía urbana y regional** (Zill & Wright, Sec. 14.5, Ej. 37), si la densidad poblacional decae exponencialmente desde el distrito comercial central según `$D(r) = D_0 e^{-r/d}$`, la población total en un radio `$R$` es `$P = \int_0^{2\pi} \int_0^R D_0 e^{-r/d} r\,dr\,d\theta$`, integrando por partes en `$r$`. Asimismo, el **valor promedio** de una función de beneficio o utilidad sobre una región de parámetros `$R$` es `$f_{\text{pro}} = \frac{1}{\text{Área}(R)}\iint_R f(x, y)\,dA$`.

> **Intuición económica:** En modelos de riesgo crediticio o portafolios con dos activos de rendimientos aleatorios `$(X, Y)$`, la probabilidad de incumplimiento conjunto o de superar un umbral de rentabilidad `$X + Y \ge k$` es exactamente una integral doble de `$f_{X,Y}$` sobre el semiplano correspondiente.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c10-region-polar-light.svg" alt="Región polar 0 <= r <= sqrt(8) y pi/4 <= theta <= pi/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c10-region-polar-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: sector polar R definido por 0 ≤ r ≤ √8 y π/4 ≤ θ ≤ π/2 con malla radial y diferencial de área r dr dθ.</figcaption>
</figure>

### Simulador Interactivo: Integrales Dobles y Regiones Polares

Explora el cambio de límites de integración en regiones Tipo I/II y el cálculo de volúmenes en coordenadas polares:

<eco-lab model="integrales-dobles-regiones" layout="3"></eco-lab>

## Mini-glosario

- **Teorema de Fubini**: teorema que permite evaluar una integral doble como dos integrales simples iteradas en orden `$dy\,dx$` o `$dx\,dy$`.
- **Diferencial polar `$r\,dr\,d\theta$`**: elemento de área en coordenadas polares que incorpora el factor jacobiano `$r$`.
- **Densidad conjunta**: función no negativa `$f_{X,Y}(x, y)$` cuya integral doble sobre todo el plano vale `1`.

> **What's next:** Pon a prueba todo el curso con las cuatro prácticas de parcial, comenzando por la [Práctica 01: Parcial 1 —Técnicas de Integración—](/cursos/matematicas-iii/matematicas-iii-11-practica-01-parcial-1-tecnicas-de-integracion).
