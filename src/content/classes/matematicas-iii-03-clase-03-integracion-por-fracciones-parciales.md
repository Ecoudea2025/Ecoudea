---
title: "Clase 03: Integración por Fracciones Parciales"
course: "matematicas-iii"
order: 3
classType: "clase"
description: "Descomposición en fracciones parciales para factores lineales y cuadráticos irreducibles, división larga en fracciones impropias y método de encubrimiento."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-2"
math: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 02](/cursos/matematicas-iii/matematicas-iii-02-clase-02-integracion-y-sustituciones-trigonometricas) resolvimos integrales con radicales mediante sustituciones trigonométricas. Ahora cubrimos el subtema `1.5` de la Unidad 1: **integración por fracciones parciales**, que descompone cocientes de polinomios en términos logarítmicos y arcotangentes elementales —Zill & Wright, Sec. 7.6—.

## Definición de Variables y Supuestos

- `$f(x) = \frac{p(x)}{q(x)}$`: función racional con `$q(x) \neq 0$` y polinomios sin factores comunes.
- **Fracción propia**: `$\operatorname{grado}(p) < \operatorname{grado}(q)$`.
- `$A_i, B_i, C_i \in \mathbb{R}$`: coeficientes indeterminados de la descomposición.

## Desarrollo Analítico y Visual

Establecemos el paso previo obligatorio de división larga para fracciones impropias, los cuatro casos de factorización de `$q(x)$` y el atajo de encubrimiento de Heaviside.

### Paso 1: División Larga y los Cuatro Casos de Descomposición

Si `$\operatorname{grado}(p) \ge \operatorname{grado}(q)$`, **siempre** se ejecuta primero la división larga de polinomios para escribir `$\frac{p(x)}{q(x)} = c(x) + \frac{r(x)}{q(x)}$`, donde `$\operatorname{grado}(r) < \operatorname{grado}(q)$`. Luego se factoriza `$q(x)$` en factores lineales y cuadráticos irreducibles sobre `$\mathbb{R}$` —Zill & Wright, Sec. 7.6—:

| Tipo de factor en `$q(x)$` | Términos en la descomposición parcial |
| :--- | :--- |
| Lineal distinto `$(ax + b)$` | `$\frac{A}{ax + b}$` |
| Lineal repetido `$(ax + b)^n$` | `$\frac{A_1}{ax+b} + \frac{A_2}{(ax+b)^2} + \cdots + \frac{A_n}{(ax+b)^n}$` |
| Cuadrático irreducible `$(ax^2 + bx + c)$` | `$\frac{Ax + B}{ax^2 + bx + c}$` |
| Cuadrático repetido `$(ax^2 + bx + c)^n$` | `$\frac{A_1 x + B_1}{ax^2+bx+c} + \cdots + \frac{A_n x + B_n}{(ax^2+bx+c)^n}$` |

> **Common misconception:** Aplicar fracciones parciales directamente a una fracción impropia como `$\frac{x^3 - 2x}{x^2 + 3x + 2}$` sin hacer primero la división larga. Si omites la división, el sistema algebraico queda inconsistente o pierde el término polinomial `$x - 3$`.

### Paso 2: Método de Encubrimiento y Factores Lineales Repetidos

Para factores lineales distintos, el **método de encubrimiento** evalúa cada coeficiente de forma inmediata tapando el factor correspondiente en el denominador. Por ejemplo, para `$\frac{x^2 + 4x - 1}{(x-1)(x-2)(x+3)}$`, el coeficiente `$A$` sobre `$x - 1$` se obtiene evaluando el resto en `$x = 1$`: `$A = \frac{1 + 4 - 1}{(1-2)(1+3)} = -1$`.

Cuando aparecen factores cuadráticos irreducibles —discriminante `$b^2 - 4ac < 0$`—, se separa el numerador `$Ax + B$` en un múltiplo de la derivada del denominador —que produce `$\ln$`— más una constante sobre el cuadrado completado —que produce `$\arctan$`—.

Calculemos el área bajo `$f(x) = \frac{1}{x(x + 1)}$` sobre `$\left[\frac{1}{2}, 2\right]$` —Zill & Wright, Ej. 2, Fig. 7.6.1—:

$$
\begin{align*}
A = \int_{1/2}^2 \frac{1}{x(x+1)}\,dx &= \int_{1/2}^2 \left(\frac{1}{x} - \frac{1}{x+1}\right)\,dx \\
&= \left[\ln\left\lvert \frac{x}{x+1} \right\rvert\right]_{1/2}^2 = \ln\frac{2}{3} - \ln\frac{1}{3} = \ln 2 \approx 0.6931.
\end{align*}
$$

> **Intuición económica:** La descomposición `$\frac{1}{P(K - P)} = \frac{1}{K}\left(\frac{1}{P} + \frac{1}{K - P}\right)$` es exactamente el paso algebraico que permite integrar la **ecuación logística de difusión tecnológica** y obtener la curva S de saturación de mercado que veremos en la Unidad 2.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c03-fracciones-parciales-light.svg" alt="Ramas de 1/(x(x+1)) con asíntotas en x=-1 y x=0 y área sombreada en [0.5, 2]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c03-fracciones-parciales-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición de 1/[x(x+1)] con asíntotas verticales en x = −1 y x = 0; el área sombreada en [0.5, 2] vale ln 2 ≈ 0.693.</figcaption>
</figure>

### Paso 3: Ejemplo Combinado —Fracción Impropia + Factores Lineales—

Evaluemos `$\int \frac{x^3 - 2x}{x^2 + 3x + 2}\,dx$` —Zill & Wright, Ej. 8—:

1. **División larga**: `$\frac{x^3 - 2x}{x^2 + 3x + 2} = x - 3 + \frac{5x + 6}{(x + 1)(x + 2)}$`.
2. **Encubrimiento en el residuo**: en `$x = -1$`, `$A = \frac{1}{1} = 1$`; en `$x = -2$`, `$B = \frac{-4}{-1} = 4$`.
3. **Integración término a término**:

$$
\int \frac{x^3 - 2x}{x^2 + 3x + 2}\,dx = \frac{1}{2}x^2 - 3x + \ln\lvert x + 1 \rvert + 4\ln\lvert x + 2 \rvert + C.
$$

> **Intuición económica:** En modelos macroeconómicos de retardos distribuidos y funciones racionales de respuesta al impulso, descomponer una función de transferencia racional en fracciones simples separa los distintos modos exponenciales de ajuste de corto y largo plazo.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c03-racional-impropia-light.svg" alt="Fracción impropia (x^3-2x)/(x^2+3x+2) con asíntota oblicua y = x - 3." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c03-racional-impropia-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: función racional impropia (x³ − 2x)/(x² + 3x + 2) convergiendo hacia su asíntota oblicua y = x − 3 en los extremos.</figcaption>
</figure>

## Mini-glosario

- **Fracción propia**: cociente de polinomios donde el grado del numerador es estrictamente menor que el del denominador.
- **Factor cuadrático irreducible**: polinomio cuadrático `$ax^2 + bx + c$` con `$b^2 - 4ac < 0$` que no admite raíces reales.
- **Método de encubrimiento**: técnica de evaluación en raíces reales simples para hallar coeficientes parciales sin resolver sistemas de ecuaciones.

> **What's next:** En la [Clase 04](/cursos/matematicas-iii/matematicas-iii-04-clase-04-formas-indeterminadas-lhopital-e-integrales-impropias) cerramos la Unidad 1 estudiando **formas indeterminadas, regla de L'Hôpital** e **integrales impropias** sobre intervalos no acotados y discontinuidades infinitas.
