---
title: "Clase 03: Optimización Económica y Teorema del Valor Medio"
course: "matematicas-ii"
order: 3
classType: "clase"
description: "Problemas de optimización en economía, criterio del único número crítico, Teorema de Rolle y Teorema del Valor Medio."
bloom: "aplicar, analizar, evaluar"
prerequisites: "matematicas-ii-2"
math: true
interactive: true
unit: "Unidad 1: Aplicaciones a la Derivada"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con los criterios de primera y segunda derivada de la [Clase 02](/cursos/matematicas-ii/matematicas-ii-02-clase-02-extremos-monotonia-concavidad-y-graficas), abordamos los subtemas `1.5` y `1.7`: optimización aplicada a la economía y los teoremas de Rolle y del Valor Medio (Zill y Wright, Sec. 4.4 y 4.8).

Toda firma racional optimiza una función objetivo —maximizar beneficios, minimizar costo medio o tamaño de inventario— bajo restricciones tecnológicas o de mercado. A la vez, el **Teorema del Valor Medio (TVM)** es el puente teórico que garantiza las pruebas de monotonía y la demostración del Teorema Fundamental del Cálculo.

## Definición de Variables y Supuestos

- `$q \ge 0$`: nivel de producción o cantidad vendida; `$p(q)$`: demanda inversa.
- `$I(q) = p(q)q$`, `$C(q)$`, `$\Pi(q) = I(q) - C(q)$`: funciones de ingreso, costo y beneficio.
- `$[a, b]$`: intervalo cerrado donde `$f$` es continua y diferenciable en `$(a, b)$`.

## Desarrollo Analítico y Visual

Formulamos el protocolo de optimización económica y demostramos el vínculo geométrico entre tangente y secante en el TVM.

### Paso 1: Optimización Económica con Restricciones

Para optimizar una magnitud económica: (1) definir la función objetivo; (2) usar la restricción para reducirla a una variable `$x$`; (3) fijar el dominio práctico; y (4) hallar el extremo absoluto —si el intervalo es abierto como `$(0, \infty)$` y hay un único número crítico `$c$`, por el **Teorema del Único Número Crítico** un extremo relativo en `$c$` es extremo absoluto—.

1. **Maximización del beneficio:** La C.P.O. `$\Pi'(q^*) = 0$` equivale a `$I'(q^*) = C'(q^*)$` (**ingreso marginal igual a costo marginal**), y la C.S.O. exige `$\Pi''(q^*) < 0 \iff I''(q^*) < C''(q^*)$`.
2. **Minimización del costo medio:** Si `$C_{\text{med}}(q) = \frac{C(q)}{q}$` para `$q > 0$`, entonces:

$$
C_{\text{med}}'(q) = \frac{q\,C'(q) - C(q)}{q^2} = 0 \iff C'(q^*) = \frac{C(q^*)}{q^*} = C_{\text{med}}(q^*) \tag{m2-03-1}
$$

> **Intuición económica:** La ecuación `(1)` demuestra un resultado clásico de microeconomía: el costo marginal `$C'(q)$` corta siempre a la curva de costo medio `$C_{\text{med}}(q)$` exactamente en su punto mínimo.

> **Espacio para gráfica 1:** (Basada en Zill, Fig. 4.8.9 y enfoque microeconómico). Panel doble. Panel izquierdo: curvas de costo medio `$C_{\text{med}}(q) = \frac{CF}{q} + aq + b$` y costo marginal `$C'(q) = 2aq + b$` cruzándose exactamente en el mínimo absoluto de `$C_{\text{med}}$` en `$q^* = \sqrt{CF/a}$`. Panel derecho: gráfica de función objetivo de costo mínimo `$L(x) = 2x + 4500/x$` en `$(0, \infty)$` con mínimo único en `$(15\sqrt{10}, 60\sqrt{10})$`.

### Paso 2: Optimización con Impuesto Específico en Monopolio

Suponga un monopolista con demanda `$p(q) = a - bq$` y costo `$C(q) = cq$`, gravado con un impuesto específico `$t$` por unidad (`$C_t(q) = (c + t)q$`). Su beneficio es `$\Pi(q) = (a - bq)q - (c + t)q$`. Igualando `$\Pi'(q) = a - 2bq - (c + t) = 0$`:

$$
q^*(t) = \frac{a - c - t}{2b}, \qquad p^*(t) = \frac{a + c + t}{2} \tag{m2-03-2}
$$

La derivada `$\frac{dp^*}{dt} = \frac{1}{2}$` revela que, con demanda lineal y costo marginal constante, el monopolista traslada exactamente la **mitad** del impuesto al precio del consumidor.

> **Intuición económica:** A diferencia de la competencia perfecta con costo marginal constante donde el consumidor absorbe el `$100\%$` del impuesto, el monopolista reduce su producción para sostener el margen y solo traslada el `$50\%$`.

### Paso 3: Teorema de Rolle y Teorema del Valor Medio

Si `$f$` es continua en `$[a, b]$`, diferenciable en `$(a, b)$` y `$f(a) = f(b) = 0$`, el **Teorema de Rolle** asegura que existe `$c \in (a, b)$` con `$f'(c) = 0$`. Al inclinar esa cuerda secante entre `$(a, f(a))$` y `$(b, f(b))$`, se obtiene el **Teorema del Valor Medio**:

$$
\exists\, c \in (a, b) \quad \text{tal que} \quad f'(c) = \frac{f(b) - f(a)}{b - a} \tag{m2-03-3}
$$

> **Error común:** Aplicar Rolle o el TVM sin verificar la diferenciabilidad en todo el abierto `$(a, b)$`. En `$f(x) = 1 - x^{2/3}$` sobre `$[-1, 1]$`, se cumple `$f(-1) = f(1) = 0$`, pero no existe `$c$` con `$f'(c) = 0$` porque `$f$` tiene una cúspide no diferenciable en `$x = 0$` (Zill y Wright, Fig. 4.4.4).

> **Espacio para gráfica 2:** (Basada en Zill, Fig. 4.4.6 y 4.4.7). Curva suave `$y = f(x)$` sobre `$[a, b]$` con la recta secante azul uniendo `$(a, f(a))$` y `$(b, f(b))$`, y dos rectas tangentes paralelas en rojo en `$c_1$` y `$c_2$` con pendiente `$m_{\text{tan}} = m_{\text{sec}}$`, mostrando la distancia vertical `$d(x)$`.


### Simulador Interactivo: Monopolio, Costo Medio e Impuesto

Varía el intercepto de demanda $a$, el costo marginal $c$ y el impuesto unitario $t$ para ver la incidencia tributaria y el equilibrio $IMg = CMg + t$:

<eco-lab model="optimizacion-monopolio-impuesto" layout="3"></eco-lab>

## Mini-glosario

- **Ingreso y costo marginal:** Derivadas `$I'(q)$` y `$C'(q)$` que miden la variación del ingreso o costo total ante una unidad adicional.
- **Teorema de Rolle:** Caso particular del TVM donde `$f(a) = f(b)$` garantiza al menos una tangente horizontal interior.
- **Teorema del Valor Medio:** Garantiza un punto interior donde la tasa de cambio instantánea iguala a la tasa promedio sobre `$[a, b]$`.

> **Siguiente paso:** En la [Clase 04A: Antiderivadas e Integración Indefinida](/cursos/matematicas-ii/matematicas-ii-04a-clase-04-antiderivadas-integracion-indefinida) invertimos la derivación para reconstruir funciones totales de costo e ingreso a partir de sus tasas marginales.
