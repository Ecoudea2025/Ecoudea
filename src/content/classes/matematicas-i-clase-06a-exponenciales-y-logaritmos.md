---
title: "Clase 06A: Funciones Exponenciales y Logarítmicas"
course: "matematicas-i"
order: 9
classType: "clase"
description: "Función exponencial de base b y base e, capitalización continua, función logarítmica como inversa, leyes de los logaritmos y ecuaciones."
math: true
unit: "Unidad 3: Desigualdades y Funciones"
conceptos: ["Función exponencial", "Logaritmo natural", "Capitalización continua", "Leyes de los logaritmos"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con el estudio de las transformaciones y funciones algebraicas de la [Clase 05B](/cursos/matematicas-i/matematicas-i-clase-05b-funciones-y-transformaciones), iniciamos el estudio de las **funciones trascendentes**. Mientras los polinomios describen relaciones de crecimiento moderado, los procesos financieros y demográficos crecen de forma proporcional a su tamaño actual.

Las funciones exponenciales y logarítmicas gobiernan el interés compuesto, la capitalización continua, el crecimiento del PIB, el descuento intertemporal y la linealización de modelos multiplicativos en econometría.

## Definición de Variables y Supuestos

- $b > 0, b \ne 1$: base de la función exponencial $b^x$ y de su inversa $\log_b x$.
- $e = \lim_{n \to \infty}(1 + 1/n)^n \approx 2.71828$: constante de Euler, base del exponencial y logaritmo naturales.
- $P, r, t$: capital inicial, tasa de interés anual (en forma decimal) y tiempo en años.

## Desarrollo Analítico y Visual

### Paso 1: La Función Exponencial y el Número $e$

:::definicion Función exponencial

Para toda base $b > 0$ con $b \ne 1$, la función **exponencial** $f(x) = b^x$ tiene dominio $(-\infty, \infty)$, rango $(0, \infty)$, intercepto en $(0, 1)$ y asíntota horizontal en $y = 0$:
- Si $b > 1$, la función es estrictamente **creciente** (crecimiento exponencial).
- Si $0 < b < 1$, la función es estrictamente **decreciente** (decaimiento exponencial).

:::

Cuando el interés se capitaliza $n$ veces al año, un capital $P$ a tasa nominal $r$ crece a $A(t) = P\left(1 + \frac{r}{n}\right)^{nt}$. Al hacer $n \to \infty$ (capitalización instantánea), aparece de forma natural la constante $e \approx 2.71828$:

$$
A(t) = \lim_{n \to \infty} P\left(1 + \frac{r}{n}\right)^{nt} = P e^{rt} \tag{M1-6A.1}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/capitalizacion-continua-light.svg" alt="Comparación entre capitalización anual (n=1), trimestral (n=4), mensual (n=12) y continua P*exp(rt) como envolvente superior." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/capitalizacion-continua-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: convergencia de la capitalización discreta hacia la envolvente continua P e^(rt).</figcaption>
</figure>

#### Ejemplo resuelto 1: Comparación de regímenes de capitalización

Se invierten \$100 al $10\%$ anual ($r = 0.10$) durante $t = 10$ años. Compare el monto final con capitalización anual ($n = 1$), mensual ($n = 12$) y continua:

1. **Anual ($n = 1$):** $A = 100(1 + 0.10)^{10} = 100(1.1)^{10} \approx 259.37$ (\$259.37).
2. **Mensual ($n = 12$):** $A = 100\left(1 + \frac{0.10}{12}\right)^{120} \approx 270.70$ (\$270.70).
3. **Continua:** $A = 100 e^{0.10 \times 10} = 100 e^{1} \approx 271.83$ (\$271.83).

### Paso 2: Función Inversa y Logaritmos

Una función $f$ es **inyectiva (uno a uno)** si supera la **prueba de la recta horizontal** (ninguna horizontal la corta más de una vez). En tal caso existe una única inversa $f^{-1}$ tal que $f(f^{-1}(x)) = x$ y $f^{-1}(f(x)) = x$, cuya gráfica es la reflexión de $f$ respecto a la recta $y = x$.

Como $b^x$ es estrictamente monótona, admite inversa para todo $x > 0$: el **logaritmo en base $b$**:

$$
y = \log_b x \iff b^y = x, \qquad (x > 0) \tag{M1-6A.2}
$$

Cuando $b = e$ escribimos $\ln x = \log_e x$ (**logaritmo natural**), y cuando $b = 10$ escribimos $\log x = \log_{10} x$. Su dominio es $(0, \infty)$, su rango es $\mathbb{R}$, pasa por $(1, 0)$ y tiene asíntota vertical en $x = 0$.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/exp-log-light.svg" alt="Comparación de crecimiento y decaimiento exponencial b^x y simetría entre e^x y ln(x) respecto a y=x." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/exp-log-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: crecimiento y decaimiento exponencial (izquierda) y simetría entre e^x y ln(x) respecto a y = x (derecha).</figcaption>
</figure>

### Paso 3: Leyes de los Logaritmos y Ecuaciones Exponenciales

Para $M, N > 0$ y cualquier $c \in \mathbb{R}$, los logaritmos transforman productos en sumas, cocientes en restas y potencias en múltiplos, además de permitir el **cambio de base**:

$$
\ln(MN) = \ln M + \ln N, \quad \ln\left(\frac{M}{N}\right) = \ln M - \ln N, \quad \ln(M^c) = c\ln M, \quad \log_b N = \frac{\ln N}{\ln b} \tag{M1-6A.3}
$$

> **Error común:** Escribir $\ln(A + B) = \ln A + \ln B$ o $\frac{\ln A}{\ln B} = \ln(A - B)$. El logaritmo **no** distribuye sobre la suma ni convierte cocientes de logaritmos en logaritmos de restas; solo convierte el logaritmo de un producto o cociente en suma o resta.

#### Ejemplo resuelto 2: Tiempo de duplicación y ecuación logarítmica

1. **Tiempo de duplicación:** ¿En cuántos años se duplica un capital bajo capitalización continua a tasa $r$?
   $$
   2P = P e^{rt} \implies 2 = e^{rt} \implies \ln 2 = rt \implies t = \frac{\ln 2}{r} \approx \frac{0.693}{r}
   $$
   Por ejemplo, al $7\%$ anual ($r = 0.07$), el capital se duplica en $t \approx 0.693 / 0.07 \approx 9.9$ años (origen de la regla financiera del $70$).

2. **Ecuación logarítmica:** Resuelva $\ln(x + 2) + \ln(x - 1) = \ln 4$.
   - **Restricción de dominio:** exigimos $x + 2 > 0$ y $x - 1 > 0$, es decir, $x > 1$.
   - **Unificación:** $\ln\big((x + 2)(x - 1)\big) = \ln 4 \implies x^2 + x - 2 = 4 \implies x^2 + x - 6 = 0$.
   - Factorizando $(x + 3)(x - 2) = 0$ obtenemos $x = -3$ o $x = 2$. Como $x = -3$ viola $x > 1$, la **única solución** es $x = 2$.

> **Intuición económica:** En econometría, una función de producción Cobb-Douglas $Y = A K^\alpha L^\beta$ se linealiza tomando logaritmos naturales: $\ln Y = \ln A + \alpha \ln K + \beta \ln L$. Así, $\alpha$ y $\beta$ miden directamente las **elasticidades** del producto respecto al capital y al trabajo.

## Mini-glosario

- **Función inyectiva (uno a uno):** Función donde valores distintos del dominio producen imágenes distintas (supera la prueba de la recta horizontal).
- **Logaritmo natural ($\ln x$):** Exponente al que debe elevarse $e$ para obtener $x$.
- **Cambio de base:** Identidad $\log_b N = \ln N / \ln b$ que expresa cualquier logaritmo en términos del logaritmo natural.

> **Siguiente paso:** En la [Clase 06B: Funciones Trigonométricas e Inversas](/cursos/matematicas-i/matematicas-i-clase-06b-trigonometricas-e-inversas) completamos las funciones trascendentes estudiando las razones circulares, sus identidades y la restricción de dominios para invertirlas.
