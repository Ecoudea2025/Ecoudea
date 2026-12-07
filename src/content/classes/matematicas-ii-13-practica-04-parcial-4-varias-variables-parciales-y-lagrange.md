---
title: "Práctica 04: Parcial 4 (Varias Variables, Parciales y Lagrange)"
course: "matematicas-ii"
order: 17
classType: "practica"
math: true
description: "Simulacro guiado del Parcial 4: dominios e isocuantas, límites multivariables, derivadas parciales y regla de la cadena, gradiente, Hessiano y multiplicadores de Lagrange."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-ii-09"
exam_patterns:
  - "Demostración de inexistencia de límites por trayectorias o existencia en polares"
  - "Cálculo de derivada direccional máxima y vector gradiente ortogonal a curvas de nivel"
  - "Clasificación de puntos críticos con el determinante Hessiano y optimización con Lagrange"
interactive: true
unit: "Prácticas de Parcial"
---

## Objetivos de Evaluación

Esta práctica cubre la **Unidad 4 completa (Clases 08A a 09)** (30%, Semana 16): funciones de varias variables, curvas de nivel, límites y continuidad, derivadas parciales, regla de la cadena, derivación implícita, gradiente, derivada direccional, extremos libres y multiplicadores de Lagrange.

### Ejercicio Modelo Resuelto (Minimización de Costos por Lagrange)

Una firma produce según `$Q(K, L) = 4 K^{1/2} L^{1/2}$` con precios de insumos `$r = 9$` y `$w = 4$`. Halle la combinación óptima `$(K^*, L^*)$` para producir `$Q_0 = 24$` al mínimo costo `$C(K, L) = 9K + 4L$`.

1. **Sistema de Lagrange**: `$\nabla C = \lambda \nabla Q$` da `$9 = \lambda(2 K^{-1/2} L^{1/2})$` y `$4 = \lambda(2 K^{1/2} L^{-1/2})$`.
2. **Relación óptima de factores**: dividiendo ambas ecuaciones resulta `$\frac{9}{4} = \frac{L}{K} \implies L = \frac{9}{4}K$`.
3. **Sustitución en la isocuanta**: `$4 K^{1/2}\left(\frac{3}{2}K^{1/2}\right) = 6K = 24 \implies K^* = 4$`, `$L^* = 9$`, con costo mínimo `$C^* = 9(4) + 4(9) = 72$`.

> **Consejo de parcial:** Al dividir las ecuaciones de Lagrange para eliminar `$\lambda$`, verifica primero que las derivadas parciales de la restricción no se anulen en el punto candidato.

## Problemas Propuestos

Resuelve cada ejercicio justificando todos los pasos analíticos y verificando las condiciones de existencia antes de consultar el solucionario.

### Problema 1: Dominio, Curvas de Nivel y Límite Multivariable

Para `$f(x, y) = \ln(9 - x^2 - y^2)$`, describa y grafique su dominio y tres curvas de nivel. Luego determine si existe `$\lim_{(x,y)\to(0,0)} \frac{x^2 y}{x^4 + y^2}$`.

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 13.1.1 y Fig. 13.2.2). Panel izquierdo: dominio abierto `$x^2 + y^2 < 9$` sombreado en azul suave con frontera punteada en rojo y tres circunferencias de nivel. Panel derecho: trayectoria recta `$y = x$` frente a trayectoria parabólica `$y = x^2$` sobre el campo `$\frac{x^2 y}{x^4 + y^2}$` demostrando la discrepancia de límites en el origen.

### Problema 2: Regla de la Cadena, Implícita y Derivada Direccional

Sea `$T(x, y) = 100 e^{-x^2 - 2y^2}$`. Calcule el vector gradiente en `$P = (1, 1)$`, la derivada direccional en la dirección del vector `$\mathbf{v} = \langle 3, -4 \rangle$` y la razón de cambio máxima posible desde `$P$`.

### Problema 3: Clasificación de Puntos Críticos con el Hessiano

Encuentre y clasifique todos los puntos críticos de `$f(x, y) = x^3 - 3x + y^3 - 12y$`.

> **Espacio para gráfica 2:** (Basada en Zill y Wright, Fig. 13.8.2 y Fig. 13.8.3). Mapa de contorno en el plano `$xy$` de `$f(x, y) = x^3 - 3x + y^3 - 12y$` mostrando los cuatro puntos críticos `$(\pm 1, \pm 2)$`: marcar el mínimo local `$(1, 2)$` en verde, el máximo local `$(-1, -2)$` en azul y los dos puntos silla `$(1, -2)$` y `$(-1, 2)$` en rojo.

### Problema 4: Maximización de Beneficio con Restricción de Capacidad

Una empresa vende dos bienes con beneficio `$\pi(x, y) = 20x + 30y - x^2 - y^2$` sujeta a una restricción conjunta de almacenamiento `$x + 2y = 20$`. Use multiplicadores de Lagrange para hallar el plan óptimo `$(x^*, y^*)$` y el valor del precio sombra `$\lambda^*$`.

### Problema 5: Verdadero, Falso o Incierto (V/F/I) con Justificación

Indique si cada afirmación es verdadera, falsa o incierta y justifique:
1. Si `$f_{xx}(a, b) < 0$` y `$f_{yy}(a, b) < 0$` en un punto crítico `$(a, b)$`, entonces `$(a, b)$` es necesariamente un máximo relativo.
2. El vector gradiente `$\nabla f(x_0, y_0)$` siempre es perpendicular a la recta tangente de la curva de nivel que pasa por `$(x_0, y_0)$`.

### Problema 6: Regla de la Cadena y `$\text{TMST}$`

Para la función de producción `$Q(K, L) = 10 K^{0.4} L^{0.6}$`, calcule la Tasa Marginal de Sustitución Técnica `$\text{TMST} = \frac{Q_L}{Q_K}$` en `$(K, L) = (16, 81)$`.

## Solucionario y Guía Analítica Paso a Paso

- **Problema 1**: El dominio exige `$9 - x^2 - y^2 > 0$`, es decir, el disco abierto `$x^2 + y^2 < 9$` de radio `$3$`. Las curvas de nivel `$\ln(9 - x^2 - y^2) = c$` son circunferencias concéntricas `$x^2 + y^2 = 9 - e^c$`. Para el límite: sobre `$y = mx$`, `$\lim_{x\to 0} \frac{mx^3}{x^4 + m^2x^2} = \lim_{x\to 0} \frac{mx}{x^2 + m^2} = 0$`; pero sobre la parábola `$y = x^2$`, `$\lim_{x\to 0} \frac{x^4}{x^4 + x^4} = \frac{1}{2}$`. Como `$0 \neq \frac{1}{2}$`, el límite **no existe**.
- **Problema 2**: `$\nabla T(x, y) = 100 e^{-x^2 - 2y^2}\langle -2x, -4y \rangle$`. En `$(1, 1)$`, `$\nabla T(1, 1) = 100 e^{-3}\langle -2, -4 \rangle$`. El vector unitario es `$\mathbf{u} = \langle 3/5, -4/5 \rangle$`. Así, `$D_{\mathbf{u}}T(1, 1) = 100e^{-3}\big((-2)(3/5) + (-4)(-4/5)\big) = 100e^{-3}(2) = 200e^{-3}$`. La razón máxima de incremento es `$\lVert \nabla T(1, 1) \rVert = 100e^{-3}\sqrt{4 + 16} = 200\sqrt{5}\,e^{-3}$`.
- **Problema 3**: `$f_x = 3x^2 - 3 = 0 \implies x = \pm 1$`; `$f_y = 3y^2 - 12 = 0 \implies y = \pm 2$`. Segundas parciales: `$f_{xx} = 6x$`, `$f_{yy} = 6y$`, `$f_{xy} = 0$`, luego `$D = 36xy$`.
  - En `$(1, 2)$`: `$D = 72 > 0, f_{xx} = 6 > 0$` —mínimo relativo—.
  - En `$(-1, -2)$`: `$D = 72 > 0, f_{xx} = -6 < 0$` —máximo relativo—.
  - En `$(1, -2)$` y `$(-1, 2)$`: `$D = -72 < 0$` —puntos silla—.
- **Problema 4**: De `$\nabla \pi = \lambda \nabla g$` obtenemos `$20 - 2x = \lambda$` y `$30 - 2y = 2\lambda$`. Igualando `$\lambda$`: `$2(20 - 2x) = 30 - 2y \implies 4x - 2y = 10 \implies y = 2x - 5$`. Sustituyendo en `$x + 2y = 20$` resulta `$x + 2(2x - 5) = 20 \implies 5x = 30 \implies x^* = 6$`, `$y^* = 7$` y `$\lambda^* = 20 - 12 = 8$`. Cada unidad adicional de capacidad eleva el beneficio óptimo en `$\$8$` aproximadamente.
- **Problema 5**: (1) **Falso**: si `$\lvert f_{xy} \rvert$` es suficientemente grande, `$D = f_{xx}f_{yy} - f_{xy}^2 < 0$` y resulta un punto silla. (2) **Verdadero**: la derivada direccional a lo largo de la curva de nivel es nula (`$\nabla f \cdot \mathbf{T} = 0$`).
- **Problema 6**: `$Q_L = 6 K^{0.4} L^{-0.4}$` y `$Q_K = 4 K^{-0.6} L^{0.6}$`, luego `$\text{TMST} = \frac{6 K}{4 L} = \frac{3K}{2L}$`. En `$(16, 81)$`: `$\text{TMST} = \frac{3(16)}{2(81)} = \frac{24}{81} = \frac{8}{27}$`.

> **Error común:** Olvidar normalizar `$\mathbf{v}$` a vector unitario `$\mathbf{u} = \mathbf{v}/\lVert \mathbf{v} \rVert$` antes de calcular la derivada direccional, o concluir que un límite multivariable existe probando solo rectas.

## Ejercicios Reto Adicionales

### Reto 1: Existencia de Límite por Coordenadas Polares

Demuestre que `$\lim_{(x,y)\to(0,0)} \frac{x^3 - y^3}{x^2 + y^2} = 0$` usando coordenadas polares.

### Reto 2: Extremo Absoluto en Región Triangular Cerrada

Halle los valores máximo y mínimo absolutos de `$f(x, y) = x^2 + y^2 - 2x$` sobre el triángulo cerrado `$R$` con vértices `$(0, 0)$`, `$(2, 0)$` y `$(0, 2)$`.

### Solucionario de los Retos

- **Reto 1**: Sustituyendo `$x = r\cos\theta$`, `$y = r\sin\theta$`, la expresión es `$\frac{r^3(\cos^3\theta - \sin^3\theta)}{r^2} = r(\cos^3\theta - \sin^3\theta)$`. Como `$\lvert \cos^3\theta - \sin^3\theta \rvert \le 2$`, al tomar `$r \to 0^+$` el producto tiende a `$0$` independientemente de `$\theta$`.
- **Reto 2**: El punto crítico interior es `$\nabla f = \langle 2x - 2, 2y \rangle = \mathbf{0} \implies (1, 0)$` (en el borde inferior), con `$f(1, 0) = -1$`. Evaluando los vértices: `$f(0, 0) = 0$`, `$f(2, 0) = 0$`, `$f(0, 2) = 4$`. En la hipotenusa `$y = 2 - x$` (`$x \in [0, 2]$`), `$h(x) = 2x^2 - 6x + 4$` tiene mínimo en `$x = 3/2$` con `$h(3/2) = -1/2$`. Así, el mínimo absoluto es `$-1$` en `$(1, 0)$` y el máximo absoluto es `$4$` en `$(0, 2)$`.


### Laboratorio de Práctica: Curvas de Nivel y Lagrange

Visualiza el óptimo restringido y el multiplicador $\lambda^*$:

<eco-lab model="lagrange-curvas-nivel" layout="3"></eco-lab>
