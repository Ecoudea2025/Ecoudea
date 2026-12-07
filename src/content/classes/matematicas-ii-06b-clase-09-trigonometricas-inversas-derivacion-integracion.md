---
title: "Clase 06B: Funciones Trigonométricas Inversas: Derivación e Integración"
course: "matematicas-ii"
order: 9
classType: "clase"
description: "Restricción de dominios, deducción implícita de derivadas de arcsin, arctan y arcsec, fórmulas integrales con parámetro a y completación de cuadrados."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-06a"
math: true
interactive: true
unit: "Unidad 3: Funciones Trascendentes"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras dominar las integrales logarítmicas y exponenciales en la [Clase 06A](/cursos/matematicas-ii/matematicas-ii-06a-clase-08-integracion-logaritmicas-y-exponenciales), completamos el catálogo de la Unidad 3 explicando de dónde nacen las integrales con sumas y diferencias de cuadrados mediante las funciones trigonométricas inversas (Zill y Wright, Sec. 3.7 y 5.5).

## Definición de Variables y Supuestos

- `$y = \arcsin x$` con `$x \in [-1, 1]$` y `$y \in [-\frac{\pi}{2}, \frac{\pi}{2}]$`.
- `$y = \arctan x$` con `$x \in \mathbb{R}$` y `$y \in (-\frac{\pi}{2}, \frac{\pi}{2})$`.
- `$y = \operatorname{arcsec} x$` con `$\lvert x \rvert \ge 1$` y `$y \in [0, \frac{\pi}{2}) \cup [\pi, \frac{3\pi}{2})$`.
- `$a > 0$`: parámetro de escala positivo en formas cuadráticas `$a^2 + u^2$`, `$a^2 - u^2$` y `$u^2 - a^2$`.

## Desarrollo Analítico y Visual

### Paso 1: Restricción de Dominios y Deducción Implícita de Derivadas

Las funciones trigonométricas son periódicas y, por tanto, no son uno a uno en todo `$\mathbb{R}$`. Para definir sus inversas restringimos cada función a un intervalo donde sea estrictamente monótona. Por ejemplo, si `$y = \arcsin x$`, entonces `$\sin y = x$`. Derivando implícitamente respecto a `$x$` obtenemos `$\cos y \frac{dy}{dx} = 1$`. Como `$y \in (-\frac{\pi}{2}, \frac{\pi}{2})$`, `$\cos y = \sqrt{1 - \sin^2 y} = \sqrt{1 - x^2} > 0$`. Análogamente se deducen las tres derivadas clave:

$$
\frac{d}{dx}\arcsin u = \frac{u'}{\sqrt{1 - u^2}}, \qquad \frac{d}{dx}\arctan u = \frac{u'}{1 + u^2}, \qquad \frac{d}{dx}\operatorname{arcsec} u = \frac{u'}{\lvert u \rvert\sqrt{u^2 - 1}} \tag{m2-06b-1}
$$

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 3.7.1 y 3.7.2). Panel doble. Panel izquierdo: `$y = \sin x$` restringida a `$[-\pi/2, \pi/2]$` y su inversa `$y = \arcsin x$` reflejada respecto a la diagonal `$y = x$`. Panel derecho: `$y = \tan x$` en `$(-\pi/2, \pi/2)$` con asíntotas verticales `$x = \pm\pi/2$` y `$y = \arctan x$` con asíntotas horizontales `$y = \pm\pi/2$`.

### Paso 2: Fórmulas Integrales con Parámetro `$a > 0$` y Completación de Cuadrados

Al invertir `(m2-06b-1)` mediante la sustitución `$w = u/a$` (`$dw = du/a$`), surgen las tres antiderivadas fundamentales con parámetro `$a > 0$`:

$$
\int \frac{du}{\sqrt{a^2 - u^2}} = \arcsin\!\left(\frac{u}{a}\right) + C, \quad \int \frac{du}{a^2 + u^2} = \frac{1}{a}\arctan\!\left(\frac{u}{a}\right) + C, \quad \int \frac{du}{u\sqrt{u^2 - a^2}} = \frac{1}{a}\operatorname{arcsec}\!\left(\frac{\lvert u \rvert}{a}\right) + C \tag{m2-06b-2}
$$

**Ejemplo resuelto paso a paso (completación de cuadrados y separación):**
Calculemos `$\int \frac{2x + 7}{x^2 + 4x + 13}\,dx$`.

1. **Completamos el cuadrado** en el denominador:
   $$
   x^2 + 4x + 13 = (x^2 + 4x + 4) + 9 = (x + 2)^2 + 3^2.
   $$

2. **Ajustamos el numerador** para hacer aparecer la derivada del denominador (`$2x + 4$`):
   $$
   \frac{2x + 7}{x^2 + 4x + 13} = \frac{(2x + 4) + 3}{(x + 2)^2 + 3^2} = \frac{2x + 4}{x^2 + 4x + 13} + \frac{3}{(x + 2)^2 + 3^2}.
   $$

3. **Integramos cada término** (logaritmo en el primero, arcotangente con `$u = x+2$`, `$a = 3$` en el segundo):
   $$
   \int \frac{2x + 7}{x^2 + 4x + 13}\,dx = \ln(x^2 + 4x + 13) + 3\cdot \frac{1}{3}\arctan\!\left(\frac{x + 2}{3}\right) + C = \ln(x^2 + 4x + 13) + \arctan\!\left(\frac{x + 2}{3}\right) + C.
   $$

> **Error común:** Olvidar el factor `$\frac{1}{a}$` delante de `$\arctan(u/a)$` y `$\operatorname{arcsec}(\lvert u \rvert/a)$`, o incluirlo erróneamente en `$\arcsin(u/a)$` (que **no** lleva `$\frac{1}{a}$` afuera).

> **Espacio para gráfica 2:** Comparación visual de `$y = \frac{1}{x^2 + 4}$` (campana simétrica integrable por arcotangente, convergente en `$\mathbb{R}$`) frente a su antiderivada `$y = \frac{1}{2}\arctan(x/2)$` acotada entre las asíntotas horizontales `$y = \pm \frac{\pi}{4}$`.

### Simulador Interactivo: Crecimiento y Descuento Exponencial

Explora el comportamiento de las funciones exponenciales y logísticas asociadas a la Unidad 3:

<eco-lab model="edos-crecimiento-logistico" layout="3"></eco-lab>

## Mini-glosario

- **Restricción de dominio:** Elección de un intervalo donde una función periódica es inyectiva para poder definir su función inversa.
- **Completación de cuadrados:** Transformación de `$x^2 + bx + c$` en `$(x + b/2)^2 + (c - b^2/4)$` para identificar `$u^2 \pm a^2$`.

> **Siguiente paso:** En la [Clase 07: Ecuaciones Diferenciales y Modelos Exponenciales](/cursos/matematicas-ii/matematicas-ii-07-clase-07-ecuaciones-diferenciales-y-modelos-exponenciales) aplicamos estas integrales para resolver ecuaciones diferenciales separables y lineales en modelos económicos y poblacionales.
