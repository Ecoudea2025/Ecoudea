---
title: "Clase 05: Teorema Fundamental, Sustitución y Área entre Curvas"
course: "matematicas-ii"
order: 5
classType: "clase"
description: "Primer y segundo Teoremas Fundamentales del Cálculo, TVM para integrales, sustitución u, área entre curvas y excedentes económicos."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-4"
math: true
interactive: true
unit: "Unidad 2: La Integral Definida"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 04](/cursos/matematicas-ii/matematicas-ii-04-clase-04-antiderivadas-area-y-sumas-de-riemann) definimos `$\int_a^b f(x)\,dx$` como límite de sumas. Ahora cerramos la **Unidad 2** con el **Teorema Fundamental del Cálculo (TFC)**, que unifica diferenciación e integración, y lo aplicamos a la sustitución `$u$`, el área entre curvas y los excedentes del consumidor y productor (Zill & Wright, Sec. 5.2, 5.5, 6.2).

## Definición de Variables y Supuestos

- `$F(x)$`: cualquier antiderivada de una función continua `$f$` sobre `$[a, b]$`.
- `$g(x) = \int_a^x f(t)\,dt$`: función acumulación de área desde `$a$` hasta `$x$`.
- `$u = g(x)$`: cambio de variable diferenciable con `$du = g'(x)\,dx$`.
- `$(q^*, p^*)$`: punto de equilibrio entre demanda inversa `$p = D(q)$` y oferta `$p = S(q)$`.

## Desarrollo Analítico y Visual

Demostramos ambas formas del TFC, dominamos la sustitución en integrales definidas y modelamos áreas entre gráficas.

### Paso 1: Los Dos Teoremas Fundamentales del Cálculo y el TVM Integral

El **Primer TFC (forma de antiderivada)** establece que si `$f$` es continua en `$[a, b]$` y `$F'(x) = f(x)$`, entonces:

$$
\int_a^b f(x)\,dx = F(b) - F(a) \tag{m2-05-1}
$$

El **Segundo TFC (forma de derivada)** afirma que la función acumulación `$g(x) = \int_a^x f(t)\,dt$` es diferenciable y cumple:

$$
\frac{d}{dx}\int_a^x f(t)\,dt = f(x), \qquad \text{y en general} \quad \frac{d}{dx}\int_a^{u(x)} f(t)\,dt = f(u(x))\,u'(x) \tag{m2-05-2}
$$

Por su parte, el **Teorema del Valor Medio para Integrales** garantiza que existe `$c \in (a, b)$` tal que `$f(c) = f_{\text{pro}} = \frac{1}{b-a}\int_a^b f(x)\,dx$`.

> **Espacio para gráfica 1:** (Basada en Zill, Fig. 5.5.1 y 6.7.3). Panel doble. Panel izquierdo: curva positiva `$y = f(t)$` sobre `$[a, b]$` con el área sombreada `$g(x)$` hasta un `$x$` móvil. Panel derecho: comparación entre el área bajo `$y = f(x)$` y el rectángulo de igual área de base `$b - a$` y altura promedio `$f(c)$`.

### Paso 2: Integración por Sustitución `$u$`

La sustitución `$u = g(x)$`, `$du = g'(x)\,dx$` revierte la regla de la cadena. En integrales definidas conviene actualizar directamente los límites de integración —`$x = a \implies u = g(a)$`, `$x = b \implies u = g(b)$`—:

$$
\int_a^b f(g(x))g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du \tag{m2-05-3}
$$

Para integrales simétricas sobre `$[-a, a]$`, si `$f$` es par el resultado es `$2\int_0^a f(x)\,dx$`, y si `$f$` es impar la integral vale exactamente `$0$` (Zill, Fig. 5.5.5).

> **Common misconception:** Sacar variables fuera del signo integral al ajustar `$du$`, como escribir `$\int (4+x^2)^{1/2}\,dx = \frac{1}{2x}\int (4+x^2)^{1/2}(2x\,dx)$`. Solo las **constantes** pueden entrar o salir del operador integral.

### Paso 3: Área entre Dos Curvas y Excedentes Económicos

Si `$f$` y `$g$` son continuas en `$[a, b]$`, el área entre ambas gráficas es `$\int_a^b |f(x) - g(x)|\,dx$`. En cada subintervalo donde no se cruzan, el integrando es siempre `$\text{gráfica superior} - \text{gráfica inferior}$` —o `$\text{gráfica derecha} - \text{gráfica izquierda}$` si se integra respecto a `$y$`, como en Zill Fig. 6.2.11—.

En microeconomía, dado un equilibrio `$(q^*, p^*)$` entre demanda `$p = D(q)$` y oferta `$p = S(q)$`:

$$
EC = \int_0^{q^*} [D(q) - p^*]\,dq, \qquad EP = \int_0^{q^*} [p^* - S(q)]\,dq \tag{m2-05-4}
$$

> **Intuición económica:** El **excedente del consumidor (`$EC$`)** mide el ahorro agregado de los compradores que estaban dispuestos a pagar más que `$p^*$`, mientras el **excedente del productor (`$EP$`)** mide la renta neta de los productores que habrían vendido por debajo de `$p^*$`.

> **Intuición económica:** Si el Estado impone un precio máximo inferior al equilibrio, parte de `$EC + EP$` desaparece en un triángulo de **pérdida irrecuperable de eficiencia**, calculable directamente como área entre `$D(q)$` y `$S(q)$`.

> **Espacio para gráfica 2:** (Basada en Zill, Fig. 6.2.4, 6.2.11 y aplicación económica). Panel doble. Panel izquierdo: región encerrada por `$x = 1 - y^2$` y `$x = 2y - 2$` con elemento diferencial horizontal `$\Delta y$` entre `$y = -3$` y `$y = 1$`. Panel derecho: curvas de demanda `$D(q)$` y oferta `$S(q)$` cortándose en `$(q^*, p^*)$`, sombreando con tintas sólidas distintas `$EC$` arriba de `$p^*$` y `$EP$` debajo de `$p^*$`.


### Simulador Interactivo: TFC y Excedentes del Mercado

Explora la función acumulación $A(x)$ (TFC I) y cómo un impuesto $t$ redistribuye los excedentes del consumidor y del productor:

<eco-lab model="riemann-tfc-excedentes" layout="3"></eco-lab>

## Mini-glosario

- **Teorema Fundamental del Cálculo:** Enlace recíproco que muestra que derivar la integral acumulada devuelve el integrando y que integrar equivale a evaluar una antiderivada en los extremos.
- **Sustitución `$u$`:** Cambio de variable que transforma una integral compuesta en una integral inmediata ajustando el diferencial y los límites.
- **Excedente del consumidor y productor:** Áreas comprendidas entre las curvas de demanda/oferta y la recta horizontal del precio de equilibrio `$p^*$`.

> **What's next:** En la [Clase 06: Integración de Funciones Trascendentes y Trigonométricas Inversas](/cursos/matematicas-ii/matematicas-ii-06-clase-06-integracion-trascendentes-y-trig-inversas) iniciamos la Unidad 3 ampliando nuestro catálogo de integración.
