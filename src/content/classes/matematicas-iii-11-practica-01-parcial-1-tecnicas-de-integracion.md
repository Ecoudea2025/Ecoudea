---
title: "Práctica 01: Parcial 1 —Técnicas de Integración—"
course: "matematicas-iii"
order: 16
classType: "practica"
math: true
description: "Simulacro del Parcial 1: integración por partes, potencias trigonométricas, sustituciones trigonométricas y fracciones parciales."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-iii-3"
exam_patterns:
  - "Integración por partes tabular y despeje de integrales cíclicas"
  - "Sustitución trigonométrica con completación de cuadrados y triángulo de referencia"
  - "División larga previa y descomposición en fracciones parciales"
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre la **Unidad 1, temas 1 a 5** —20%, Semana 4—: reglas básicas, integración por partes, integrales trigonométricas, sustituciones trigonométricas y fracciones parciales.

### Ejercicio Modelo Resuelto (Fracción Impropia y Encubrimiento)

Evalúe `$\int \frac{x^3 + 2x}{x^2 - 1}\,dx$`.

1. **División larga**: como el grado del numerador es mayor que el del denominador, dividimos para obtener `$\frac{x^3 + 2x}{x^2 - 1} = x + \frac{3x}{(x - 1)(x + 1)}$`.
2. **Encubrimiento**: en `$x = 1$`, `$A = \frac{3}{2}$`; en `$x = -1$`, `$B = \frac{-3}{-2} = \frac{3}{2}$`.
3. **Integración**: `$\int \left(x + \frac{3/2}{x-1} + \frac{3/2}{x+1}\right)dx = \frac{1}{2}x^2 + \frac{3}{2}\ln\lvert x^2 - 1 \rvert + C$`.

> **Consejo de parcial:** Antes de plantear fracciones parciales o sustitución trigonométrica, verifica si el grado del numerador exige división larga o si una sustitución `$u$` directa resuelve la integral.

## Problemas Propuestos

Resuelve cada ejercicio justificando el cambio de variable o descomposición algebraica antes de consultar el solucionario.

### Problema 1: Valor Presente de Flujo Lineal por Partes

Una inversión genera ingresos continuos `$R(t) = 200t$` dólares anuales durante `$5$` años, descontados a tasa continua `$r = 0.06$`. Calcule el valor presente `$VP = \int_0^5 200t e^{-0.06t}\,dt$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p01-flujo-descontado-light.svg" alt="Flujo nominal 200t frente a flujo descontado 200t e^(-0.06t) en [0, 5]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p01-flujo-descontado-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comparación entre el flujo nominal R(t) = 200t y el flujo descontado cuyo valor presente corresponde al área sombreada.</figcaption>
</figure>

### Problema 2: Área entre Potencias Trigonométricas

Calcule el área encerrada entre `$y = \sin^2 x$` y `$y = \cos^2 x$` sobre el intervalo `$\left[0, \frac{\pi}{2}\right]$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/p01-cos2-sin2-light.svg" alt="Regiones simétricas entre cos^2(x) y sin^2(x) en [0, pi/2]." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/p01-cos2-sin2-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: áreas simétricas encerradas entre cos² x y sin² x en [0, π/2] con intersección en (π/4, 0.5).</figcaption>
</figure>

### Problema 3: Sustitución Trigonométrica con Completación de Cuadrados

Evalúe `$\int \frac{dx}{(x^2 + 6x + 13)^{3/2}}$` mostrando explícitamente el triángulo rectángulo de referencia.

### Problema 4: Fracciones Parciales con Factor Cuadrático Irreducible

Evalúe `$\int \frac{4x}{(x^2 + 1)(x^2 + 2x + 3)}\,dx$`.

### Problema 5: Diagnóstico Mixto — Integración Tabular y Cíclica

Evalúe:
1. `$\int x^3 e^{-2x}\,dx$` mediante integración tabular.
2. `$\int e^{3x}\sin(2x)\,dx$` mediante integración cíclica por partes.

### Problema 6: Potencias Trigonométricas e Impropia Racional

Evalúe:
1. `$\int \tan^3 x \sec^4 x\,dx$` (verificando dos caminos válidos).
2. `$\int \frac{x^3 + 2x}{x^2 - 1}\,dx$` mediante división larga y fracciones parciales.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: Tomando `$u = 200t$` y `$dv = e^{-0.06t}\,dt$`, se tiene `$du = 200\,dt$` y `$v = -\frac{e^{-0.06t}}{0.06}$`. Evaluando: `$VP = \left[-\frac{200t}{0.06}e^{-0.06t} - \frac{200}{0.0036}e^{-0.06t}\right]_0^5 \approx 2\,094.19$` dólares.
- **Problema 2**: Las curvas se cruzan en `$x = \frac{\pi}{4}$`. Por simetría: `$A = 2\int_0^{\pi/4} (\cos^2 x - \sin^2 x)\,dx = 2\int_0^{\pi/4} \cos 2x\,dx = \big[\sin 2x\big]_0^{\pi/4} = 1$`.
- **Problema 3**: Completamos cuadrado: `$x^2 + 6x + 13 = (x + 3)^2 + 2^2$`. Sea `$x + 3 = 2\tan\theta$`, `$dx = 2\sec^2\theta\,d\theta$`. La integral se reduce a `$\int \frac{2\sec^2\theta\,d\theta}{8\sec^3\theta} = \frac{1}{4}\int \cos\theta\,d\theta = \frac{1}{4}\sin\theta + C = \frac{x + 3}{4\sqrt{x^2 + 6x + 13}} + C$`.
- **Problema 4**: Planteamos `$\frac{4x}{(x^2+1)(x^2+2x+3)} = \frac{Ax+B}{x^2+1} + \frac{Cx+D}{x^2+2x+3}$` (Zill & Wright, Sec. 7.6, Ej. 6). Resolviendo el sistema se halla `$A = 1, B = 1, C = -1, D = -3$`. Separando numeradores y completando cuadrados en `$x^2 + 2x + 3 = (x+1)^2 + 2$`, el resultado es `$\frac{1}{2}\ln\left(\frac{x^2+1}{x^2+2x+3}\right) + \arctan x - \sqrt{2}\arctan\!\left(\frac{x+1}{\sqrt{2}}\right) + C$`.
- **Problema 5**:
  1. Tabla con `$u = x^3$` (derivadas: `$x^3, 3x^2, 6x, 6, 0$`) y `$dv = e^{-2x}$` (integrales: `$-\frac{1}{2}e^{-2x}, \frac{1}{4}e^{-2x}, -\frac{1}{8}e^{-2x}, \frac{1}{16}e^{-2x}$`): `$-\left(\frac{x^3}{2} + \frac{3x^2}{4} + \frac{3x}{4} + \frac{3}{8}\right)e^{-2x} + C$`.
  2. Aplicando partes dos veces con `$u = e^{3x}$`, `$I = \frac{1}{13}e^{3x}(3\sin 2x - 2\cos 2x) + C$`.
- **Problema 6**:
  1. Con `$u = \tan x$` (`$du = \sec^2 x\,dx$`): `$\int \tan^3 x(1+\tan^2 x)\sec^2 x\,dx = \frac{1}{4}\tan^4 x + \frac{1}{6}\tan^6 x + C$`.
  2. División larga: `$\frac{x^3+2x}{x^2-1} = x + \frac{3x}{x^2-1} = x + \frac{3/2}{x-1} + \frac{3/2}{x+1}$`, cuya integral es `$\frac{x^2}{2} + \frac{3}{2}\ln\lvert x^2 - 1 \rvert + C$`.

> **Errores frecuentes:** Olvidar el diferencial `$dx$` en términos de `$\theta$` al hacer sustitución trigonométrica, o descomponer un factor cuadrático irreducible como si tuviera dos factores lineales.

## Ejercicios Reto Adicionales

### Reto 1: Sustitución Racionalizante + Partes
Evalúe `$\int \ln(x^2 + 1)\,dx$` e interprete el área entre `$x = 0$` y `$x = 1$`.

### Reto 2: Costo de Transporte en Ciudad Circular
En una ciudad de radio `$R = 2$`, calcule `$\int_0^2 \frac{x^2}{\sqrt{4 - x^2}}\,dx$` mediante sustitución trigonométrica.

### Solucionario de Retos
- **Reto 1**: Con `$u = \ln(x^2+1)$`, `$dv = dx$`: `$x\ln(x^2+1) - \int \frac{2x^2}{x^2+1}\,dx = x\ln(x^2+1) - 2x + 2\arctan x + C$`. En `$[0, 1]$` da `$\ln 2 - 2 + \frac{\pi}{2} \approx 0.2639$`.
- **Reto 2**: Con `$x = 2\sin\theta$`, `$dx = 2\cos\theta\,d\theta$`: `$\int_0^{\pi/2} 4\sin^2\theta\,d\theta = 2\int_0^{\pi/2}(1 - \cos 2\theta)\,d\theta = \pi$`.
