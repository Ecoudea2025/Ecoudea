---
title: "Clase 07: Ecuaciones Diferenciales y Modelos Exponenciales"
course: "matematicas-ii"
order: 10
classType: "clase"
description: "Ecuaciones diferenciales separables y lineales de primer orden, campos de dirección, crecimiento malthusiano, decaimiento y modelo logístico."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-06b"
math: true
interactive: true
unit: "Unidad 3: Funciones Trascendentes"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 06B](/cursos/matematicas-ii/matematicas-ii-06b-clase-09-trigonometricas-inversas-derivacion-integracion) completamos el catálogo de integración de trascendentes. Ahora cerramos la **Unidad 3** aplicando esas herramientas para resolver **ecuaciones diferenciales ordinarias (EDO) de primer orden**, que modelan la evolución temporal de capital, deuda, población y precios (Zill y Wright, Cap. 8, Sec. 8.1–8.4).

Mientras el cálculo estático describe un punto de equilibrio, las ecuaciones diferenciales describen la **trayectoria de ajuste** hacia ese equilibrio o su divergencia cuando el sistema es inestable.

## Definición de Variables y Supuestos

- `$y(t)$` o `$P(t)$`: variable de estado dependiente del tiempo `$t \ge 0$`.
- `$k$`: constante de proporcionalidad; crecimiento si `$k > 0$`, decaimiento si `$k < 0$`.
- `$\mu(x) = e^{\int P(x)\,dx}$`: factor integrante para ecuaciones lineales de primer orden.
- `$K = \frac{a}{b}$`: capacidad de carga o techo de saturación en el modelo logístico.

## Desarrollo Analítico y Visual

Abordamos los dos métodos exactos de resolución —separación de variables y factor integrante—, interpretamos geométricamente las soluciones mediante campos de dirección y estudiamos los modelos dinámicos clásicos.

### Paso 1: Ecuaciones Separables y Ecuaciones Lineales de Primer Orden

Una EDO de primer orden es **separable** si puede escribirse como `$\frac{dy}{dx} = g(x)h(y)$`. Dividiendo por `$h(y)$` e integrando ambos miembros respecto a sus variables obtenemos una familia uniparamétrica de soluciones:

$$
\int \frac{1}{h(y)}\,dy = \int g(x)\,dx + C.
$$

Por su parte, una **EDO lineal de primer orden** en forma estándar es `$\frac{dy}{dx} + P(x)y = f(x)$`. Multiplicando por el **factor integrante** `$\mu(x) = e^{\int P(x)\,dx}$`, el lado izquierdo se colapsa en la derivada de un producto:

$$
\begin{align*}
\frac{d}{dx}\big[\mu(x) y\big] &= \mu(x) f(x), \\
y(x) &= \frac{1}{\mu(x)}\left(\int \mu(x) f(x)\,dx + C\right).
\end{align*}
$$

> **Error común:** Olvidar las soluciones de equilibrio perdidas al dividir por `$h(y)$` en una ecuación separable (aquellas donde `$h(y) = 0$`), u olvidar multiplicar también el lado derecho `$f(x)$` por el factor integrante `$\mu(x)$` en una ecuación lineal.

### Paso 2: Crecimiento Exponencial, Decaimiento y Enfriamiento

En el **modelo malthusiano** o de capitalización continua sin aportes, la tasa de cambio es proporcional al nivel actual: `$\frac{dP}{dt} = kP$` con condición inicial `$P(0) = P_0$`. Separando variables:

$$
\begin{align*}
\int \frac{dP}{P} &= \int k\,dt \\
\ln \lvert P \rvert &= kt + C_1 \\
P(t) &= P_0 e^{kt}.
\end{align*}
$$

Cuando `$k < 0$`, la ecuación modela **decaimiento exponencial** (depreciación geométrica de activos, desintegración radiactiva o eliminación de un fármaco) con vida media `$t_{1/2} = \frac{\ln 2}{\lvert k \rvert}$`. En la **ley de enfriamiento de Newton**, `$\frac{dT}{dt} = k(T - T_m)$`, el desplazamiento `$u = T - T_m$` sigue el mismo decaimiento hacia la temperatura ambiente `$T_m$`, obteniendo `$T(t) = T_m + (T_0 - T_m)e^{kt}$` con `$k < 0$`.

> **Intuición económica:** Si un fondo recibe interés continuo a tasa `$r$` y además sufre retiros constantes a tasa `$w$`, su dinámica obedece la EDO lineal `$\frac{dA}{dt} - rA = -w$`. La solución `$A(t) = \frac{w}{r} + \left(A_0 - \frac{w}{r}\right)e^{rt}$` muestra de inmediato el umbral crítico: si `$A_0 > \frac{w}{r}$`, el fondo crece sin límite; si `$A_0 < \frac{w}{r}$`, el capital se agota en tiempo finito.

> **Espacio para gráfica 1:** Gráfica dual (Zill y Wright, Fig. 8.3.1 y Fig. 8.3.2). Panel izquierdo: familia de curvas `$P(t) = P_0 e^{kt}$` para crecimiento (`$k > 0$`, azul) y decaimiento (`$k < 0$`, rojo), destacando el punto de vida media `$(t_{1/2}, P_0/2)$`. Panel derecho: ley de enfriamiento `$T(t) = T_m + (T_0 - T_m)e^{kt}$` convergiendo asintóticamente a la recta horizontal `$T = T_m$` desde dos condiciones iniciales distintas (`$T_0 > T_m$` y `$T_0 < T_m$`).

### Paso 3: Campos de Dirección, Retratos de Fase y Modelo Logístico

Aunque una EDO `$\frac{dy}{dx} = F(x, y)$` no tenga antiderivada elemental, el **campo de direcciones** grafica pequeños segmentos con pendiente `$F(x, y)$` en una malla del plano, revelando la geometría de todas las curvas solución (Zill & Wright, Sec. 8.4).

En mercados con saturación de demanda o poblaciones con recursos finitos, la tasa relativa decrece linealmente con el tamaño según la **ecuación logística de Verhulst**:

$$
\frac{dP}{dt} = P(a - bP) = rP\left(1 - \frac{P}{K}\right), \qquad r = a,\quad K = \frac{a}{b}.
$$

Resolviendo por separación de variables y fracciones parciales se obtiene la curva sigmoide:

$$
P(t) = \frac{K P_0}{P_0 + (K - P_0)e^{-rt}}.
$$

| Región de `$P$` | Signo de `$dP/dt$` | Concavidad | Comportamiento cualitativo |
| :--- | :--- | :--- | :--- |
| `$0 < P < K/2$` | Positivo | Cóncava hacia arriba | Expansión acelerada inicial |
| `$P = K/2$` | Máximo positivo | Punto de inflexión | Máxima velocidad de adopción |
| `$K/2 < P < K$` | Positivo | Cóncava hacia abajo | Desaceleración hacia saturación |
| `$P > K$` | Negativo | Cóncava hacia arriba | Contracción hacia el equilibrio `$K$` |

> **Intuición económica:** El modelo logístico describe con precisión la difusión de nuevas tecnologías o la penetración de mercado de un producto: al inicio crece casi exponencialmente por efecto red, alcanza su velocidad máxima cuando ha capturado exactamente el `50%` del mercado potencial `$K$`, y luego se desacelera asintóticamente al agotarse los nuevos adoptantes.

> **Espacio para gráfica 2:** Gráfica dual (Zill y Wright, Fig. 8.4.2 y Fig. 8.4.7). Panel izquierdo: campo de direcciones completo en gris claro para `$\frac{dP}{dt} = P(1 - P/100)$` junto con tres trayectorias solución (`$P_0 = 10$` con punto de inflexión en `$P = 50$`, `$P_0 = 60$` y `$P_0 = 130$`) convergiendo al equilibrio estable `$P = 100$`. Panel derecho: retrato de fase unidimensional sobre el eje vertical `$P$` mostrando la parábola `$dP/dt$` y flechas de estabilidad hacia `$P = 100$`.


### Simulador Interactivo: Malthus vs Logístico de Verhulst

Experimenta con la tasa intrínseca $r$, la capacidad de carga $K$ y la población inicial $y_0$ en la EDO $y' = ry(1 - y/K)$:

<eco-lab model="edos-crecimiento-logistico" layout="3"></eco-lab>

## Mini-glosario

- **Factor integrante**: función `$\mu(x) = e^{\int P(x)\,dx}$` que transforma una EDO lineal de primer orden en la derivada exacta de un producto.
- **Campo de direcciones**: mapa de segmentos tangentes de pendiente `$F(x, y)$` que visualiza la familia de soluciones de una EDO sin integrarla.
- **Capacidad de carga**: nivel de equilibrio asintótico estable `$K$` hacia el que converge toda trayectoria positiva en el modelo logístico.

> **Siguiente paso:** En la [Clase 08A: Funciones de Varias Variables, Curvas de Nivel y Límites](/cursos/matematicas-ii/matematicas-ii-08a-clase-11-varias-variables-curvas-nivel-y-limites) damos el salto al cálculo multivariable (**Unidad 4**), estudiando dominios, curvas de nivel e isocuantas y límites por trayectorias.
