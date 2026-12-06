---
title: "Clase 07: Criterios de Convergencia para Series Positivas"
course: "matematicas-iii"
order: 7
classType: "clase"
description: "Criterio de la integral, series p, cota de error residual, prueba de comparación directa y prueba de comparación del límite para series de términos positivos."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-6"
math: true
unit: "Unidad 3: Series Infinitas"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 06](/cursos/matematicas-iii/matematicas-iii-06-clase-06-sucesiones-y-series-geometrica-y-telescopica) analizamos series geométricas y telescópicas mediante sumas parciales explícitas. Ahora avanzamos a los subtemas `3.3` y `3.4` de la Unidad 3: **criterios de convergencia para series de términos positivos**, que determinan si una serie converge sin necesidad de hallar `$S_n$` (Zill & Wright, Sec. 9.4–9.5).

## Definición de Variables y Supuestos

- `$\sum_{k=1}^\infty a_k$`: serie infinita con términos positivos `$a_k > 0$`.
- `$f(x)$`: función continua, positiva y decreciente sobre `$[1, \infty)$` tal que `$f(k) = a_k$`.
- `$R_n = S - S_n = \sum_{k=n+1}^\infty a_k$`: error o residuo de truncamiento tras `$n$` términos.
- `$\sum_{k=1}^\infty b_k$`: serie de prueba conocida —geométrica o serie `$p$`—.

## Desarrollo Analítico y Visual

Conectamos las series positivas con integrales impropias mediante la prueba de la integral, caracterizamos la familia de series `$p$` y aplicamos ambas pruebas de comparación.

### Paso 1: Criterio de la Integral y Series `$p$`

Si `$f(x)$` es continua, positiva y decreciente en `$[1, \infty)$` con `$f(k) = a_k$`, al comparar áreas de rectángulos inscritos y circunscritos (Zill & Wright, Fig. 9.4.1) se obtiene:

$$
\int_1^{n+1} f(x)\,dx \le \sum_{k=1}^n a_k \le a_1 + \int_1^n f(x)\,dx.
$$

Por lo tanto, la serie `$\sum_{k=1}^\infty a_k$` y la integral impropia `$\int_1^\infty f(x)\,dx$` **convergen ambas o divergen ambas** (Zill & Wright, Teor. 9.4.1). Aplicando este criterio a `$f(x) = x^{-p}$` deducimos la regla de la **serie `$p$`** (Teor. 9.4.2):

$$
\sum_{k=1}^\infty \frac{1}{k^p} \quad \begin{cases} \text{converge} & \text{si } p > 1, \\ \text{diverge} & \text{si } p \le 1. \end{cases}
$$

Además, cuando la serie converge, el residuo de truncamiento `$R_n = S - S_n$` satisface la cota `$\int_{n+1}^\infty f(x)\,dx \le R_n \le \int_n^\infty f(x)\,dx$`, que permite calcular exactamente cuántos términos se necesitan para alcanzar una tolerancia prefijada.

> **Common misconception:** Creer que el valor de la integral impropia `$\int_1^\infty f(x)\,dx$` es igual a la suma exacta de la serie `$\sum_{k=1}^\infty a_k$`. Por ejemplo, `$\int_1^\infty \frac{dx}{1+x^2} = \frac{\pi}{4}$`, pero la serie `$\sum_{k=1}^\infty \frac{1}{1+k^2}$` converge a un valor distinto mayor que `$\frac{\pi}{4}$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c07-criterio-integral-light.svg" alt="Criterio de la integral comparando rectángulos de 1/x^2 y de la serie armónica 1/x." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c07-criterio-integral-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: cota superior por integral para la serie convergente ∑ 1/k² (izquierda) y cota inferior divergente para la serie armónica ∑ 1/k (derecha).</figcaption>
</figure>

### Paso 2: Prueba de Comparación Directa

Sean `$\sum a_k$` y `$\sum b_k$` series de términos positivos (Zill & Wright, Teor. 9.5.1):

| Desigualdad para `$k \ge N$` | Serie de prueba `$\sum b_k$` | Conclusión sobre `$\sum a_k$` |
| :--- | :--- | :--- |
| `$a_k \le b_k$` | Converge | **Converge** |
| `$a_k \le b_k$` | Diverge | No concluye |
| `$a_k \ge b_k$` | Diverge | **Diverge** |
| `$a_k \ge b_k$` | Converge | No concluye |

> **Intuición económica:** Al valorar flujos de caja positivos inciertos `$a_k$` a lo largo de un horizonte infinito, si podemos acotar cada flujo futuro por un flujo de referencia `$b_k$` cuya suma de valor presente converge —como una renta geométrica decreciente—, garantizamos que el activo tiene un valor fundamental finito.

### Paso 3: Prueba de Comparación del Límite

Cuando las desigualdades algebraicas son incómodas —por ejemplo con signos menos en el denominador como `$\frac{1}{k^3 - 5k^2 + 1}$`—, comparamos los grados dominantes mediante un límite (Zill & Wright, Teor. 9.5.2). Si `$a_n > 0$`, `$b_n > 0$` y:

$$
\lim_{n\to\infty} \frac{a_n}{b_n} = L, \qquad 0 < L < \infty,
$$

entonces **ambas series convergen o ambas divergen**. Analicemos `$\sum_{k=1}^\infty \frac{k}{\sqrt[3]{8k^5 + 7}}$`: para `$k$` grande, `$a_k \sim \frac{k}{2k^{5/3}} = \frac{1}{2k^{2/3}}$`. Tomando `$b_k = \frac{1}{k^{2/3}}$` —serie `$p$` divergente con `$p = 2/3 \le 1$`— obtenemos:

$$
\lim_{n\to\infty} \frac{a_n}{b_n} = \lim_{n\to\infty} \frac{n^{5/3}}{(8n^5 + 7)^{1/3}} = \left(\frac{1}{8}\right)^{1/3} = \frac{1}{2} \in (0, \infty).
$$

Como `$\sum b_k$` diverge, la serie original también **diverge**.

> **Intuición económica:** En modelos de crecimiento discreto y análisis de bienestar intertemporal con factor de descuento `$\beta$` o decaimiento potencial `$t^{-\alpha}$`, la comparación del límite permite determinar inmediatamente si la utilidad social acumulada `$\sum u(c_t)$` converge o requiere normalización asintótica.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c07-comparacion-lenta-light.svg" alt="Comparación en escala logarítmica entre 1/(x ln x) y 1/x^1.0001." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c07-comparacion-lenta-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: en escala logarítmica, 1/(x ln x) permanece por debajo de 1/x^1.0001 durante miles de términos aunque su serie diverge.</figcaption>
</figure>

## Mini-glosario

- **Serie `$p$`**: serie `$\sum_{k=1}^\infty \frac{1}{k^p}$`, convergente si `$p > 1$` y divergente si `$p \le 1$`.
- **Comparación directa**: criterio que acota término a término una serie positiva frente a una serie de prueba convergente por arriba o divergente por abajo.
- **Comparación del límite**: criterio basado en `$\lim_{n\to\infty} \frac{a_n}{b_n} = L \in (0, \infty)$` que equipara el comportamiento asintótico de dos series positivas.

> **What's next:** En la [Clase 08](/cursos/matematicas-iii/matematicas-iii-08-clase-08-series-alternadas-cociente-raiz-y-potencias) estudiaremos **series alternadas**, **convergencia absoluta y condicional**, los criterios del **cociente y de la raíz**, y las **series de potencias**.
