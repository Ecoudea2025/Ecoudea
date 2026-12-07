---
title: "Clase 06A: Integración de Logarítmicas y Exponenciales"
course: "matematicas-ii"
order: 8
classType: "clase"
description: "Integrales de 1/u, e^u, b^u, tangente, cotangente y secante, división larga previa en funciones racionales y cálculo de valor presente continuo."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-05b"
math: true
interactive: true
unit: "Unidad 3: Funciones Trascendentes"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Cerrada la Unidad 2 en la [Clase 05B](/cursos/matematicas-ii/matematicas-ii-05b-clase-07-area-entre-curvas-y-excedentes), abrimos la **Unidad 3: Funciones Trascendentes** resolviendo el caso faltante `$n = -1$` de la regla de la potencia e integrando modelos exponenciales de capitalización continua (Zill y Wright, Sec. 5.2 y 5.5).

## Definición de Variables y Supuestos

- `$u = g(x)$`: función diferenciable con `$du = g'(x)\,dx$`.
- `$b > 0, b \neq 1$`: base exponencial positiva distinta de la unidad.
- `$r > 0$`: tasa instantánea de descuento o capitalización continua.

## Desarrollo Analítico y Visual

### Paso 1: Reglas Fundamentales para Logaritmos, Exponenciales y Trigonométricas

¿Por qué `$\int \frac{1}{u}\,du = \ln\lvert u \rvert + C$` lleva valor absoluto? Porque cuando `$u < 0$`, `$\ln(u)$` no existe en los reales, pero `$\ln(-u)$` sí está definido y su derivada es `$\frac{-1}{-u} = \frac{1}{u}$`. El valor absoluto unifica ambas ramas en una sola fórmula válida para todo `$u \neq 0$`.

$$
\int \frac{1}{u}\,du = \ln\lvert u \rvert + C, \qquad \int e^u\,du = e^u + C, \qquad \int b^u\,du = \frac{b^u}{\ln b} + C \tag{m2-06a-1}
$$

Al aplicar `$\int \frac{du}{u}$` a cocientes trigonométricos (por ejemplo `$\tan u = \frac{\sin u}{\cos u}$` con `$w = \cos u$`), se obtienen inmediatamente las integrales de las cuatro funciones trigonométricas restantes:

$$
\int \tan u\,du = \ln\lvert \sec u \rvert + C, \qquad \int \cot u\,du = \ln\lvert \sin u \rvert + C, \qquad \int \sec u\,du = \ln\lvert \sec u + \tan u \rvert + C \tag{m2-06a-2}
$$

> **Espacio para gráfica 1:** Gráfica de `$y = \frac{1}{x}$` en ambas ramas (`$x > 0$` y `$x < 0$`) junto con su antiderivada `$y = \ln\lvert x \rvert$`, mostrando la simetría par del logaritmo del valor absoluto y su pendiente positiva a la derecha y negativa a la izquierda.

### Paso 2: División Larga Previa en Fracciones Racionales Impropias

Cuando el grado del numerador es mayor o igual al del denominador, la división polinomial previa descompone la fracción en un polinomio elemental más un residuo propio que suele integrarse con logaritmos.

**Ejemplo resuelto paso a paso (división larga y valor presente continuo):**
1. **Calculemos `$\int \frac{x^2 + 3x + 5}{x + 1}\,dx$`:**
   - Al dividir `$x^2 + 3x + 5$` entre `$x + 1$`, obtenemos cociente `$x + 2$` y residuo `$3$`:
     $$
     \frac{x^2 + 3x + 5}{x + 1} = x + 2 + \frac{3}{x + 1}.
     $$
   - Integramos término a término:
     $$
     \int \left(x + 2 + \frac{3}{x + 1}\right)dx = \frac{x^2}{2} + 2x + 3\ln\lvert x + 1 \rvert + C.
     $$

2. **Calculemos el valor presente continuo** de un flujo de ingresos `$R(t) = 500 e^{-0.04t}$` entre `$t = 0$` y `$t = 10$` años:
   $$
   VP = \int_0^{10} 500 e^{-0.04t}\,dt = 500\left[\frac{e^{-0.04t}}{-0.04}\right]_0^{10} = -12\,500\left(e^{-0.4} - 1\right) \approx 4\,121.00.
   $$

> **Intuición económica:** La integral `$\int_0^T R(t)e^{-rt}\,dt$` suma los infinitos flujos infinitesimales recibidos en cada instante `$t$`, descontados exponencialmente a tasa continua `$r$`. La antiderivada de `$e^{-rt}$` incorpora automáticamente el factor `$-\frac{1}{r}$`.

> **Error común:** Dividir por `$\ln b$` al **derivar** `$b^u$` en lugar de hacerlo al **integrar**, o intentar aplicar `$\ln(\text{denominador})$` a `$\int \frac{x^2+1}{x+1}\,dx$` sin realizar primero la división larga.

> **Espacio para gráfica 2:** Curva de flujo descontado `$f(t) = 500 e^{-0.04t}$` sobre `$t \in [0, 10]$` comparada con el flujo nominal constante `$R = 500$`, rellenando en azul el área bajo `$f(t)$` (`$VP \approx 4\,121$`) y en naranja la brecha entre ambos como costo de oportunidad temporal del dinero.

### Simulador Interactivo: Factor de Descuento Continuo

Observa en el tercer panel cómo varía el factor de descuento continuo $e^{-rt}$ al modificar la tasa $r$:

<eco-lab model="edos-crecimiento-logistico" layout="3"></eco-lab>

## Mini-glosario

- **Fracción racional impropia:** Cociente de polinomios cuyo grado en el numerador es mayor o igual al del denominador; requiere división larga previa.
- **Valor presente continuo:** Integral `$\int_0^T R(t)e^{-rt}\,dt$` que actualiza un flujo continuo de dinero a tasa instantánea `$r$`.

> **Siguiente paso:** En la [Clase 06B: Funciones Trigonométricas Inversas: Derivación e Integración](/cursos/matematicas-ii/matematicas-ii-06b-clase-09-trigonometricas-inversas-derivacion-integracion) deducimos las derivadas e integrales de `$\arcsin$`, `$\arctan$` y `$\operatorname{arcsec}$` y aplicamos completación de cuadrados.
