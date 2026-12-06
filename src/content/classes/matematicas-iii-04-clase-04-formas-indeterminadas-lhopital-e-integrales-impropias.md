---
title: "Clase 04: Formas Indeterminadas, L'Hôpital e Integrales Impropias"
course: "matematicas-iii"
order: 4
classType: "clase"
description: "Regla de L'Hôpital para formas indeterminadas, integrales impropias de primera y segunda especie, criterio de comparación y valor presente a perpetuidad."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-3"
math: true
interactive: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 03](/cursos/matematicas-iii/matematicas-iii-03-clase-03-integracion-por-fracciones-parciales) completamos las técnicas de integración elemental. Ahora cerramos la **Unidad 1** —subtemas `1.6` y `1.7`— combinando la **regla de L'Hôpital** con el estudio de **integrales impropias** sobre intervalos infinitos o integrandos no acotados (Zill & Wright, Sec. 4.5, 7.7).

En economía, calcular el valor presente de un activo perpetuo o verificar que una distribución de probabilidad continua integra `1` sobre `$(-\infty, \infty)$` exige evaluar límites de integrales impropias.

## Definición de Variables y Supuestos

- `$a, b, c \in \mathbb{R}$`: límites finitos o puntos de discontinuidad infinita.
- `$t, s$`: variables auxiliares para tomar límites laterales o al infinito.
- `$r > 0$`: tasa de descuento continuo en rentas perpetuas.

## Desarrollo Analítico y Visual

Sistematizamos las siete formas indeterminadas con la regla de L'Hôpital y definimos la convergencia de integrales impropias de tipo I y tipo II.

### Paso 1: Formas Indeterminadas y Regla de L'Hôpital

Si `$\lim_{x\to c} \frac{f(x)}{g(x)}$` produce `$\frac{0}{0}$` o `$\frac{\infty}{\infty}$` y `$g'(x) \neq 0$` cerca de `$c$`, la **regla de L'Hôpital** establece que `$\lim_{x\to c} \frac{f(x)}{g(x)} = \lim_{x\to c} \frac{f'(x)}{g'(x)}$` siempre que este último límite exista o sea `$\pm\infty$`.

Las cinco formas indeterminadas restantes se reducen a `$\frac{0}{0}$` o `$\frac{\infty}{\infty}$` antes de derivar:

- `$0 \cdot \infty$`: reescribir `$f \cdot g = \frac{f}{1/g}$` o `$\frac{g}{1/f}$`.
- `$\infty - \infty$`: factorizar o combinar en una sola fracción con común denominador.
- `$0^0$`, `$\infty^0$`, `$1^\infty$`: tomar logaritmo natural `$\ln y = g(x)\ln f(x)$`, hallar el límite `$L$` y concluir `$y \to e^L$`.

> **Common misconception:** Aplicar L'Hôpital a un cociente sin verificar que sea `$\frac{0}{0}$` o `$\frac{\infty}{\infty}$`, o derivar el cociente completo con la regla del cociente en lugar de derivar numerador y denominador por separado.

### Paso 2: Integrales Impropias (Intervalos No Acotados y Discontinuidades Infinitas)

Una integral es **impropia** cuando al menos un límite de integración es infinito —Tipo I— o cuando `$f$` presenta una discontinuidad infinita dentro de `$[a, b]$` —Tipo II— (Zill & Wright, Sec. 7.7, Def. 7.7.1–7.7.2):

$$
\begin{align*}
\int_a^\infty f(x)\,dx &= \lim_{b\to\infty} \int_a^b f(x)\,dx, \\
\int_{-\infty}^\infty f(x)\,dx &= \int_{-\infty}^c f(x)\,dx + \int_c^\infty f(x)\,dx.
\end{align*}
$$

Si `$f$` tiene una asíntota vertical en `$c \in (a, b)$`, la integral debe partirse obligatoriamente en `$c$`: `$\int_a^b f(x)\,dx = \lim_{t\to c^-} \int_a^t f(x)\,dx + \lim_{s\to c^+} \int_s^b f(x)\,dx$`. La integral **converge** solo si **ambos** límites existen y son finitos; si al menos uno diverge, toda la integral **diverge**.

> **Intuición económica:** Para una empresa con flujo constante `$R$` a perpetuidad descontado a tasa `$r$`, el valor presente es `$\int_0^\infty R e^{-rt}\,dt = \lim_{b\to\infty} \left[-\frac{R}{r}e^{-rt}\right]_0^b = \frac{R}{r}$`. Asimismo, las integrales `$\int_0^\infty t e^{-rt}\,dt = \frac{1}{r^2}$` —evaluadas con L'Hôpital en `$\lim_{b\to\infty} b e^{-rb} = 0$`— valoran rentas crecientes perpetuas.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c04-impropias-dual-light.svg" alt="Comparación entre integral impropia tipo I convergente e^-x y tipo II divergente 1/x^2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c04-impropias-dual-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: contraste entre una integral impropia Tipo I convergente (∫₋₁^∞ e⁻ˣ dx = e) y una Tipo II divergente por polo en x = 0.</figcaption>
</figure>

### Paso 3: Integrales `$p$` de Referencia y Criterio de Comparación

Para `$p \in \mathbb{R}$`, las integrales de potencia tienen comportamiento opuesto en `$\infty$` y en `0`:

| Integral impropia | Condición de convergencia | Condición de divergencia |
| :--- | :--- | :--- |
| `$\int_1^\infty \frac{1}{x^p}\,dx$` | `$p > 1$` | `$p \le 1$` |
| `$\int_0^1 \frac{1}{x^p}\,dx$` | `$p < 1$` | `$p \ge 1$` |

Cuando una integral impropia no tiene antiderivada elemental —como `$\int_1^\infty e^{-x^2}\,dx$`—, la **prueba de comparación** concluye convergencia si `$0 \le f(x) \le g(x)$` y `$\int_a^\infty g(x)\,dx$` converge, o divergencia si `$0 \le g(x) \le f(x)$` y `$\int_a^\infty g(x)\,dx$` diverge.

> **Intuición económica:** La distribución normal estándar y la distribución de Pareto de ingresos requieren verificar que `$\int_{-\infty}^\infty f(x)\,dx = 1$` y determinar para qué parámetro de cola `$\alpha$` existe el ingreso medio `$\int_{x_0}^\infty x \cdot \frac{\alpha x_0^\alpha}{x^{\alpha+1}}\,dx$` —converge solo si `$\alpha > 1$`, exactamente como la integral `$p$`—.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c04-ln-impropia-cero-light.svg" alt="Integral impropia de ln(x) en (0, e] con área neta con signo igual a cero." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c04-ln-impropia-cero-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: integral impropia de ln x en (0, e]; el área negativa A₁ = 1 se compensa exactamente con el área positiva A₂ = 1.</figcaption>
</figure>


### Simulador Interactivo: Integrales Impropias y Perpetuidades

Varía el exponente $p$, el límite superior $T$ y la tasa $r$ para contrastar el umbral de convergencia $p > 1$ frente a $p \le 1$:

<eco-lab model="integrales-impropias-p" layout="3"></eco-lab>

## Mini-glosario

- **Regla de L'Hôpital**: método que evalúa indeterminaciones `$\frac{0}{0}$` o `$\frac{\infty}{\infty}$` mediante el cociente de derivadas `$\frac{f'(x)}{g'(x)}$`.
- **Integral impropia convergente**: integral sobre intervalo infinito o con discontinuidad infinita cuyo límite asociado existe y es finito.
- **Discontinuidad infinita**: punto `$c$` donde `$\lvert f(x) \rvert \to \infty$`, obligando a dividir el intervalo de integración en `$c$`.

> **What's next:** En la [Clase 05](/cursos/matematicas-iii/matematicas-iii-05-clase-05-ecuaciones-diferenciales-y-metodo-de-euler) abordamos la **Unidad 2: Ecuaciones Diferenciales**, integrando EDO separables, ecuación logística, ecuaciones lineales, campos direccionales y el método numérico de Euler.
