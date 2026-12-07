---
title: "Clase 04B: Notación Sigma, Área y Sumas de Riemann"
course: "matematicas-ii"
order: 5
classType: "clase"
description: "Propiedades de la notación sigma, aproximación de áreas bajo curvas, límite de sumas de Riemann, área neta con signo y propiedades de la integral definida."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-04a"
math: true
interactive: true
unit: "Unidad 1: Aplicaciones a la Derivada"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 04A](/cursos/matematicas-ii/matematicas-ii-04a-clase-04-antiderivadas-integracion-indefinida) reconstruimos totales desde tasas marginales mediante antiderivadas. Ahora abordamos el problema geométrico de medir el área exacta bajo una curva y acumular flujos continuos sobre un intervalo `$[a, b]$` mediante límites de sumas finitas (Zill y Wright, Sec. 5.3 y 5.4).

En finanzas y macroeconomía, acumular un flujo continuo de caja `$f(t)$` entre dos fechas `$t = a$` y `$t = b$` equivale a sumar infinitos rectángulos de base infinitesimal `$\Delta t$` y altura `$f(t_k^*)$`.

## Definición de Variables y Supuestos

- `$P = \{x_0, x_1, \dots, x_n\}$`: partición del intervalo `$[a, b]$` en `$n$` subintervalos de ancho `$\Delta x_k = x_k - x_{k-1}$` y norma `$\|P\| = \max_k \Delta x_k$`.
- `$\Delta x = \frac{b-a}{n}$`: ancho uniforme en una partición regular.
- `$x_k^* \in [x_{k-1}, x_k]$`: punto muestra (izquierdo, derecho o punto medio) dentro del `$k$`-ésimo subintervalo.

## Desarrollo Analítico y Visual

### Paso 1: Notación Sigma y Fórmulas de Sumas Finitas

La notación sigma `$\sum_{k=1}^n a_k = a_1 + a_2 + \dots + a_n$` compacta sumas largas. Es lineal respecto a sumas y constantes, y permite evaluar sumas polinomiales sin expandir término a término gracias a estas identidades (demostrables por inducción):

$$
\sum_{k=1}^n c = nc, \qquad \sum_{k=1}^n k = \frac{n(n+1)}{2}, \qquad \sum_{k=1}^n k^2 = \frac{n(n+1)(2n+1)}{6}, \qquad \sum_{k=1}^n k^3 = \frac{n^2(n+1)^2}{4} \tag{m2-04b-1}
$$

### Paso 2: Área Bajo una Curva como Límite de Sumas de Riemann

¿Por qué funciona aproximar con rectángulos? Porque si `$f$` es continua en `$[a, b]$`, al refinar la partición (`$n \to \infty$` o `$\|P\| \to 0$`), el error entre la altura real de la curva y el techo plano de cada rectángulo tiende a cero más rápido de lo que crece el número de rectángulos.

$$
\int_a^b f(x)\,dx = \lim_{\|P\| \to 0} \sum_{k=1}^n f(x_k^*)\,\Delta x_k \tag{m2-04b-2}
$$

**Ejemplo resuelto paso a paso (cálculo explícito por límite de Riemann):**
Calculemos `$\int_0^2 (3x^2 + 1)\,dx$` usando partición regular y puntos fronterizos derechos.

1. **Definimos `$\Delta x$` y `$x_k^*$`**: sobre `$[0, 2]$`, `$\Delta x = \frac{2 - 0}{n} = \frac{2}{n}$` y `$x_k^* = 0 + k\Delta x = \frac{2k}{n}$`.
2. **Armamos la suma de Riemann `$S_n$`**:
   $$
   S_n = \sum_{k=1}^n f(x_k^*)\,\Delta x = \sum_{k=1}^n \left[3\left(\frac{2k}{n}\right)^2 + 1\right]\frac{2}{n} = \frac{2}{n}\sum_{k=1}^n \left(\frac{12k^2}{n^2} + 1\right)
   $$

3. **Aplicamos linealidad y las identidades de `(m2-04b-1)`**:
   $$
   S_n = \frac{24}{n^3}\sum_{k=1}^n k^2 + \frac{2}{n}\sum_{k=1}^n 1 = \frac{24}{n^3}\cdot \frac{n(n+1)(2n+1)}{6} + \frac{2}{n}(n) = 4\left(1 + \frac{1}{n}\right)\left(2 + \frac{1}{n}\right) + 2
   $$

4. **Tomamos el límite cuando `$n \to \infty$`**:
   $$
   \int_0^2 (3x^2 + 1)\,dx = \lim_{n\to\infty} S_n = 4(1)(2) + 2 = 10.
   $$

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 5.3.5 y 5.3.7). Panel doble comparativo para `$f(x) = 3x^2 + 1$` en `$[0, 2]$`: a la izquierda con `$n = 4$` rectángulos derechos mostrando el exceso visible sobre la curva; a la derecha con `$n = 12$` rectángulos mostrando la rápida convergencia hacia el área exacta `$A = 10$`.

> **Espacio para gráfica 2:** Comparación visual de sumas de Riemann sobre `$f(x) = 4 - x^2$` en `$[-1, 2]$` para `$n = 4$` usando extremos izquierdos, extremos derechos y puntos medios, ilustrando cómo el punto medio equilibra el error por exceso y por defecto en cada subintervalo.

### Paso 3: Área Neta con Signo y Propiedades de la Integral Definida

Cuando `$f(x)$` toma valores negativos en parte de `$[a, b]$`, los productos `$f(x_k^*)\Delta x_k$` son negativos en esos subintervalos. Por ello, la integral definida mide el **área neta con signo**: área sobre el eje `$x$` menos área bajo el eje `$x$`.

> **Error común:** Suponer que `$\int_a^b f(x)\,dx$` siempre da el área geométrica total positiva. Por ejemplo, para `$y = x^3$` en `$[-2, 1]$`, el área bajo el eje en `$[-2, 0]$` mide `$4$` y el área sobre el eje en `$[0, 1]$` mide `$\frac{1}{4}$`, por lo que `$\int_{-2}^1 x^3\,dx = -4 + \frac{1}{4} = -\frac{15}{4}$`, mientras que el área geométrica total es `$4 + \frac{1}{4} = \frac{17}{4}$`.

> **Espacio para gráfica 3:** (Basada en Zill y Wright, Fig. 5.4.12). Gráfica de `$y = x^3$` sobre `$[-2, 1]$` sombreando en rojo el área negativa `$A_1 = 4$` sobre `$[-2, 0]$` y en azul el área positiva `$A_2 = \frac{1}{4}$` sobre `$[0, 1]$`.

> **Intuición económica:** Si `$f(t)$` representa el flujo neto de caja en el instante `$t$` (negativo durante la fase de inversión inicial y positivo tras alcanzar el punto de equilibrio), `$\int_a^b f(t)\,dt$` entrega la acumulación neta de capital del proyecto en el periodo `$[a, b]$`.

### Simulador Interactivo: Sumas de Riemann e Integral

Aumenta el número de rectángulos $n$ y el límite superior $b$ para visualizar la convergencia de la suma de Riemann hacia la integral definida:

<eco-lab model="riemann-tfc-excedentes" layout="3"></eco-lab>

## Mini-glosario

- **Notación sigma:** Forma abreviada `$\sum_{k=1}^n a_k$` para representar sumas finitas de términos indexados.
- **Suma de Riemann:** Aproximación `$\sum_{k=1}^n f(x_k^*)\Delta x_k$` del área neta sobre una partición `$P$`.
- **Área neta con signo:** Diferencia entre el área sobre el eje `$x$` y el área debajo de este que calcula `$\int_a^b f(x)\,dx$`.

> **Siguiente paso:** En la [Clase 05A: Teorema Fundamental del Cálculo y Sustitución u](/cursos/matematicas-ii/matematicas-ii-05a-clase-06-teorema-fundamental-y-sustitucion) conectamos la antiderivada con la integral definida para evaluar integrales sin recurrir cada vez a límites de sumas.
