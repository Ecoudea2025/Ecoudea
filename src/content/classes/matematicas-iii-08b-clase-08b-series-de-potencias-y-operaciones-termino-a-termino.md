---
title: "Clase 08B: Series de Potencias y Operaciones Término a Término"
course: "matematicas-iii"
order: 12
classType: "clase"
description: "Radio e intervalo de convergencia con prueba explícita de extremos, derivación e integración término a término y expansión mediante serie geométrica."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-8a"
math: true
unit: "Unidad 3: Series Infinitas"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 08A](/cursos/matematicas-iii/matematicas-iii-08a-clase-08a-series-alternadas-cociente-raiz) dominamos los criterios del cociente y la raíz. Ahora reemplazamos los coeficientes numéricos por potencias de `$(x - a)^k$` para definir funciones mediante **series de potencias** (Zill & Wright, Sec. 9.8 y 9.9).

Una serie de potencias funciona como un «polinomio infinito» centrado en `$a$`. Permite representar funciones complejas, derivarlas e integrarlas término a término e incluso aproximar integrales que no tienen antiderivada elemental.

## Definición de Variables y Supuestos

- `$\sum_{k=0}^\infty c_k (x - a)^k$`: serie de potencias centrada en `$a \in \mathbb{R}$`.
- `$R \ge 0$` (o `$R = \infty$`): radio de convergencia de la serie.
- `$I$`: intervalo de convergencia (conjunto exacto de valores `$x$` donde la serie converge).

## Desarrollo Analítico y Visual

### Paso 1: Radio e Intervalo de Convergencia con Prueba de Extremos

Toda serie de potencias converge en uno de tres regímenes posibles: (1) solo en `$x = a$` (`$R = 0$`), (2) para todo `$x \in \mathbb{R}$` (`$R = \infty$`), o (3) en un intervalo de radio `$R > 0$` centrado en `$a$`, donde **es obligatorio evaluar por separado los extremos `$x = a - R$` y `$x = a + R$`** usando criterios de series numéricas.

**Ejemplo resuelto 1 (hallar `$R$`, `$I$` y probar ambos extremos):** Determinar el radio e intervalo de convergencia de `$\sum_{k=1}^\infty \frac{(x - 5)^k}{k \cdot 3^k}$`.

1. Aplicamos el criterio del cociente:
   $$
   L = \lim_{k\to\infty} \left\lvert \frac{(x - 5)^{k+1}}{(k+1)3^{k+1}} \cdot \frac{k \cdot 3^k}{(x - 5)^k} \right\rvert = \frac{\lvert x - 5 \rvert}{3} \lim_{k\to\infty} \frac{k}{k + 1} = \frac{\lvert x - 5 \rvert}{3}.
   $$
   Exigimos `$L < 1 \implies \lvert x - 5 \rvert < 3$`, luego el centro es `$a = 5$` y el **radio de convergencia es `$R = 3$`**, dando el interior abierto `$(2, 8)$`.
2. **Prueba del extremo izquierdo (`$x = 2$`):**
   $$
   \sum_{k=1}^\infty \frac{(2 - 5)^k}{k \cdot 3^k} = \sum_{k=1}^\infty \frac{(-3)^k}{k \cdot 3^k} = \sum_{k=1}^\infty \frac{(-1)^k}{k},
   $$
   que es la serie armónica alternada (**converge** por Leibniz). Por lo tanto, `$x = 2$` se incluye.
3. **Prueba del extremo derecho (`$x = 8$`):**
   $$
   \sum_{k=1}^\infty \frac{(8 - 5)^k}{k \cdot 3^k} = \sum_{k=1}^\infty \frac{3^k}{k \cdot 3^k} = \sum_{k=1}^\infty \frac{1}{k},
   $$
   que es la serie armónica (**diverge**). Por lo tanto, `$x = 8$` se excluye.

El **intervalo de convergencia** es `$[2, 8)$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c08-radio-potencias-light.svg" alt="Intervalo de convergencia [2, 8) con centro a = 5 y radio R = 3, y aproximación de 1/(1-x)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c08-radio-potencias-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: intervalo de convergencia [2, 8) con centro a = 5 y radio R = 3 (izquierda), y convergencia de Taylor de 1/(1−x) en |x| < 1 (derecha).</figcaption>
</figure>

> **Error común:** Dejar el intervalo abierto `$(a - R, a + R)$` sin sustituir los dos extremos en la serie original. El criterio del cociente siempre da `$L = 1$` en los bordes y no decide sobre ellos.

### Paso 2: Representación mediante Serie Geométrica

Partiendo de la serie geométrica `$\frac{1}{1 - u} = \sum_{k=0}^\infty u^k$` para `$\lvert u \rvert < 1$`, podemos obtener series de potencias por sustitución algebraica sin calcular derivadas sucesivas.

**Ejemplo resuelto 2 (expansión vía serie geométrica):** Hallar una serie de potencias para `$f(x) = \frac{2}{3 + x^2}$` y su intervalo de convergencia.

Factorizamos el `$3$` del denominador para fabricar la forma `$\frac{1}{1 - u}$`:

$$
f(x) = \frac{2}{3\left(1 + \frac{x^2}{3}\right)} = \frac{2}{3} \cdot \frac{1}{1 - \left(-\frac{x^2}{3}\right)} = \frac{2}{3} \sum_{k=0}^\infty \left(-\frac{x^2}{3}\right)^k = \sum_{k=0}^\infty \frac{2(-1)^k}{3^{k+1}} x^{2k}.
$$

La expansión converge cuando `$\left\lvert -\frac{x^2}{3} \right\rvert < 1 \iff x^2 < 3 \iff \lvert x \rvert < \sqrt{3}$`, es decir, en `$(-\sqrt{3}, \sqrt{3})$` con `$R = \sqrt{3}$`.

### Paso 3: Derivación e Integración Término a Término

Dentro del intervalo abierto `$(a - R, a + R)$`, una serie de potencias `$f(x) = \sum_{k=0}^\infty c_k(x - a)^k$` puede derivarse e integrarse término a término conservando exactamente el mismo radio de convergencia `$R$` (aunque los extremos pueden cambiar).

**Ejemplo resuelto 3 (integración término a término):** Obtener la serie de `$\ln(1 + x)$` integrando `$\frac{1}{1 + t} = \sum_{k=0}^\infty (-1)^k t^k$` (`$\lvert t \rvert < 1$`):

$$
\ln(1 + x) = \int_0^x \frac{dt}{1 + t} = \sum_{k=0}^\infty (-1)^k \int_0^x t^k\,dt = \sum_{k=0}^\infty \frac{(-1)^k x^{k+1}}{k + 1} = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \cdots
$$

Nótese que al integrar se gana convergencia en el extremo `$x = 1$` (donde da `$\ln 2 = \sum \frac{(-1)^k}{k+1}$`), por lo que el intervalo pasa de `$(-1, 1)$` a `$(-1, 1]$`.

> **Intuición económica:** En modelos de valoración de opciones y econometría, funciones de distribución acumulada como la normal `$\Phi(x) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^x e^{-t^2/2}\,dt$` carecen de antiderivada elemental, pero se evalúan con precisión arbitraria integrando término a término la serie de `$e^{-t^2/2}$`.

## Mini-glosario

- **Radio de convergencia (`$R$`)**: semiancho de la región centrada en `$a$` donde la serie de potencias converge absolutamente.
- **Operación término a término**: derivación o integración aplicada directamente a cada monomio `$c_k (x - a)^k$` dentro de `$(a - R, a + R)$`.

> **Siguiente paso:** En la [Clase 09: Series de Taylor, Maclaurin y Serie Binomial](/cursos/matematicas-iii/matematicas-iii-09-clase-09-series-de-taylor-maclaurin-y-serie-binomial) generalizaremos estas expansiones a cualquier función infinitamente diferenciable y estimaremos su error mediante el residuo de Lagrange.
