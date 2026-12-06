---
title: "Clase 05: Ecuaciones Diferenciales y Método de Euler"
course: "matematicas-iii"
order: 5
classType: "clase"
description: "Ecuaciones diferenciales separables y logística, ecuaciones lineales con factor integrante, campos direccionales, retratos de fase y método numérico de Euler."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-4"
math: true
interactive: true
unit: "Unidad 2: Ecuaciones Diferenciales"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 04](/cursos/matematicas-iii/matematicas-iii-04-clase-04-formas-indeterminadas-lhopital-e-integrales-impropias) cerramos la Unidad 1 con L'Hôpital e integrales impropias. Ahora desarrollamos completa la **Unidad 2 —Ecuaciones Diferenciales—**, conectando las técnicas de integración recién aprendidas con modelos dinámicos analíticos, cualitativos y numéricos —Zill & Wright, Cap. 8, Sec. 8.1–8.5—.

## Definición de Variables y Supuestos

- `$\frac{dy}{dx} = F(x, y)$`: forma normal de una EDO de primer orden con condición inicial `$y(x_0) = y_0$`.
- `$\mu(x) = e^{\int P(x)\,dx}$`: factor integrante de la forma estándar `$y' + P(x)y = f(x)$`.
- `$h > 0$`: tamaño de paso en el método numérico de Euler.

## Desarrollo Analítico y Visual

Resolvemos ecuaciones separables y logísticas, aplicamos el factor integrante en ecuaciones lineales, analizamos estabilidad mediante retratos de fase y aproximamos trayectorias con el método de Euler.

### Paso 1: Variables Separables y Ecuación Logística

Una ecuación de la forma `$\frac{dy}{dx} = g(x)h(y)$` se resuelve separando diferenciales: `$\int \frac{dy}{h(y)} = \int g(x)\,dx + C$`. El caso emblemático en economía y demografía es la **ecuación logística** `$\frac{dP}{dt} = P(a - bP)$` con `$P(0) = P_0$` —Zill & Wright, Sec. 8.1 y 8.3—. Usando fracciones parciales se obtiene:

$$
P(t) = \frac{a P_0}{b P_0 + (a - b P_0)e^{-at}}, \qquad \lim_{t\to\infty} P(t) = \frac{a}{b}.
$$

### Paso 2: Ecuaciones Lineales de Primer Orden y Término Transitorio

Toda ecuación lineal en forma normal `$\frac{dy}{dx} + P(x)y = f(x)$` se multiplica por el **factor integrante** `$\mu(x) = e^{\int P(x)\,dx}$`, convirtiendo el miembro izquierdo en `$\frac{d}{dx}[\mu(x)y] = \mu(x)f(x)$` —Zill & Wright, Sec. 8.2—.

Para el problema con valor inicial `$\frac{dy}{dx} + y = x$`, `$y(0) = 4$`, el factor integrante es `$\mu(x) = e^x$`:

$$
\begin{align*}
\frac{d}{dx}\big[e^x y\big] &= x e^x \\
e^x y &= x e^x - e^x + C \implies y(x) = x - 1 + C e^{-x}.
\end{align*}
$$

Con `$y(0) = 4$` resulta `$C = 5$`, luego `$y(x) = x - 1 + 5e^{-x}$`. Cuando `$x \to \infty$`, el término `$5e^{-x} \to 0$` se denomina **término transitorio**, y todas las soluciones convergen asintóticamente a la recta `$y = x - 1$` —Zill & Wright, Fig. 8.2.1—.

> **Intuición económica:** En un modelo de ajuste parcial de precios `$\frac{dp}{dt} = \alpha(p^* - p)$`, la parte homogénea `$Ce^{-\alpha t}$` representa el desequilibrio transitorio inicial, mientras que la solución particular `$p^*$` representa el equilibrio de estado estacionario hacia el que converge el mercado.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c05-campo-direcciones-light.svg" alt="Campo de direcciones de dy/dx = x - y y familia de curvas solución." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c05-campo-direcciones-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: campo de direcciones de dy/dx = x − y con soluciones convergiendo asintóticamente hacia y = x − 1.</figcaption>
</figure>

### Paso 3: Campos Direccionales, Retratos de Fase y Método de Euler

En ecuaciones autónomas `$\frac{dy}{dx} = f(y)$`, los ceros `$f(c) = 0$` son **puntos críticos** o soluciones de equilibrio. Evaluando el signo de `$f(y)$` en una línea vertical de fase se clasifica cada equilibrio como **atractor** —asintóticamente estable—, **repelente** —inestable— o **semiestable** —Zill & Wright, Sec. 8.4, Fig. 8.4.7 y 8.4.9—.

Cuando no existe solución analítica cerrada, el **método de Euler** aproxima la curva solución avanzando por rectas tangentes con paso `$h$` —Zill & Wright, Sec. 8.5, Fig. 8.5.1—:

$$
y_{n+1} = y_n + h\,F(x_n, y_n), \qquad x_n = x_0 + nh.
$$

Apliquemos Euler a `$y' = 0.2xy$` con `$y(1) = 1$` y `$h = 0.1$` hasta `$x = 1.2$`:
- `$y_1 = 1 + 0.1\big(0.2(1)(1)\big) = 1.0200$`.
- `$y_2 = 1.02 + 0.1\big(0.2(1.1)(1.02)\big) = 1.0424$`.

> **Common misconception:** Creer que el error del método de Euler permanece constante en cada paso. Al avanzar, los errores de truncamiento local se acumulan sobre pendientes evaluadas en puntos ya aproximados, por lo que reducir `$h$` a la mitad mejora la precisión pero duplica el costo computacional.

> **Intuición económica:** En modelos de crecimiento macroeconómico sin solución cerrada —como versiones no lineales de Solow con tasa de ahorro variable—, el diagrama de fase identifica el capital per cápita de estado estacionario `$k^*$` y el método de Euler permite simular numéricamente la trayectoria de transición año a año.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c05-logistica-euler-light.svg" alt="Retrato de fase logístico y comparación entre solución exacta y método de Euler." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c05-logistica-euler-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: retrato de fase logístico con atractor y = a/b (izquierda) y aproximación poligonal de Euler con paso h = 0.25 frente a la solución exacta (derecha).</figcaption>
</figure>


### Simulador Interactivo: EDO Logística y Método de Euler

Modifica la condición inicial $y_0$, la capacidad de carga $K$ y el paso $h$ para comparar la solución exacta con la poligonal de Euler:

<eco-lab model="euler-campo-logistico" layout="3"></eco-lab>

## Mini-glosario

- **Término transitorio**: componente de la solución de una EDO que tiende a cero cuando la variable independiente crece sin límite.
- **Punto crítico atractor**: equilibrio `$y = c$` hacia el cual convergen las soluciones iniciadas en una vecindad de `$c$`.
- **Método de Euler**: esquema numérico iterativo `$y_{n+1} = y_n + hF(x_n, y_n)$` basado en linealizaciones sucesivas.

> **What's next:** En la [Clase 06](/cursos/matematicas-iii/matematicas-iii-06-clase-06-sucesiones-y-series-geometrica-y-telescopica) iniciamos la **Unidad 3 —Series Infinitas—** estudiando sucesiones convergentes, sucesiones monótonas acotadas, la serie geométrica y la serie telescópica.
