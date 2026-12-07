---
title: "Clase 05A: Teorema Fundamental del Cálculo y Sustitución u"
course: "matematicas-ii"
order: 6
classType: "clase"
description: "Primer y Segundo Teoremas Fundamentales del Cálculo, derivación con límites variables, TVM integral y regla de sustitución u con cambio de límites."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-04b"
math: true
interactive: true
unit: "Unidad 2: La Integral Definida"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 04B](/cursos/matematicas-ii/matematicas-ii-04b-clase-05-notacion-sigma-area-y-riemann) definimos la integral definida mediante límites de sumas de Riemann. Ahora iniciamos la **Unidad 2** con el **Teorema Fundamental del Cálculo (TFC)**, el puente que transforma el cálculo de límites infinitos en una resta algebraica directa usando antiderivadas (Zill y Wright, Sec. 5.5).

## Definición de Variables y Supuestos

- `$f$`: función continua sobre el intervalo cerrado `$[a, b]$`.
- `$g(x) = \int_a^x f(t)\,dt$`: función acumulación de área desde el extremo fijo `$a$` hasta `$x$`.
- `$F(x)$`: cualquier antiderivada de `$f$` sobre `$[a, b]$`, es decir, `$F'(x) = f(x)$`.
- `$u = \varphi(x)$`: función diferenciable con derivada continua para el cambio de variable.

## Desarrollo Analítico y Visual

### Paso 1: ¿Por qué funcionan los Dos Teoremas Fundamentales del Cálculo?

Consideremos la función acumulación `$g(x) = \int_a^x f(t)\,dt$`. Si avanzamos un incremento pequeño `$h > 0$`, el área adicional `$g(x+h) - g(x) = \int_x^{x+h} f(t)\,dt$` es aproximadamente un rectángulo de base `$h$` y altura `$f(x)$`. Al dividir por `$h$` y tomar `$h \to 0$`, la altura promedio converge exactamente a `$f(x)$`, lo que explica por qué derivar la integral devuelve el integrando (**Segundo TFC**):

$$
g'(x) = \frac{d}{dx}\int_a^x f(t)\,dt = f(x) \tag{m2-05a-1}
$$

Cuando ambos límites de integración dependen de `$x$`, combinamos `(m2-05a-1)` con la regla de la cadena y la propiedad aditiva `$\int_{a(x)}^{b(x)} = \int_c^{b(x)} - \int_c^{a(x)}$`:

$$
\frac{d}{dx}\int_{a(x)}^{b(x)} f(t)\,dt = f(b(x))\,b'(x) - f(a(x))\,a'(x) \tag{m2-05a-2}
$$

A su vez, si `$F$` es cualquier otra antiderivada de `$f$`, difiere de `$g$` en una constante (`$F(x) = g(x) + C$`). Evaluando `$F(b) - F(a) = g(b) - g(a) = \int_a^b f(x)\,dx$` (ya que `$g(a) = 0$`), obtenemos el **Primer TFC**:

$$
\int_a^b f(x)\,dx = F(b) - F(a) \tag{m2-05a-3}
$$

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 5.5.1). Curva positiva `$y = f(t)$` sobre `$[a, b]$` mostrando el área acumulada `$g(x)$` en azul y el incremento infinitesimal de área `$g(x+h) - g(x)$` en una franja vertical delgada de ancho `$h$` y altura `$f(x)$` en ámbar.

### Paso 2: Teorema del Valor Medio (TVM) para Integrales

Si `$f$` es continua en `$[a, b]$`, existe al menos un punto `$c \in (a, b)$` donde el valor de la función coincide con su **valor promedio** sobre el intervalo:

$$
f_{\text{prom}} = \frac{1}{b - a}\int_a^b f(x)\,dx = f(c) \tag{m2-05a-4}
$$

Geométricamente, el área bajo la curva `$y = f(x)$` coincide exactamente con el área de un rectángulo de base `$b - a$` y altura `$f(c)$`. En economía, si `$I'(t)$` es el flujo de ingresos diarios, `$f_{\text{prom}}$` representa el ingreso diario promedio constante que habría generado el mismo ingreso total acumulado.

> **Espacio para gráfica 2:** (Basada en Zill y Wright, Fig. 6.7.3). Curva `$y = f(x)$` sobre `$[a, b]$` superpuesta con el rectángulo horizontal de altura `$f(c)$` y base `$b - a$`, mostrando cómo el área por encima de `$f(c)$` compensa exactamente el área faltante por debajo.

### Paso 3: Sustitución `$u$` con Cambio Explícito de Límites

La sustitución `$u = \varphi(x)$`, `$du = \varphi'(x)\,dx$` revierte la regla de la cadena. En integrales definidas, actualizar directamente los límites (`$x = a \implies u = \varphi(a)$`, `$x = b \implies u = \varphi(b)$`) evita tener que regresar a la variable `$x$`:

$$
\int_a^b f(\varphi(x))\varphi'(x)\,dx = \int_{\varphi(a)}^{\varphi(b)} f(u)\,du \tag{m2-05a-5}
$$

**Ejemplo resuelto paso a paso (sustitución `$u$` definida):**
Calculemos `$\int_0^2 x\sqrt{x^2 + 5}\,dx$`.

1. **Elegimos el cambio de variable:** sea `$u = x^2 + 5$`, entonces `$du = 2x\,dx \implies x\,dx = \frac{1}{2}\,du$`.
2. **Actualizamos los límites de integración:**
   - Si `$x = 0$`, entonces `$u = 0^2 + 5 = 5$`.
   - Si `$x = 2$`, entonces `$u = 2^2 + 5 = 9$`.
3. **Reescribimos e integramos en `$u$`:**
   $$
   \int_0^2 x\sqrt{x^2 + 5}\,dx = \frac{1}{2}\int_5^9 u^{1/2}\,du = \frac{1}{2}\left[\frac{2}{3}u^{3/2}\right]_5^9 = \frac{1}{3}\left(9^{3/2} - 5^{3/2}\right) = \frac{27 - 5\sqrt{5}}{3}.
   $$

> **Error común:** Evaluar la antiderivada en los límites originales `$x = 0$` y `$x = 2$` mientras la expresión sigue escrita en términos de `$u$` (por ejemplo, evaluar `$\frac{1}{3}u^{3/2}$` entre `$0$` y `$2$`), o sacar una variable `$x$` fuera del signo integral al ajustar `$du$`. Solo las constantes multiplicativas pueden salir de la integral.

### Simulador Interactivo: Función Acumulación y TFC

Explora en el segundo panel cómo la función acumulación $A(x) = \int_0^x f(s)\,ds$ crece a una tasa instantánea dada por $f(x)$:

<eco-lab model="riemann-tfc-excedentes" layout="3"></eco-lab>

## Mini-glosario

- **Teorema Fundamental del Cálculo:** Doble resultado que establece que la derivación y la integración definida son operaciones inversas.
- **Valor promedio de una función:** Altura constante `$f_{\text{prom}} = \frac{1}{b-a}\int_a^b f(x)\,dx$` que genera la misma área neta que `$f$` en `$[a, b]$`.
- **Sustitución `$u$`:** Cambio de variable que convierte una integral compuesta en una inmediata ajustando el diferencial y los límites.

> **Siguiente paso:** En la [Clase 05B: Área entre Curvas y Excedentes Económicos](/cursos/matematicas-ii/matematicas-ii-05b-clase-07-area-entre-curvas-y-excedentes) aplicamos la integral definida al cálculo de áreas en `$dx$` y `$dy$`, y a los excedentes del consumidor y del productor.
