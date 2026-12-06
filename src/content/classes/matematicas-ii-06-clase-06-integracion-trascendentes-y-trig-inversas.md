---
title: "Clase 06: Integración de Trascendentes y Trigonométricas Inversas"
course: "matematicas-ii"
order: 6
classType: "clase"
description: "Integración de funciones logarítmicas y exponenciales, derivación e integración de trigonométricas inversas y modelos de capitalización."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-5"
math: true
interactive: true
unit: "Unidad 3: Funciones Trascendentes"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 05](/cursos/matematicas-ii/matematicas-ii-05-clase-05-teorema-fundamental-sustitucion-y-area-entre-curvas) cerramos la Unidad 2 con el TFC, la sustitución `$u$` y el cálculo de áreas y excedentes. Ahora iniciamos la **Unidad 3 —Funciones Trascendentes—** extendiendo el repertorio de integración a logaritmos, exponenciales y funciones trigonométricas inversas (Zill & Wright, Sec. 3.7, 5.2, 5.5).

En economía financiera y crecimiento, las tasas proporcionales generan logaritmos al integrar y exponenciales al invertir la relación; a su vez, integrales racionales irreducibles como `$\int \frac{1}{1+x^2}\,dx$` aparecen en distribuciones de probabilidad tipo Cauchy y en la transformación de elasticidades.

## Definición de Variables y Supuestos

- `$u = g(x)$`: función diferenciable tal que `$du = g'(x)\,dx$`.
- `$b > 0, b \neq 1$`: base exponencial real positiva.
- `$a > 0$`: parámetro de escala en integrales con raíces cuadráticas o sumas de cuadrados.
- `$r$`: tasa de interés o crecimiento instantáneo continuo.

## Desarrollo Analítico y Visual

Establecemos las reglas de integración para exponenciales y logaritmos, deducimos las derivadas de las funciones trigonométricas inversas mediante derivación implícita y las convertimos en fórmulas de antiderivación.

### Paso 1: Integración de Funciones Logarítmicas y Exponenciales

Cuando `$n = -1$` en la regla de la potencia, la antiderivada natural es el logaritmo del valor absoluto. Para toda `$u \neq 0$` y `$b > 0$` con `$b \neq 1$`:

$$
\begin{align*}
\int \frac{1}{u}\,du &= \ln \lvert u \rvert + C, \\
\int e^u\,du &= e^u + C, \\
\int b^u\,du &= \frac{b^u}{\ln b} + C.
\end{align*}
$$

Al combinar la sustitución `$u$` con identidades trigonométricas básicas obtenemos también las integrales de tangente, cotangente, secante y cosecante:

$$
\begin{align*}
\int \tan u\,du &= -\ln \lvert \cos u \rvert + C = \ln \lvert \sec u \rvert + C, \\
\int \cot u\,du &= \ln \lvert \sin u \rvert + C, \\
\int \sec u\,du &= \ln \lvert \sec u + \tan u \rvert + C.
\end{align*}
$$

> **Intuición económica:** Si una firma registra una tasa instantánea de depreciación de capital `$K'(t) = -r K(t)$`, la razón relativa `$\frac{K'(t)}{K(t)} = -r$` se integra directamente mediante `$\int \frac{1}{K}\,dK = \ln \lvert K \rvert$`. El logaritmo convierte el crecimiento multiplicativo en una relación lineal aditiva en el tiempo.

> **Common misconception:** Omitir el valor absoluto en `$\int \frac{1}{u}\,du = \ln \lvert u \rvert + C$` o dividir erróneamente por `$\ln b$` al derivar `$b^u$` en vez de al integrarlo. Cuando `$u < 0$`, `$\ln(u)$` no está definido en los reales, pero `$\frac{d}{du}\ln(-u) = \frac{-1}{-u} = \frac{1}{u}$`, de modo que `$\ln \lvert u \rvert$` cubre ambos signos.

### Paso 2: Funciones Trigonométricas Inversas (Derivación e Integración)

Restringiendo el dominio de `$\sin x$`, `$\tan x$` y `$\sec x$` a intervalos donde son uno a uno (Zill & Wright, Sec. 3.7, Fig. 3.7.1–3.7.2), definimos sus inversas `$y = \arcsin x$` para `$x \in [-1, 1]$`, `$y = \arctan x$` para `$x \in \mathbb{R}$` y `$y = \operatorname{arcsec} x$` para `$\lvert x \rvert \ge 1$`.

Derivando implícitamente `$\sin y = x$` se obtiene `$\cos y \frac{dy}{dx} = 1$`. Como `$\cos y = \sqrt{1 - \sin^2 y} = \sqrt{1 - x^2} > 0$` en `$(-\frac{\pi}{2}, \frac{\pi}{2})$`, resulta:

$$
\begin{align*}
\frac{d}{dx}\arcsin u &= \frac{u'}{\sqrt{1 - u^2}}, \qquad \lvert u \rvert < 1, \\
\frac{d}{dx}\arctan u &= \frac{u'}{1 + u^2}, \\
\frac{d}{dx}\operatorname{arcsec} u &= \frac{u'}{\lvert u \rvert \sqrt{u^2 - 1}}, \qquad \lvert u \rvert > 1.
\end{align*}
$$

Invirtiendo estas derivadas con un parámetro de escala `$a > 0$` —mediante sustitución `$w = u/a$`— obtenemos las tres integrales fundamentales asociadas:

$$
\begin{align*}
\int \frac{du}{\sqrt{a^2 - u^2}} &= \arcsin\!\left(\frac{u}{a}\right) + C, \\
\int \frac{du}{a^2 + u^2} &= \frac{1}{a}\arctan\!\left(\frac{u}{a}\right) + C, \\
\int \frac{du}{u\sqrt{u^2 - a^2}} &= \frac{1}{a}\operatorname{arcsec}\!\left(\frac{\lvert u \rvert}{a}\right) + C.
\end{align*}
$$

> **Espacio para gráfica 1:** Gráfica dual en `style.py` basada en Zill & Wright, Fig. 3.7.1 y Fig. 3.7.2. Panel izquierdo: `$y = \sin x$` restringida a `$[-\pi/2, \pi/2]$` en rojo sólido, su inversa `$y = \arcsin x$` en azul sólido y la recta espejo `$y = x$` punteada en gris. Panel derecho: `$y = \tan x$` en `$(-\pi/2, \pi/2)$` con asíntotas verticales `$x = \pm \pi/2$` y `$y = \arctan x$` con asíntotas horizontales `$y = \pm \pi/2$`.

### Paso 3: Estrategia de Reconocimiento (Logaritmo vs. Arcotangente vs. Completación de Cuadrados)

Un error habitual ante integrales racionales es confundir cuándo aparece un logaritmo y cuándo un arcotangente. Consideremos la familia con denominador cuadrático `$x^2 + 4$`:

| Integrando | Sustitución / Técnica | Resultado |
| :--- | :--- | :--- |
| `$\frac{x}{x^2 + 4}$` | `$u = x^2 + 4$`, `$du = 2x\,dx$` | `$\frac{1}{2}\ln(x^2 + 4) + C$` |
| `$\frac{1}{x^2 + 4}$` | Forma `$\frac{1}{u^2 + a^2}$` con `$a = 2$` | `$\frac{1}{2}\arctan\!\left(\frac{x}{2}\right) + C$` |
| `$\frac{1}{x^2 + 4x + 13}$` | Completar cuadrado: `$(x+2)^2 + 3^2$` | `$\frac{1}{3}\arctan\!\left(\frac{x+2}{3}\right) + C$` |
| `$\frac{2x + 5}{x^2 + 4}$` | Separar en `$\frac{2x}{x^2 + 4} + \frac{5}{x^2 + 4}$` | `$\ln(x^2 + 4) + \frac{5}{2}\arctan\!\left(\frac{x}{2}\right) + C$` |

Calculemos el valor presente continuo de un flujo de ingresos `$R(t) = 500 e^{-0.04 t}$` entre `$t = 0$` y `$t = 10$` años:

$$
\begin{align*}
VP &= \int_0^{10} 500 e^{-0.04 t}\,dt \\
&= 500 \left[\frac{e^{-0.04 t}}{-0.04}\right]_0^{10} \\
&= -12\,500\left(e^{-0.4} - 1\right) \approx 12\,500(1 - 0.6703) = 4\,121.00.
\end{align*}
$$

> **Intuición económica:** La integral `$\int_0^T R(t) e^{-rt}\,dt$` suma los infinitos flujos infinitesimales recibidos en cada instante `$t$`, descontados exponencialmente a tasa continua `$r$`. La antiderivada de `$e^{-rt}$` incorpora automáticamente el factor `$-\frac{1}{r}$`, equivalente al multiplicador de perpetuidad cuando `$T \to \infty$`.

> **Espacio para gráfica 2:** Gráfica en `style.py` que muestra el flujo descontado `$f(t) = 500 e^{-0.04 t}$` en `azul` sobre `$t \in [0, 10]$`, comparada con el flujo nominal constante `$R = 500$` en gris discontinuo. Rellenar el área bajo `$f(t)$` en `azul` translúcido (`alpha=0.22`) etiquetada `$VP \approx 4\,121.00$` y el área entre `$500$` y `$f(t)$` en `naranja` suave como costo de oportunidad temporal del dinero.


### Simulador Interactivo: Capitalización y Descuento Continuo

Ajusta la tasa $r$ para comparar crecimiento exponencial, modelo logístico y factor de valor presente continuo $e^{-rt}$:

<eco-lab model="edos-crecimiento-logistico" layout="3"></eco-lab>

## Mini-glosario

- **Valor absoluto en logaritmo**: inclusión de `$\lvert u \rvert$` en `$\int \frac{1}{u}\,du$` para garantizar validez tanto cuando `$u > 0$` como cuando `$u < 0$`.
- **Completación de cuadrados**: reescritura algebraica de `$ax^2 + bx + c$` en la forma `$a(x + h)^2 + k$` para aplicar fórmulas de arcotangente o arcoseno.
- **Valor presente continuo**: integral definida `$\int_0^T R(t)e^{-rt}\,dt$` que actualiza un flujo de caja continuo a tasa instantánea `$r$`.

> **What's next:** En la [Clase 07](/cursos/matematicas-ii/matematicas-ii-07-clase-07-ecuaciones-diferenciales-y-modelos-exponenciales) aplicaremos estas integrales trascendentes para resolver ecuaciones diferenciales separables y lineales, y analizar modelos dinámicos de crecimiento exponencial, decaimiento y logística de Verhulst.
