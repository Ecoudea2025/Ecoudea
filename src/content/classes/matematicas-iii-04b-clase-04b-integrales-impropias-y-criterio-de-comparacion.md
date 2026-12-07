---
title: "Clase 04B: Integrales Impropias y Criterio de Comparación"
course: "matematicas-iii"
order: 6
classType: "clase"
description: "Integrales impropias Tipo I y Tipo II, integrales p, criterio de comparación, Trompeta de Gabriel y valor presente de perpetuidades continuas."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-4a"
math: true
interactive: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 04A](/cursos/matematicas-iii/matematicas-iii-04a-clase-04a-formas-indeterminadas-lhopital) dominamos la regla de L'Hôpital. Ahora cerramos la **Unidad 1** extendiendo la integral definida a intervalos no acotados y a integrandos con asíntotas verticales (Zill & Wright, Sec. 7.7).

En economía financiera y pública, una **perpetuidad** (bono consol, renta vitalicia o flujo perpetuo de dividendos) requiere integrar hasta `$\infty$`. Asimismo, muchas distribuciones de probabilidad continua —como la exponencial, la normal o la Pareto— se definen sobre dominios infinitos cuya integral total debe converger exactamente a `$1$`.

## Definición de Variables y Supuestos

- **Integral impropia Tipo I:** el intervalo de integración es infinito (`$[a, \infty)$`, `$(-\infty, b]$` o `$(-\infty, \infty)$`).
- **Integral impropia Tipo II:** el intervalo `$[a, b]$` es finito, pero `$f(x)$` presenta una discontinuidad infinita en `$a$`, en `$b$` o en un punto interior `$c \in (a, b)$`.
- **Convergencia:** la integral converge si el límite correspondiente existe y es finito; en caso contrario, diverge.

## Desarrollo Analítico y Visual

### Paso 1: Integrales Impropias Tipo I (Límites Infinitos Simples y Dobles)

Sustituimos el límite infinito por una variable `$t$` y evaluamos el límite cuando `$t \to \pm\infty$`:

$$
\int_a^\infty f(x)\,dx = \lim_{t\to\infty}\int_a^t f(x)\,dx, \qquad \int_{-\infty}^\infty f(x)\,dx = \int_{-\infty}^c f(x)\,dx + \int_c^\infty f(x)\,dx.
$$

En el caso doblemente infinito `$(-\infty, \infty)$`, **ambas** integrales por separado deben converger; si una diverge, toda la integral diverge.

**Ejemplo resuelto 1 (Tipo I convergente e integral `$p$`):** Evaluar `$\int_{-1}^\infty e^{-x}\,dx$` y establecer la regla de las integrales `$p$`: `$\int_1^\infty \frac{dx}{x^p}$`.

Para `$\int_{-1}^\infty e^{-x}\,dx$` (Zill & Wright, Fig. 7.7.1):

$$
\int_{-1}^\infty e^{-x}\,dx = \lim_{t\to\infty} \big[-e^{-x}\big]_{-1}^t = \lim_{t\to\infty} \big(-e^{-t} + e^1\big) = e.
$$

Para `$\int_1^\infty x^{-p}\,dx$`: si `$p = 1$`, `$\lim_{t\to\infty}[\ln x]_1^t = \infty$` (diverge). Si `$p \ne 1$`:

$$
\int_1^\infty x^{-p}\,dx = \lim_{t\to\infty} \left[\frac{x^{1-p}}{1-p}\right]_1^t = \begin{cases} \dfrac{1}{p - 1} & \text{si } p > 1 \text{ (converge)}, \\[8pt] \infty & \text{si } p \le 1 \text{ (diverge)}. \end{cases}
$$

**Ejemplo resuelto 2 (valor presente de una perpetuidad):** Si un proyecto genera un flujo continuo constante `$C = 500$` unidades anuales a una tasa de descuento continuo `$r = 0.05$`, su valor presente perpetuo es:

$$
VP = \int_0^\infty 500 e^{-0.05t}\,dt = \lim_{T\to\infty} \left[-\frac{500}{0.05}e^{-0.05t}\right]_0^T = 10\,000.
$$

Si en cambio el flujo crece linealmente como `$R(t) = 100t$` descontado a tasa `$r = 0.05$`, integramos por partes y aplicamos L'Hôpital al término `$T e^{-0.05T}$` en `$T \to \infty$`:

$$
VP = \int_0^\infty 100t e^{-0.05t}\,dt = \lim_{T\to\infty} \left[-2000 T e^{-0.05T} - 40\,000 e^{-0.05T} + 40\,000\right] = 40\,000.
$$

### Paso 2: Integrales Impropias Tipo II (Discontinuidades en Extremos e Interiores)

Si `$f$` tiene una asíntota vertical en `$x = c \in (a, b)$`, es obligatorio **partir** la integral en `$c$` y tomar límites laterales independientes: `$\int_a^b f(x)\,dx = \lim_{t\to c^-}\int_a^t f(x)\,dx + \lim_{s\to c^+}\int_s^b f(x)\,dx$`.

> **Error común:** Evaluar directamente la antiderivada entre los extremos cuando hay una asíntota interior. Por ejemplo, escribir `$\int_{-2}^1 x^{-2}\,dx = [-x^{-1}]_{-2}^1 = -1 - \frac{1}{2} = -\frac{3}{2}$` es **falso**: la función es positiva y diverge en `$x = 0$` (`$\lim_{t\to 0^-}(-1/t - 1/2) = +\infty$`).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c04-impropias-dual-light.svg" alt="Contraste entre integral impropia Tipo I convergente e^(-x) y Tipo II divergente 1/x^2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c04-impropias-dual-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: contraste entre una integral impropia Tipo I convergente (∫₋₁^∞ e⁻ˣ dx = e) y una Tipo II divergente por discontinuidad interior en x = 0.</figcaption>
</figure>

**Ejemplo resuelto 3 (Tipo II convergente con L'Hôpital):** Evaluar `$\int_0^e \ln x\,dx$`.

El integrando tiene una asíntota vertical en `$x = 0^+$` (Zill & Wright, Fig. 7.7.8). Tomando el límite lateral por la derecha y aplicando L'Hôpital a `$s \ln s$` (Clase 04A):

$$
\int_0^e \ln x\,dx = \lim_{s\to 0^+} \big[x\ln x - x\big]_s^e = (e\ln e - e) - \lim_{s\to 0^+} (s\ln s - s) = 0 - 0 = 0.
$$

Geométricamente, el área negativa sobre `$(0, 1)$` (`$-A_1 = -1$`) cancela exactamente el área positiva sobre `$[1, e]$` (`$+A_2 = +1$`).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c04-ln-impropia-cero-light.svg" alt="Integral impropia de ln(x) en (0, e] con área neta cero." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c04-ln-impropia-cero-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: integral impropia de ln x en (0, e]; el área negativa A₁ = 1 se compensa exactamente con el área positiva A₂ = 1.</figcaption>
</figure>

### Paso 3: Criterio de Comparación y Trompeta de Gabriel

Cuando no existe una antiderivada elemental, el **criterio de comparación directa** acota `$0 \le f(x) \le g(x)$` en `$[a, \infty)$`:
- Si `$\int_a^\infty g(x)\,dx$` converge, entonces `$\int_a^\infty f(x)\,dx$` **converge**.
- Si `$\int_a^\infty f(x)\,dx$` diverge, entonces `$\int_a^\infty g(x)\,dx$` **diverge**.

**Ejemplo resuelto 4 (criterio de comparación):** Demostrar que `$\int_1^\infty e^{-x^2}\,dx$` converge.

Para todo `$x \ge 1$`, se cumple `$x^2 \ge x \implies -x^2 \le -x \implies 0 < e^{-x^2} \le e^{-x}$`. Como `$\int_1^\infty e^{-x}\,dx = e^{-1}$` converge, la integral de `$e^{-x^2}$` también converge por comparación.

**Ejemplo resuelto 5 (Trompeta de Gabriel):** Al girar `$y = \frac{1}{x}$` (`$x \ge 1$`) alrededor del eje `$x$`, su volumen de revolución es `$V = \pi \int_1^\infty \frac{1}{x^2}\,dx = \pi$` (converge porque `$p = 2 > 1$`), mientras que su superficie lateral supera a `$2\pi \int_1^\infty \frac{1}{x}\,dx = \infty$` (diverge porque `$p = 1$`). Es posible llenar la trompeta con una cantidad finita de pintura (`$\pi$`), pero no pintar su superficie infinita.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c04b-trompeta-gabriel-light.svg" alt="Trompeta de Gabriel y = ±1/x en [1, 8] mostrando volumen finito pi y área infinita." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c04b-trompeta-gabriel-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Trompeta de Gabriel; el volumen ∫₁^∞ πx⁻² dx = π converge, mientras que la integral transversal ∫₁^∞ x⁻¹ dx diverge.</figcaption>
</figure>

### Simulador Interactivo: Integrales Impropias y Perpetuidades

Varía el exponente `$p$`, el límite superior `$T$` y la tasa `$r$` para contrastar el umbral de convergencia `$p > 1$` frente a `$p \le 1$`:

<eco-lab model="integrales-impropias-p" layout="3"></eco-lab>

## Mini-glosario

- **Integral impropia Tipo I**: integral definida sobre un intervalo infinito (`$[a, \infty)$`, `$(-\infty, b]$` o `$(-\infty, \infty)$`).
- **Integral impropia Tipo II**: integral definida sobre un intervalo finito donde el integrando tiene una asíntota vertical.
- **Perpetuidad**: flujo financiero infinito cuyo valor presente converge gracias al factor de descuento exponencial `$e^{-rt}$`.

> **Siguiente paso:** En la [Clase 05A: EDOs Separables, Logística y Lineales](/cursos/matematicas-iii/matematicas-iii-05a-clase-05a-edos-separables-logistica-y-lineales) iniciamos la Unidad 2 resolviendo ecuaciones diferenciales de primer orden aplicadas al crecimiento de mercados.
