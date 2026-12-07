---
title: "Clase 01: Repaso de Derivación y Método de Newton"
course: "matematicas-ii"
order: 1
classType: "clase"
description: "Síntesis operativa de reglas de derivación, diferenciación implícita y aproximación de raíces con el método de Newton-Raphson."
bloom: "recordar, entender, aplicar"
prerequisites: "matematicas-i"
math: true
interactive: true
unit: "Unidad 1: Aplicaciones a la Derivada"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Esta clase abre **Matemáticas II (1504102)** de Economía UdeA retomando el cálculo diferencial de **Matemáticas I** para resolver ecuaciones no lineales que carecen de fórmula algebraica cerrada (Zill & Wright, Sec. 4.10).

En modelos económicos con funciones trascendentes o polinomios de grado cinco o superior —por ejemplo, hallar la tasa interna de retorno de un flujo de caja o el precio de equilibrio con costos exponenciales—, ningún despeje elemental entrega la raíz exacta. El **método de Newton** convierte la recta tangente en un algoritmo iterativo de convergencia cuadrática.

## Definición de Variables y Supuestos

- `$f(x)$`: función real diferenciable en una vecindad de la raíz buscada `$c$`, donde `$f(c) = 0$`.
- `$x_0 \in \mathbb{R}$`: conjetura inicial elegida gráficamente cerca de `$c$`.
- `$x_n$`: aproximación en la `$n$`-ésima iteración, con `$f'(x_n) \ne 0$`.
- `$\varepsilon_r$`: tolerancia de error entre iteraciones consecutivas `$|x_{n+1} - x_n|$`.

## Desarrollo Analítico y Visual

Repasamos las reglas críticas de derivación y deducimos geométrica y algebraicamente la fórmula recursiva de Newton.

### Paso 1: Repaso Operativo de Derivación

Toda aplicación posterior —optimización, L'Hôpital, integración por sustitución y derivadas parciales— exige dominio inmediato de cuatro pilares:

| Técnica | Fórmula Clave | Alerta Operativa |
| :--- | :--- | :--- |
| Regla de la cadena | `$\frac{d}{dx}f(g(x)) = f'(g(x))\,g'(x)$` | Multiplicar siempre por la derivada interna `$g'(x)$` |
| Producto y cociente | `$(fg)' = f'g + fg', \quad (f/g)' = \frac{f'g - fg'}{g^2}$` | Orden estricto del signo menos en el cociente |
| Trascendentes | `$(e^u)' = e^u u', \quad (\ln u)' = \frac{u'}{u}$` | Válido también para `$\ln\lvert u \rvert$` con `$u \ne 0$` |
| Implícita | `$\frac{d}{dx}(y^n) = n y^{n-1} \frac{dy}{dx}$` | Agrupar todos los términos con `$\frac{dy}{dx}$` antes de despejar |

### Paso 2: Deducción del Método de Newton-Raphson

Sea `$x_0$` una aproximación inicial cercana a la raíz `$c$` de `$f(x) = 0$`. La recta tangente a `$y = f(x)$` en `$(x_0, f(x_0))$` tiene ecuación:

$$
y - f(x_0) = f'(x_0)(x - x_0) \tag{m2-01-1}
$$

Al buscar el corte de esta tangente con el eje `$x$` —haciendo `$y = 0$` y `$x = x_1$`—, despejamos `$x_1$`. Repitiendo el proceso en cada nuevo punto `$(x_n, f(x_n))$` se obtiene la fórmula general de iteración:

$$
x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}, \qquad f'(x_n) \ne 0 \tag{m2-01-2}
$$

> **Espacio para gráfica 1:** (Basada en Zill, Fig. 4.10.1 y 4.10.3). Panel doble. Panel izquierdo: curva `$y = f(x)$` cruzando el eje `$x$` en `$c$`, mostrando tres rectas tangentes sucesivas desde `$x_0$` cuyos cortes con el eje `$x$` son `$x_1, x_2, x_3$` convergiendo hacia `$c$`. Panel derecho: localización gráfica de la raíz de `$x^3 - x + 1 = 0$` como intersección de `$y = x^3$` y `$y = x - 1$` cerca de `$x_0 = -1.5$`.

### Paso 3: Criterio de Parada y Fallas de Convergencia

Para `$f(x) = x^3 - x + 1$` con `$f'(x) = 3x^2 - 1$` y `$x_0 = -1.5$`, la fórmula `(2)` se simplifica a `$x_{n+1} = \frac{2x_n^3 - 1}{3x_n^2 - 1}$`, generando `$x_1 \approx -1.3478$`, `$x_2 \approx -1.3252$`, `$x_3 \approx -1.3247$` y `$x_4 \approx -1.3247$`, estabilizándose a cuatro decimales en tres pasos.

> **Error común:** Elegir `$x_0$` a ciegas sin inspeccionar la gráfica. Si en algún paso `$f'(x_n) = 0$`, la recta tangente es horizontal y jamás corta el eje `$x$` (Zill y Wright, Fig. 4.10.5); si `$x_0$` está cerca de un extremo relativo, la sucesión puede divergir u oscilar.

> **Espacio para gráfica 2:** (Basada en Zill y Wright, Fig. 4.10.5). Contraejemplo de divergencia en Newton-Raphson: gráfica de `$f(x) = x^3 - x + 1$` mostrando una conjetura inicial `$x_0 \approx 0.58$` cercana al mínimo relativo donde `$f'(x_0) \approx 0$`, generando una recta tangente casi horizontal que dispara `$x_1$` lejos de la raíz real.

> **Intuición económica:** En evaluación de proyectos, calcular la **Tasa Interna de Retorno (TIR)** de un flujo de caja `$\sum_{t=0}^T \frac{CF_t}{(1+r)^t} = 0$` para `$T \ge 3$` equivale a hallar una raíz polinomial de grado superior; el método de Newton converge a la TIR en pocas iteraciones.

> **Intuición económica:** Al estimar el precio de equilibrio `$p^*$` cuando la demanda es exponencial y la oferta es cuadrática, la ecuación de exceso de demanda `$D(p) - S(p) = 0$` carece de solución cerrada y se resuelve numéricamente con `(2)`.


### Simulador Interactivo: Método de Newton-Raphson

Ajusta la conjetura inicial $x_0$ y el parámetro $k$ de $f(x) = x^3 - x + k$ para observar cómo las rectas tangentes convergen (o divergen) hacia la raíz:

<eco-lab model="newton-raphson" layout="3"></eco-lab>

## Mini-glosario

- **Método de Newton:** Algoritmo iterativo que aproxima ceros de `$f(x)$` mediante intersecciones sucesivas de rectas tangentes con el eje `$x$`.
- **Convergencia cuadrática:** Propiedad por la cual el número de cifras decimales exactas se duplica aproximadamente en cada iteración cercana a la raíz.
- **Diferenciación implícita:** Técnica que deriva `$F(x, y) = 0$` término a término respecto a `$x$` tratando `$y$` como función diferenciable de `$x$`.

> **Siguiente paso:** En la [Clase 02: Extremos, Monotonía, Concavidad y Trazado de Gráficas](/cursos/matematicas-ii/matematicas-ii-02-clase-02-extremos-monotonia-concavidad-y-graficas) usamos el signo de `$f'(x)$` y `$f''(x)$` para clasificar puntos críticos y reconstruir la geometría completa de una función.
