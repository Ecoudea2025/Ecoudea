---
title: "Práctica 03: Parcial 3 (Áreas, Trascendentes y Ecuaciones Diferenciales)"
course: "matematicas-ii"
order: 16
classType: "practica"
math: true
description: "Simulacro guiado del Parcial 3: área entre curvas, excedentes del consumidor y productor, integración de trascendentes, trigonométricas inversas y EDOs."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-ii-07"
exam_patterns:
  - "Cálculo de excedente del consumidor y productor en equilibrio de mercado"
  - "Elección entre logaritmo y arcotangente mediante completación de cuadrados"
  - "Resolución de EDO separables, lineales y modelo logístico con condición inicial"
interactive: true
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre desde **Unidad 2 (Clase 05B) hasta Unidad 3 completa (Clase 07)** (30%, Semana 11): área entre curvas, excedentes, integración de logarítmicas y exponenciales, funciones trigonométricas inversas y ecuaciones diferenciales.

### Ejercicio Modelo Resuelto (Excedentes del Consumidor y Productor)

Dadas la demanda inversa `$p = 120 - 0.5q^2$` y la oferta `$p = 20 + 0.5q^2$`, halle el equilibrio de mercado y los excedentes `$EC$` y `$EP$`.

1. **Equilibrio**: `$120 - 0.5q^2 = 20 + 0.5q^2 \implies q^2 = 100 \implies q^* = 10$`, con `$p^* = 70$`.
2. **Excedente del consumidor**: `$EC = \int_0^{10} (120 - 0.5q^2 - 70)\,dq = \left[50q - \frac{1}{6}q^3\right]_0^{10} = 500 - \frac{1000}{6} \approx 333.33$`.
3. **Excedente del productor**: `$EP = \int_0^{10} (70 - 20 - 0.5q^2)\,dq = \left[50q - \frac{1}{6}q^3\right]_0^{10} \approx 333.33$`.

> **Consejo de parcial:** Dibuja siempre ambas curvas y sombrea las regiones antes de integrar. Si las curvas se cruzan dentro del intervalo solicitado, debes dividir la integral en subintervalos e invertir el orden `$\text{superior} - \text{inferior}$`.

## Problemas Propuestos

Resuelve cada ejercicio justificando todos los pasos analíticos y verificando las condiciones de existencia antes de consultar el solucionario.

### Problema 1: Área entre Curvas con Puntos de Corte Múltiples

Calcule el área total encerrada entre `$y = x^3 - 3x$` y la recta `$y = x$`.

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 6.2.11). Mostrar `$y = x^3 - 3x$` en azul y `$y = x$` en rojo sobre `$[-2.4, 2.4]$`, destacando los tres puntos de intersección `$(-2, -2)$`, `$(0, 0)$` y `$(2, 2)$`. Rellenar el lóbulo izquierdo donde la cúbica está arriba en azul translúcido y el lóbulo derecho donde la recta está arriba en naranja translúcido.

### Problema 2: Trascendentes y Trigonométricas Inversas

Evalúe las siguientes integrales indefinidas:
1. `$\int \frac{e^{2x}}{1 + e^{4x}}\,dx$`
2. `$\int \frac{4x + 6}{x^2 + 4x + 13}\,dx$`

### Problema 3: EDO Lineal de Capitalización con Retiros

Un fondo de inversión inicial `$A(0) = 100\,000$` dólares gana interés compuesto continuo al `5%` anual y sufre retiros continuos de `$\$8\,000$` por año. Plantee la EDO correspondiente, resuélvala mediante factor integrante y determine en cuántos años se agota el fondo.

### Problema 4: Modelo Logístico y Campo de Direcciones

La participación de mercado `$P(t)$` (en miles de usuarios) sigue `$\frac{dP}{dt} = 0.4P\left(1 - \frac{P}{50}\right)$` con `$P(0) = 5$`. Halle la solución explícita `$P(t)$` y el instante `$t^*$` en el que la adopción alcanza su tasa máxima de crecimiento.

> **Espacio para gráfica 2:** (Basada en Zill y Wright, Fig. 8.4.7). Mostrar el campo de direcciones para `$\frac{dP}{dt} = 0.4P(1 - P/50)$` en gris claro, la curva solución `$P(t)$` desde `$P(0) = 5$` en azul sólido sobre `$t \in [0, 15]$`, la asíntota `$P = 50$` en rojo discontinuo y el punto de inflexión `$(t^*, 25)$` resaltado con marcador naranja.

### Problema 5: División Larga en Fracción Racional Impropia

Evalúe `$\int \frac{x^3 + 2x}{x^2 + 1}\,dx$` utilizando división polinomial previa.

### Problema 6: Valor Presente Continuo de Flujo de Caja

Calcule el valor presente continuo de un flujo de ingresos `$R(t) = 800 e^{-0.05t}$` entre `$t = 0$` y `$t = 12$` años a tasa instantánea `$r = 5\%$`.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: Igualando `$x^3 - 3x = x$` obtenemos `$x(x^2 - 4) = 0$`, con cortes en `$x = -2, 0, 2$`. Por simetría impar: `$A = 2\int_0^2 \big(x - (x^3 - 3x)\big)\,dx = 2\int_0^2 (4x - x^3)\,dx = 2\left[2x^2 - \frac{x^4}{4}\right]_0^2 = 2(8 - 4) = 8$`.
- **Problema 2**:
  1. Con `$u = e^{2x}$`, `$du = 2e^{2x}\,dx$`: `$\int \frac{1/2}{1 + u^2}\,du = \frac{1}{2}\arctan(e^{2x}) + C$`.
  2. Separando el numerador respecto a la derivada del denominador `$2x + 4$`: `$\frac{4x + 6}{x^2 + 4x + 13} = 2\frac{2x + 4}{x^2 + 4x + 13} - \frac{2}{(x+2)^2 + 3^2}$`, cuya integral es `$2\ln(x^2 + 4x + 13) - \frac{2}{3}\arctan\!\left(\frac{x+2}{3}\right) + C$`.
- **Problema 3**: La EDO es `$\frac{dA}{dt} - 0.05A = -8000$`. Con factor integrante `$\mu(t) = e^{-0.05t}$`, se obtiene `$A(t) = 160\,000 + C e^{0.05t}$`. Usando `$A(0) = 100\,000$` resulta `$C = -60\,000$`, es decir `$A(t) = 160\,000 - 60\,000e^{0.05t}$`. Igualando a cero: `$e^{0.05t} = \frac{16}{6} = \frac{8}{3} \implies t = 20\ln(8/3) \approx 19.62$` años.
- **Problema 4**: Con `$K = 50$`, `$r = 0.4$` y `$P_0 = 5$`, la solución logística es `$P(t) = \frac{50}{1 + 9e^{-0.4t}}$`. La tasa máxima de crecimiento ocurre en el punto de inflexión `$P = K/2 = 25$`, es decir `$1 + 9e^{-0.4t^*} = 2 \implies t^* = \frac{\ln 9}{0.4} \approx 5.49$` unidades de tiempo.
- **Problema 5**: Dividiendo `$x^3 + 2x$` entre `$x^2 + 1$` obtenemos `$x + \frac{x}{x^2 + 1}$`. Integrando: `$\frac{x^2}{2} + \frac{1}{2}\ln(x^2 + 1) + C$`.
- **Problema 6**: `$VP = \int_0^{12} 800 e^{-0.05t}\,dt = 800\left[\frac{e^{-0.05t}}{-0.05}\right]_0^{12} = 16\,000(1 - e^{-0.6}) \approx 7\,219.01$`.

> **Error común:** Integrar sin partir en los puntos de intersección cuando dos curvas se cruzan dentro del intervalo, o confundir `$\int \frac{1}{a^2+u^2}du$` olvidando el factor `$\frac{1}{a}$`.

## Ejercicios Reto Adicionales

### Reto 1: Área Integrando Respecto a `$y$`

Calcule el área de la región limitada por `$x = y^2 - 2$` y `$x = y$` utilizando franjas horizontales `$dy$`.

### Reto 2: Integral con Arcoseno y Completación de Cuadrados

Evalúe `$\int \frac{dx}{\sqrt{5 - 4x - x^2}}$`.

### Solucionario de los Retos

- **Reto 1**: Igualando `$y^2 - 2 = y \implies (y - 2)(y + 1) = 0$`, cortes en `$y = -1$` y `$y = 2$`. Como `$y \ge y^2 - 2$` en `$[-1, 2]$`: `$A = \int_{-1}^2 (y - y^2 + 2)\,dy = \left[\frac{y^2}{2} - \frac{y^3}{3} + 2y\right]_{-1}^2 = \frac{9}{2}$`.
- **Reto 2**: Completando el cuadrado dentro del radical: `$5 - 4x - x^2 = 9 - (x + 2)^2 = 3^2 - (x + 2)^2$`. Con `$u = x + 2$` y `$a = 3$`, la integral es `$\arcsin\!\left(\frac{x + 2}{3}\right) + C$`.


### Laboratorio de Práctica: EDOs y Excedentes

Explora las trayectorias exponenciales y logísticas:

<eco-lab model="edos-crecimiento-logistico" layout="3"></eco-lab>
