---
title: "Clase 04A: Formas Indeterminadas y Regla de L'Hôpital"
course: "matematicas-iii"
order: 5
classType: "clase"
description: "Desarrollo completo de las siete formas indeterminadas con la regla de L'Hôpital y al menos un ejemplo resuelto paso a paso por cada familia."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-3"
math: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 03](/cursos/matematicas-iii/matematicas-iii-03-clase-03-integracion-por-fracciones-parciales) integramos funciones racionales por fracciones parciales. Antes de estudiar integrales con límites infinitos o discontinuidades, necesitamos dominar la **regla de L'Hôpital** (Zill & Wright, Sec. 4.5) para evaluar los límites indeterminados que surgen al evaluar extremos impropios y tasas asintóticas.

En economía financiera y macroeconomía, expresiones como el límite de la capitalización continua `$\lim_{m\to\infty}(1 + r/m)^m = e^r$` o la elasticidad límite de una función de producción CES cuando `$\sigma \to 1$` producen indeterminaciones que el álgebra elemental no resuelve.

## Definición de Variables y Supuestos

- `$f(x), g(x)$`: funciones diferenciables en un intervalo abierto que contiene a `$a$` (salvo posiblemente en `$a$`), con `$g'(x) \ne 0$`.
- **Teorema de L'Hôpital:** si `$\lim_{x\to a}\frac{f(x)}{g(x)}$` produce `$\frac{0}{0}$` o `$\frac{\infty}{\infty}$`, entonces `$\lim_{x\to a}\frac{f(x)}{g(x)} = \lim_{x\to a}\frac{f'(x)}{g'(x)}$`, siempre que este último límite exista o sea `$\pm\infty$`.

## Desarrollo Analítico y Visual

### Paso 1: Cocientes Directos (`$0/0$` y `$\infty/\infty$`) y Jerarquía Asintótica

La regla solo se aplica **directamente** cuando el cociente tiene forma `$\frac{0}{0}$` o `$\frac{\infty}{\infty}$`. Para `$x \to \infty$`, permite demostrar la jerarquía fundamental de crecimiento: cualquier exponencial `$e^{kx}$` (`$k > 0$`) domina a cualquier potencia `$x^p$`, y esta domina a `$\ln x$`.

**Ejemplo resuelto 1 (`$0/0$`):** Evaluar `$\lim_{x\to 0} \frac{e^{2x} - 1 - 2x}{x^2}$`.

Al sustituir `$x = 0$` obtenemos `$\frac{0}{0}$`. Aplicamos L'Hôpital dos veces consecutivas:

$$
\lim_{x\to 0} \frac{e^{2x} - 1 - 2x}{x^2} \stackrel{\text{L'H}}{=} \lim_{x\to 0} \frac{2e^{2x} - 2}{2x} \stackrel{\text{L'H}}{=} \lim_{x\to 0} \frac{4e^{2x}}{2} = 2.
$$

**Ejemplo resuelto 2 (`$\infty/\infty$`):** Evaluar `$\lim_{x\to\infty} \frac{\ln x}{x^{0.5}}$`.

Al evaluar en `$\infty$` obtenemos `$\frac{\infty}{\infty}$`. Derivando numerador y denominador:

$$
\lim_{x\to\infty} \frac{\ln x}{x^{0.5}} \stackrel{\text{L'H}}{=} \lim_{x\to\infty} \frac{1/x}{0.5 x^{-0.5}} = \lim_{x\to\infty} \frac{2}{\sqrt{x}} = 0.
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c04a-tasas-lhopital-light.svg" alt="Comparación asintótica de ln(x), x y e^(0.5x) en [1, 6]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c04a-tasas-lhopital-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: jerarquía asintótica de crecimiento; e^(0.5x) supera rápidamente a x y esta a ln x, explicando por qué los cocientes con exponencial en el denominador tienden a cero.</figcaption>
</figure>

> **Error común:** Derivar el cociente completo usando la regla del cociente `$\left(\frac{f}{g}\right)'$` en lugar de derivar numerador y denominador por separado `$\frac{f'(x)}{g'(x)}$`, o seguir aplicando L'Hôpital cuando el límite ya dejó de ser indeterminado.

### Paso 2: Productos y Diferencias (`$0 \cdot \infty$` e `$\infty - \infty$`)

Ninguna de estas dos formas permite derivar de inmediato; antes deben **reescribirse algebraicamente** como un cociente `$\frac{0}{0}$` o `$\frac{\infty}{\infty}$`:
- Para `$0 \cdot \infty$` (`$f \cdot g$`): reescribir como `$\frac{f}{1/g}$` o `$\frac{g}{1/f}$`, dejando en el numerador la función más fácil de derivar (por ejemplo `$\ln x$`).
- Para `$\infty - \infty$`: sacar factor común o unificar en una sola fracción con denominador común.

**Ejemplo resuelto 3 (`$0 \cdot \infty$`):** Evaluar `$\lim_{x\to 0^+} x \ln x$`.

Tiene forma `$0 \cdot (-\infty)$`. Bajamos `$x$` al denominador como `$1/x$` para obtener `$\frac{-\infty}{\infty}$`:

$$
\lim_{x\to 0^+} x \ln x = \lim_{x\to 0^+} \frac{\ln x}{1/x} \stackrel{\text{L'H}}{=} \lim_{x\to 0^+} \frac{1/x}{-1/x^2} = \lim_{x\to 0^+} (-x) = 0.
$$

**Ejemplo resuelto 4 (`$\infty - \infty$`):** Evaluar `$\lim_{x\to 1^+} \left(\frac{1}{\ln x} - \frac{1}{x - 1}\right)$`.

Unificamos en un solo denominador para transformar `$\infty - \infty$` en `$\frac{0}{0}$`:

$$
\begin{align*}
\lim_{x\to 1^+} \frac{x - 1 - \ln x}{(x - 1)\ln x} &\stackrel{\text{L'H}}{=} \lim_{x\to 1^+} \frac{1 - 1/x}{\ln x + \frac{x-1}{x}} = \lim_{x\to 1^+} \frac{x - 1}{x\ln x + x - 1} \quad \left(\text{forma }\frac{0}{0}\right) \\
&\stackrel{\text{L'H}}{=} \lim_{x\to 1^+} \frac{1}{\ln x + 1 + 1} = \frac{1}{2}.
\end{align*}
$$

### Paso 3: Potencias Indeterminadas (`$0^0$`, `$\infty^0$` y `$1^\infty$`)

Cuando tanto la base como el exponente dependen de `$x$` en `$\lim_{x\to a} [f(x)]^{g(x)}$`, tomamos logaritmo natural `$y = [f(x)]^{g(x)} \implies \ln y = g(x)\ln f(x)$`. Esto convierte cualquiera de las tres potencias indeterminadas en un producto `$0 \cdot \infty$`. Al hallar `$L = \lim_{x\to a} \ln y$`, la respuesta final es `$e^L$`.

**Ejemplo resuelto 5 (`$0^0$`):** Evaluar `$\lim_{x\to 0^+} x^x$`.

Sea `$y = x^x$`, entonces `$\ln y = x \ln x$`. Por el Ejemplo 3, `$\lim_{x\to 0^+} x\ln x = 0$`, luego:

$$
\lim_{x\to 0^+} x^x = e^0 = 1.
$$

**Ejemplo resuelto 6 (`$\infty^0$`):** Evaluar `$\lim_{x\to\infty} x^{1/x}$`.

Con `$y = x^{1/x}$`, tenemos `$\ln y = \frac{\ln x}{x}$`, que tiene forma `$\frac{\infty}{\infty}$`:

$$
\lim_{x\to\infty} \frac{\ln x}{x} \stackrel{\text{L'H}}{=} \lim_{x\to\infty} \frac{1/x}{1} = 0 \implies \lim_{x\to\infty} x^{1/x} = e^0 = 1.
$$

**Ejemplo resuelto 7 (`$1^\infty$` — capitalización continua):** Evaluar `$\lim_{m\to\infty} \left(1 + \frac{r}{m}\right)^m$`.

Sea `$y = (1 + r/m)^m$`. Entonces `$\ln y = m\ln(1 + r/m)$` (forma `$\infty \cdot 0$`). Haciendo `$h = 1/m \to 0^+$`:

$$
\lim_{m\to\infty} \frac{\ln(1 + r/m)}{1/m} = \lim_{h\to 0^+} \frac{\ln(1 + rh)}{h} \stackrel{\text{L'H}}{=} \lim_{h\to 0^+} \frac{r/(1 + rh)}{1} = r.
$$

Por lo tanto, `$\lim_{m\to\infty} \left(1 + \frac{r}{m}\right)^m = e^r$`, base matemática del interés compuesto continuo en finanzas.

> **Intuición económica:** La función de producción CES `$Y = \big[\alpha K^\rho + (1-\alpha)L^\rho\big]^{1/\rho}$` adopta la forma indeterminada `$1^\infty$` cuando `$\rho \to 0$`. Al aplicar logaritmo y L'Hôpital respecto a `$\rho$`, se recupera exactamente la función Cobb-Douglas `$Y = K^\alpha L^{1-\alpha}$`.

## Mini-glosario

- **Forma indeterminada**: expresión límite cuyo resultado no queda determinado por simple sustitución directa (`$0/0$`, `$\infty/\infty$`, `$0\cdot\infty$`, `$\infty-\infty$`, `$0^0$`, `$\infty^0$`, `$1^\infty$`).
- **Capitalización continua**: límite de la composición financiera cuando la frecuencia `$m \to \infty$`, produciendo el factor `$e^{rt}$`.

> **Siguiente paso:** En la [Clase 04B: Integrales Impropias y Criterio de Comparación](/cursos/matematicas-iii/matematicas-iii-04b-clase-04b-integrales-impropias-y-criterio-de-comparacion) usaremos L'Hôpital para evaluar integrales sobre intervalos infinitos y en torno a asíntotas verticales.
