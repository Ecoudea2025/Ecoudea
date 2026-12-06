---
title: "Clase 06: Trigonométricas, Inversas, Exponenciales y Logaritmos"
course: "matematicas-i"
order: 6
classType: "clase"
description: "Funciones circulares, gráficas e identidades trigonométricas, funciones inversas, exponenciales, logarítmicas y ecuaciones."
math: true
unit: "Unidad 3: Desigualdades y Funciones"
conceptos: ["Funciones trigonométricas", "Funciones inversas", "Función exponencial", "Logaritmo natural"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con el álgebra de funciones y transformaciones de la [Clase 05](/cursos/matematicas-i/matematicas-i-clase-05-desigualdades-valor-absoluto-y-funciones), cerramos la **Unidad 3** (`3.5` a `3.9` del programa oficial) incorporando las **funciones trascendentes** de Zill Sec. 1.4–1.6 (Zill & Wright, 2011; Grajales et al., 2015).

Mientras los polinomios modelan costos estáticos, las funciones exponenciales y logarítmicas gobiernan la capitalización continua, el crecimiento económico y las tasas porcentuales, y las trigonométricas modelan ciclos estacionales y fluctuaciones periódicas.

## Definición de Variables y Supuestos

- `$t \in \mathbb{R}$`: ángulo medido en **radianes** sobre el círculo unitario `$x^2 + y^2 = 1$`.
- `$A, B, C, D$`: amplitud `$(|A|)$`, frecuencia `$(2\pi/B)$`, fase `$(-C/B)$` y desplazamiento vertical en `$y = D + A\sin(Bx + C)$`.
- `$f^{-1}$`: función inversa de una función inyectiva `$f$`.
- `$b > 0, b \ne 1$`: base de la función exponencial `$b^x$` y logarítmica `$\log_b x$`.

## Desarrollo Analítico y Visual

Estudiamos las seis funciones trigonométricas, el criterio de invertibilidad, las trigonométricas inversas y el par exponencial-logaritmo.

### Paso 1: Funciones Trigonométricas e Identidades Clave

Sobre el círculo unitario, un ángulo de `$t$` radianes determina el punto `$(\cos t, \sin t)$`. De allí se definen `$\tan t = \frac{\sin t}{\cos t}$`, `$\cot t = \frac{\cos t}{\sin t}$`, `$\sec t = \frac{1}{\cos t}$` y `$\csc t = \frac{1}{\sin t}$`. Sus identidades fundamentales provienen de `$x^2 + y^2 = 1$`:

$$
\sin^2 x + \cos^2 x = 1, \qquad 1 + \tan^2 x = \sec^2 x, \qquad \sin(2x) = 2\sin x \cos x \tag{M1-6.1}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/trigonometricas-light.svg" alt="Gráficas de sen(x), cos(x) y tan(x) con sus asíntotas verticales en múltiplos impares de π/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/trigonometricas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: periodicidad de sen(x) y cos(x) frente a las asíntotas verticales de tan(x).</figcaption>
</figure>

### Paso 2: Funciones Uno a Uno e Inversas

Una función es **inyectiva (uno a uno)** si supera la **prueba de la recta horizontal**. Si `$f$` es inyectiva con dominio `$X$` y rango `$Y$`, existe una única inversa `$f^{-1}: Y \to X$` que satisface `$f(f^{-1}(x)) = x$` y `$f^{-1}(f(x)) = x$`. Sus gráficas son simétricas respecto a `$y = x$`.

Para invertir funciones periódicas como `$\sin x, \cos x, \tan x$`, se restringen sus dominios a intervalos donde sean monótonas:

- `$\arcsin x = \sin^{-1} x$`: dominio `$[-1, 1]$`, rango `$\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$`.
- `$\arccos x = \cos^{-1} x$`: dominio `$[-1, 1]$`, rango `$[0, \pi]$`.
- `$\arctan x = \tan^{-1} x$`: dominio `$(-\infty, \infty)$`, rango `$\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$`.

> **Common misconception:** Escribir `$\sin^{-1} x = \frac{1}{\sin x}$`. El superíndice `$-1$` en `$\sin^{-1} x$` denota **función inversa**, nunca recíproco multiplicativo (que se escribe `$\csc x$`—.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/inversas-trig-light.svg" alt="Reflexión de sen(x) sobre y=x para obtener arcsen(x) y gráfica de arctan(x) con asíntotas y = ±π/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/inversas-trig-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: funciones trigonométricas inversas arcsen(x) y arctan(x).</figcaption>
</figure>

### Paso 3: Funciones Exponenciales, Logarítmicas y Ecuaciones

Para `$b > 0, b \ne 1$`, `$f(x) = b^x$` tiene dominio `$\mathbb{R}$`, rango `$(0, \infty)$`, intercepto `$(0, 1)$` y asíntota horizontal `$y = 0$`. Su inversa es `$y = \log_b x \iff x = b^y$`, con dominio `$(0, \infty)$` y asíntota vertical `$x = 0$`.

Cuando `$b = e = \lim_{x \to \infty}(1 + 1/x)^x \approx 2.71828$`, se obtiene el par natural `$e^x$` y `$\ln x$`. Las leyes de los logaritmos permiten resolver ecuaciones exponenciales mediante la fórmula de **cambio de base**:

$$
\ln(MN) = \ln M + \ln N, \qquad \ln(M^c) = c\ln M, \qquad \log_b N = \frac{\ln N}{\ln b} \tag{M1-6.2}
$$

> **Intuición económica:** En capitalización continua `$A(t) = P e^{rt}$`, el tiempo necesario para duplicar un capital se despeja tomando logaritmo natural: `$2P = P e^{rt} \implies t = \frac{\ln 2}{r} \approx \frac{0.693}{r}$` —la regla del `$\approx 70$` en finanzas—.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/exp-log-light.svg" alt="Comparación de crecimiento y decaimiento exponencial b^x y simetría entre e^x y ln(x) respecto a y=x." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/exp-log-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comportamiento exponencial según la base b y simetría inversa entre e^x y ln(x).</figcaption>
</figure>

> **Intuición económica:** Los logaritmos linealizan relaciones multiplicativas: una función de producción `$Y = A K^\alpha L^\beta$` se convierte en `$\ln Y = \ln A + \alpha \ln K + \beta \ln L$`, base de la econometría lineal.

## Mini-glosario

- **Función inyectiva (uno a uno):** Función en la que cada valor del rango proviene de un único valor del dominio.
- **Amplitud y periodo:** Mitad de la altura pico-a-pico `$(|A|)$` y longitud mínima de repetición `$(2\pi/B)$` de una onda sinusoidal.
- **Logaritmo natural:** Exponente al que debe elevarse `$e$` para obtener `$x$` `$(y = \ln x \iff e^y = x)$`.

> **What's next:** En la [Clase 07: Límites, Continuidad y Comportamiento Asintótico](/cursos/matematicas-i/matematicas-i-clase-07-limites-y-continuidad) iniciamos la Unidad 4 analizando el comportamiento de todas estas familias funcionales cerca de huecos, saltos y en el infinito.
