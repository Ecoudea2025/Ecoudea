---
title: "Clase 06: Sucesiones y Series Geométrica y Telescópica"
course: "matematicas-iii"
order: 6
classType: "clase"
description: "Sucesiones convergentes, teorema de compresión, sucesiones monótonas acotadas, sumas parciales, serie geométrica, serie telescópica y multiplicador keynesiano."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-5"
math: true
interactive: true
unit: "Unidad 3: Series Infinitas"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 05](/cursos/matematicas-iii/matematicas-iii-05-clase-05-ecuaciones-diferenciales-y-metodo-de-euler) cerramos la Unidad 2 con modelos dinámicos en tiempo continuo. Ahora iniciamos la **Unidad 3 —Series Infinitas—** pasando al análisis en tiempo discreto mediante **sucesiones** y **series infinitas** —Zill & Wright, Cap. 9, Sec. 9.1–9.3—.

En macroeconomía y finanzas, una sucesión modela la trayectoria de una variable trimestre a trimestre, mientras que una serie infinita suma el impacto acumulado de infinitos períodos —como el multiplicador del gasto público o el valor presente de dividendos perpetuos—.

## Definición de Variables y Supuestos

- `$\{a_n\}_{n=1}^\infty$`: sucesión de números reales con dominio `$\mathbb{Z}^+$`.
- `$S_n = \sum_{k=1}^n a_k$`: suma parcial `$n$`-ésima de la serie `$\sum_{k=1}^\infty a_k$`.
- `$r$`: razón común de una serie geométrica.
- `$c \in (0, 1)$`: propensión marginal a consumir en modelos macroeconómicos.

## Desarrollo Analítico y Visual

Analizamos la convergencia de sucesiones —incluyendo sucesiones monótonas acotadas— y evaluamos series geométricas, telescópicas y armónicas mediante sus sumas parciales.

### Paso 1: Sucesiones Convergentes, Compresión y Monotonía

Una sucesión `$\{a_n\}$` converge a `$L$` si `$\lim_{n\to\infty} a_n = L$`. Si `$f(n) = a_n$` y `$\lim_{x\to\infty} f(x) = L$`, podemos aplicar la regla de L'Hôpital al límite continuo —Zill & Wright, Teor. 9.1.1—. Cuando intervienen oscilaciones o factoriales como `$\frac{2^n}{n!}$`, el **teorema de compresión** acota `$0 \le a_n \le b_n$` para concluir `$\lim_{n\to\infty} a_n = 0$`.

Además, por el **teorema de convergencia monótona** —Zill & Wright, Teor. 9.2.1—, toda sucesión **monótona y acotada** converge necesariamente a un límite finito, aun sin conocer su fórmula cerrada. En sucesiones recursivas `$a_{n+1} = g(a_n)$` convergentes, el límite satisface la ecuación de punto fijo `$L = g(L)$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c06-sucesion-epsilon-light.svg" alt="Definición epsilon-N de convergencia de sucesiones y comparación con función continua." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c06-sucesion-epsilon-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: banda (L−ε, L+ε) que captura todos los términos aₙ para n > N (izquierda) y sucesión discreta aₙ = f(n) (derecha).</figcaption>
</figure>

### Paso 2: Series Infinitas, Serie Geométrica y Serie Telescópica

La serie `$\sum_{k=1}^\infty a_k$` **converge** a `$S$` si su sucesión de sumas parciales `$\{S_n\}$` converge a `$S = \lim_{n\to\infty} S_n$` —Zill & Wright, Def. 9.3.1—.

Dos familias admiten cálculo exacto de `$S_n$`:

1. **Serie geométrica**: `$\sum_{k=1}^\infty a r^{k-1} = a + ar + ar^2 + \cdots$` con `$a \neq 0$`. Su suma parcial es `$S_n = \frac{a(1 - r^n)}{1 - r}$`, por lo que **converge** a `$\frac{a}{1 - r}$` si `$\lvert r \rvert < 1$` y **diverge** si `$\lvert r \rvert \ge 1$`.
2. **Serie telescópica**: al descomponer `$a_k$` por fracciones parciales, los términos intermedios se cancelan en `$S_n$` dejando únicamente los extremos. Por ejemplo, para `$\sum_{k=1}^\infty \frac{1}{(k+4)(k+5)}$`:

$$
S_n = \sum_{k=1}^n \left(\frac{1}{k+4} - \frac{1}{k+5}\right) = \frac{1}{5} - \frac{1}{n+5} \implies \sum_{k=1}^\infty \frac{1}{(k+4)(k+5)} = \frac{1}{5}.
$$

> **Intuición económica:** Si el gobierno realiza una inyección inicial de gasto `$\Delta G$` y los hogares tienen una propensión marginal a consumir `$c \in (0, 1)$`, las rondas sucesivas de consumo generan un incremento acumulado del PIB dado por la serie geométrica `$\sum_{k=0}^\infty \Delta G \, c^k = \frac{\Delta G}{1 - c}$`. Así nace el **multiplicador keynesiano** `$\frac{1}{1 - c}$`.

> **Intuición económica:** De forma análoga, el valor presente de una acción que paga un dividendo constante `$D$` al final de cada año descontado a tasa discreta `$i > 0$` es `$\sum_{k=1}^\infty \frac{D}{(1 + i)^k} = \frac{D/(1+i)}{1 - 1/(1+i)} = \frac{D}{i}$` —fórmula de perpetuidad financiera—.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c06-multiplicador-keynesiano-light.svg" alt="Sumas parciales del multiplicador keynesiano sum 100(0.8)^k convergiendo a 500." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c06-multiplicador-keynesiano-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: sumas parciales acumuladas del multiplicador keynesiano (c = 0.8) convergiendo asintóticamente al límite S = 500.</figcaption>
</figure>

### Paso 3: Condición Necesaria y Serie Armónica

Si `$\sum_{k=1}^\infty a_k$` converge, necesariamente `$\lim_{n\to\infty} a_n = 0$`. Por contraposición, si `$\lim_{n\to\infty} a_n \neq 0$`, la serie **diverge** —**prueba del término `$n$`-ésimo**—.

> **Common misconception:** Creer que `$\lim_{n\to\infty} a_n = 0$` garantiza la convergencia de la serie. La **serie armónica** `$\sum_{k=1}^\infty \frac{1}{k} = 1 + \frac{1}{2} + \frac{1}{3} + \cdots$` cumple `$\lim_{n\to\infty} \frac{1}{n} = 0$`, pero satisface `$S_{2n} \ge S_n + \frac{1}{2}$`, por lo que sus sumas parciales crecen sin cota y la serie **diverge** —Zill & Wright, Sec. 9.3—.


### Simulador Interactivo: Serie Geométrica y Multiplicador Keynesiano

Explora cómo el impulso autónomo $\Delta G$ y la propensión marginal a consumir $c$ determinan la velocidad de convergencia hacia $\Delta G / (1-c)$:

<eco-lab model="series-multiplicador-keynesiano" layout="3"></eco-lab>

## Mini-glosario

- **Sucesión monótona acotada**: sucesión creciente o decreciente contenida entre cotas finitas; siempre es convergente.
- **Serie geométrica**: serie de razón constante `$r$`, convergente a `$\frac{a}{1-r}$` si y solo si `$\lvert r \rvert < 1$`.
- **Prueba del término `$n$`-ésimo**: criterio de divergencia que descarta convergencia cuando `$\lim_{n\to\infty} a_n \neq 0$`.

> **What's next:** En la [Clase 07](/cursos/matematicas-iii/matematicas-iii-07-clase-07-criterios-de-convergencia-para-series-positivas) estudiaremos criterios sistemáticos para series de términos positivos: el **criterio de la integral**, las **series `$p$`** y las pruebas de **comparación directa y del límite**.
