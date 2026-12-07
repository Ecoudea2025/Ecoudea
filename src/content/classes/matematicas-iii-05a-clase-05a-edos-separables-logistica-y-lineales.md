---
title: "Clase 05A: EDOs Separables, Logística y Lineales"
course: "matematicas-iii"
order: 7
classType: "clase"
description: "Resolución paso a paso de ecuaciones diferenciales separables, deducción completa de la ecuación logística de Verhulst y método del factor integrante en EDOs lineales."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-4b"
math: true
unit: "Unidad 2: Ecuaciones Diferenciales"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 04B](/cursos/matematicas-iii/matematicas-iii-04b-clase-04b-integrales-impropias-y-criterio-de-comparacion) cerramos la Unidad 1 con integrales impropias y fracciones parciales. Ahora abrimos la **Unidad 2: Ecuaciones Diferenciales** resolviendo de forma analítica ecuaciones de primer orden (Zill & Wright, Sec. 8.1, 8.3 y 8.4).

En macroeconomía y economía industrial, la evolución del capital por trabajador, la difusión de nuevas tecnologías o la dinámica de la deuda pública se modelan mediante tasas instantáneas de cambio `$\frac{dy}{dt} = f(t, y)$`.

## Definición de Variables y Supuestos

- `$y(x)$` o `$P(t)$`: función incógnita diferenciable que describe la trayectoria del sistema.
- `$C \in \mathbb{R}$`: constante de integración determinada por una condición inicial `$y(x_0) = y_0$`.
- `$\mu(x) = e^{\int P(x)\,dx}$`: factor integrante de una ecuación diferencial lineal de primer orden.

## Desarrollo Analítico y Visual

### Paso 1: Ecuaciones de Variables Separables

Una ecuación diferencial es **separable** si puede factorizarse como `$\frac{dy}{dx} = g(x)h(y)$`. Se usa cuando las variables pueden aislarse completamente en lados opuestos:

$$
\frac{1}{h(y)}\,dy = g(x)\,dx \implies \int \frac{dy}{h(y)} = \int g(x)\,dx + C.
$$

**Ejemplo resuelto 1 (separable con valor inicial):** Resolver `$\frac{dy}{dx} = 0.2 x y$` con `$y(1) = 1$`.

Separamos variables (`$y > 0$`):

$$
\frac{dy}{y} = 0.2 x\,dx \implies \ln y = 0.1 x^2 + C \implies y(x) = A e^{0.1x^2}.
$$

Evaluando `$y(1) = 1$`: `$1 = A e^{0.1} \implies A = e^{-0.1}$`, obteniendo la solución particular `$y(x) = e^{0.1(x^2 - 1)}$`.

### Paso 2: Deducción Integral de la Ecuación Logística de Verhulst

Cuando una población, base de usuarios o mercado crece con tasa intrínseca `$r > 0$` pero enfrenta una capacidad de carga finita `$K > 0$`, satisface la ecuación autónoma `$\frac{dP}{dt} = rP\left(1 - \frac{P}{K}\right)$`. Se resuelve por separación de variables y **fracciones parciales**:

$$
\int \frac{K}{P(K - P)}\,dP = \int r\,dt.
$$

Descomponemos el integrando en fracciones parciales: `$\frac{K}{P(K - P)} = \frac{1}{P} + \frac{1}{K - P}$`. Integrando término a término:

$$
\ln\lvert P \rvert - \ln\lvert K - P \rvert = rt + C_1 \implies \ln\left\lvert \frac{P}{K - P} \right\rvert = rt + C_1 \implies \frac{P}{K - P} = A e^{rt}.
$$

Despejando `$P(t)$` y determinando `$A = \frac{P_0}{K - P_0}$` desde `$P(0) = P_0$`:

$$
P(t) = \frac{K}{1 + \left(\frac{K - P_0}{P_0}\right)e^{-rt}}.
$$

Su punto de inflexión ocurre exactamente donde la segunda derivada se anula (`$\frac{d^2P}{dt^2} = 0 \implies P = \frac{K}{2}$`), momento en que la velocidad de expansión alcanza su máximo.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c05a-logistica-verhulst-light.svg" alt="Curva logística de Verhulst P(t) convergiendo hacia K con punto de inflexión en K/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c05a-logistica-verhulst-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: trayectoria logística de Verhulst; la tasa de crecimiento se acelera hasta el punto de inflexión P = K/2 y luego se desacelera hacia la capacidad K.</figcaption>
</figure>

> **Error común:** Olvidar el signo negativo al integrar `$\int \frac{dP}{K - P} = -\ln\lvert K - P \rvert$`, lo que invierte el cociente e impide recuperar la asíntota `$K$`.

### Paso 3: EDOs Lineales de Primer Orden y Factor Integrante

Una EDO lineal tiene forma estándar `$\frac{dy}{dx} + P(x)y = Q(x)$`. Al multiplicarla por el **factor integrante** `$\mu(x) = e^{\int P(x)\,dx}$`, el miembro izquierdo colapsa exactamente en la derivada de un producto:

$$
\frac{d}{dx}\big[\mu(x)y\big] = \mu(x)Q(x) \implies y(x) = \frac{1}{\mu(x)}\left[\int \mu(x)Q(x)\,dx + C\right].
$$

**Ejemplo resuelto 2 (EDOs lineales):** Resolver `$\frac{dy}{dx} + y = x$` con `$y(0) = 4$` (Zill & Wright, Sec. 8.4).

Aquí `$P(x) = 1$` y `$Q(x) = x$`. El factor integrante es `$\mu(x) = e^{\int 1\,dx} = e^x$`:

$$
\frac{d}{dx}\big[e^x y\big] = x e^x \implies e^x y = \int x e^x\,dx = x e^x - e^x + C \quad (\text{por partes}).
$$

Dividiendo por `$e^x$` obtenemos la solución general `$y(x) = x - 1 + C e^{-x}$`. Con `$y(0) = 4$`, `$4 = -1 + C \implies C = 5$`, luego `$y(x) = x - 1 + 5e^{-x}$`. Nótese cómo `$5e^{-x}$` es el **término transitorio** que decae a cero y `$x - 1$` es la **trayectoria de estado estacionario**.

> **Intuición económica:** En modelos de ajuste dinámico de precios `$\frac{dp}{dt} + \lambda p = \lambda p^*$`, el término transitorio `$C e^{-\lambda t}$` mide el desequilibrio inicial que se disipa exponencialmente a velocidad `$\lambda$` hacia el equilibrio `$p^*$`.

## Mini-glosario

- **Factor integrante**: función `$\mu(x) = e^{\int P(x)\,dx}$` que convierte el lado izquierdo de una EDO lineal en la derivada exacta de `$\mu(x)y$`.
- **Término transitorio**: componente de la solución que tiende a cero cuando `$x \to \infty$`, dejando visible el comportamiento de largo plazo.

> **Siguiente paso:** En la [Clase 05B: Campos Direccionales, Retratos de Fase y Método de Euler](/cursos/matematicas-iii/matematicas-iii-05b-clase-05b-campos-direccionales-retratos-de-fase-y-euler) analizaremos cualitativa y numéricamente las EDOs que no admiten solución cerrada.
