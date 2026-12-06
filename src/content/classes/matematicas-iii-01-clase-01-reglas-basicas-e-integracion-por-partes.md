---
title: "Clase 01: Reglas Básicas e Integración por Partes"
course: "matematicas-iii"
order: 1
classType: "clase"
description: "Repaso de reglas básicas de integración, sustitución algebraica, integración por partes, integración tabular y despeje de integrales cíclicas."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii"
math: true
interactive: true
unit: "Unidad 1: Técnicas de Integración"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En Matemáticas II dominamos la integral definida, la sustitución `$u$` y las trascendentes elementales. Ahora iniciamos **Matemáticas III —Unidad 1: Técnicas de Integración—** ampliando nuestro repertorio hacia productos de funciones, integrales tabulares y algoritmos de despeje —Zill & Wright, Sec. 7.1–7.3—.

En economía financiera y actuarial, muchos flujos de caja crecen linealmente mientras se descuentan exponencialmente —por ejemplo `$\int t e^{-rt}\,dt$`—, y las esperanzas matemáticas de distribuciones continuas requieren integrar productos de polinomios por exponenciales o logaritmos.

## Definición de Variables y Supuestos

- `$u = f(x)$`, `$dv = g'(x)\,dx$`: factores diferenciable e integrable en la fórmula de partes.
- `$r > 0$`: tasa de descuento continuo en flujos financieros.
- `$C$`: constante real arbitraria de integración indefinida.

## Desarrollo Analítico y Visual

Consolidamos las fórmulas inmediatas, deducimos la regla de integración por partes desde la regla del producto y aplicamos sus variantes tabular y cíclica.

### Paso 1: Reglas Básicas y Sustitución Estratégica

Antes de aplicar técnicas avanzadas, toda integral debe contrastarse contra las formas canónicas de la tabla básica —Zill & Wright, Tabla 7.1.1—. Cuando el integrando contiene una raíz lineal como `$\sqrt{2x + 1}$` multiplicada por `$x^2$`, una sustitución algebraica `$u = 2x + 1$` —o `$w = \sqrt{2x+1}$`— convierte el radical en potencias fraccionarias integrables término a término.

> **Common misconception:** Intentar integrar por partes un producto cuando una sustitución `$u$` simple lo resuelve en un paso, como `$\int x e^{x^2}\,dx$`. Verifica siempre primero si la derivada de un factor aparece salvo constante multiplicando al otro.

### Paso 2: Integración por Partes y Criterio de Selección

De la derivada del producto `$\frac{d}{dx}[u(x)v(x)] = u(x)v'(x) + v(x)u'(x)$`, integrando ambos lados se obtiene la fórmula de **integración por partes**:

$$
\int u\,dv = uv - \int v\,du.
$$

Para integrales definidas sobre `$[a, b]$`, se evalúa el término integrado en los extremos: `$\int_a^b u\,dv = \big[uv\big]_a^b - \int_a^b v\,du$`. La elección de `$u$` sigue la jerarquía práctica **ILATE** —Inversas trigonométricas, Logarítmicas, Algebraicas, Trigonométricas, Exponenciales—, buscando que `$du$` simplifique el integrando y `$dv$` sea integrable de forma inmediata.

Calculemos el área bajo `$f(x) = \ln x$` en `$[1, e]$` —Zill & Wright, Ej. 7, Fig. 7.3.1— eligiendo `$u = \ln x$` y `$dv = dx$`:

$$
\begin{align*}
A &= \int_1^e \ln x\,dx = \big[x\ln x\big]_1^e - \int_1^e x \cdot \frac{1}{x}\,dx \\
&= (e\ln e - 1\ln 1) - \big[x\big]_1^e = e - (e - 1) = 1.
\end{align*}
$$

> **Intuición económica:** Suponga una renta continua creciente `$R(t) = 100t$` descontada a tasa continua `$r = 0.05$` durante `$T$` años. El valor presente `$\int_0^T 100t e^{-0.05t}\,dt$` se resuelve por partes con `$u = 100t$` y `$dv = e^{-0.05t}\,dt$`, descomponiendo el flujo en el valor terminal acumulado menos la pérdida por descuento temporal.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c01-ln-area-light.svg" alt="Área bajo la curva y = ln x entre x = 1 y x = e mediante integración por partes." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c01-ln-area-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: área bajo y = ln x en [1, e] igual a 1, obtenida integrando por partes con u = ln x y dv = dx.</figcaption>
</figure>

### Paso 3: Integración Tabular e Integrales Cíclicas

Cuando `$u = p(x)$` es un polinomio de grado `$n$` y `$dv$` es `$e^{kx}\,dx$`, `$\sin(kx)\,dx$` o `$\cos(kx)\,dx$`, la **integración tabular** ordena las derivadas sucesivas de `$p(x)$` hasta llegar a `0` frente a las antiderivadas sucesivas de `$dv$`, sumando productos diagonales con signos alternados `$+, -, +, \dots$` —Zill & Wright, Ej. 4—.

Por otro lado, en integrales tipo `$\int e^{ax}\cos(bx)\,dx$` o `$\int \sec^3 x\,dx$`, ninguna de las dos funciones se anula al derivar. Al aplicar integración por partes **dos veces** reaparece la integral original `$I$` en el miembro derecho, permitiendo despejarla algebraicamente:

$$
\begin{align*}
I = \int e^{2x}\cos 3x\,dx &= \frac{1}{2}e^{2x}\cos 3x + \frac{3}{4}e^{2x}\sin 3x - \frac{9}{4}I \\
\frac{13}{4}I &= \frac{1}{2}e^{2x}\cos 3x + \frac{3}{4}e^{2x}\sin 3x \\
I &= \frac{2}{13}e^{2x}\cos 3x + \frac{3}{13}e^{2x}\sin 3x + C.
\end{align*}
$$

> **Intuición económica:** Las integrales `$\int e^{-\rho t}\cos(\omega t)\,dt$` aparecen al calcular el valor presente de ingresos estacionales o ciclos económicos amortiguados, donde `$\rho$` es la tasa de descuento y `$\omega$` la frecuencia del ciclo comercial.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c01-ciclico-amortiguado-light.svg" alt="Flujo cíclico amortiguado y = e^(-0.2t) cos(2t) con su envolvente exponencial." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c01-ciclico-amortiguado-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: flujo cíclico amortiguado y = e^(−0.2t) cos(2t) acotado por ±e^(−0.2t); los lóbulos positivos y negativos convergen en valor presente.</figcaption>
</figure>


### Simulador Interactivo: Integración por Partes y Flujo Descontado

Ajusta la pendiente del flujo $R_0$, la tasa de descuento $r$ y el horizonte $T$ para observar cómo converge el valor presente acumulado:

<eco-lab model="flujo-partes-descuento" layout="3"></eco-lab>

## Mini-glosario

- **Integración por partes**: método basado en la regla del producto que transforma `$\int u\,dv$` en `$uv - \int v\,du$`.
- **Integración tabular**: algoritmo matricial rápido para aplicar integración por partes repetida cuando un factor es polinomial.
- **Integral cíclica**: integral donde la aplicación doble por partes reproduce la integral original, resolviéndose por despeje algebraico.

> **What's next:** En la [Clase 02](/cursos/matematicas-iii/matematicas-iii-02-clase-02-integracion-y-sustituciones-trigonometricas) abordaremos potencias trigonométricas y sustituciones trigonométricas para radicales cuadráticos.
