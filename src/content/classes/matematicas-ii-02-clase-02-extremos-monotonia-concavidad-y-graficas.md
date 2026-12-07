---
title: "Clase 02: Extremos, Monotonía, Concavidad y Gráficas"
course: "matematicas-ii"
order: 2
classType: "clase"
description: "Extremos absolutos y relativos, números críticos, criterios de la primera y segunda derivada, concavidad y trazado de curvas."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-1"
math: true
interactive: true
unit: "Unidad 1: Aplicaciones a la Derivada"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras dominar el cálculo de derivadas y la búsqueda de raíces en la [Clase 01](/cursos/matematicas-ii/matematicas-ii-01-clase-01-repaso-derivacion-y-metodo-de-newton), abordamos los subtemas `1.3`, `1.4` y `1.6` de la Unidad 1: usar `$f'$` y `$f''$` para determinar máximos, mínimos, concavidad y la forma exacta de cualquier gráfica (Zill y Wright, Sec. 4.3, 4.6, 4.7).

En análisis económico, conocer no solo dónde se anula una pendiente sino cómo cambia su curvatura distingue entre rendimientos crecientes a escala —`$f'' > 0$`— y rendimientos marginales decrecientes —`$f'' < 0$`—.

## Definición de Variables y Supuestos

- `$c \in \text{Dom}(f)$`: **número crítico** si `$f'(c) = 0$` o `$f'(c)$` no existe.
- `$[a, b]$`: intervalo cerrado donde toda función continua alcanza máximo y mínimo absolutos.
- `$(c, f(c))$`: **punto de inflexión** si existe recta tangente en `$c$` y cambia el signo de `$f''$`.

## Desarrollo Analítico y Visual

Integramos el Teorema del Valor Extremo con las pruebas de la primera y segunda derivada para construir curvas completas.

### Paso 1: Extremos Absolutos, Relativos y Números Críticos

Por el **Teorema del Valor Extremo**, si `$f$` es continua en `$[a, b]$`, alcanza un máximo absoluto y un mínimo absoluto, ya sea en los **puntos frontera** `$a, b$` o en un **número crítico** `$c \in (a, b)$`. Todo extremo relativo ocurre necesariamente en un número crítico, aunque el recíproco es falso —por ejemplo, `$x = 0$` es número crítico de `$f(x) = x^3$` sin ser extremo—.

> **Espacio para gráfica 1:** (Basada en Zill, Fig. 4.3.3 y 4.3.7). Curva continua sobre `$[a, b]$` mostrando un pico no diferenciable en `$c_1$` —mínimo relativo—, tangente horizontal en `$c_2$` —máximo relativo— y un extremo absoluto de frontera en `$b$`, señalando `$\text{mín} \le f(x) \le \text{máx}$`.

### Paso 2: Criterio de la Primera Derivada y Monotonía

Cuando `$f$` es continua en `$c$` y diferenciable en una vecindad perforada de `$c$`:

1. Si `$f'(x)$` cambia de `$+$` a `$-$` en `$c$`, entonces `$f(c)$` es un **máximo relativo**.
2. Si `$f'(x)$` cambia de `$-$` a `$+$` en `$c$`, entonces `$f(c)$` es un **mínimo relativo**.
3. Si `$f'(x)$` conserva el mismo signo a ambos lados de `$c$`, `$f(c)$` **no es extremo**.

> **Intuición económica:** En una curva de costo total cúbica `$C(q)$`, un tramo con `$C'(q) > 0$` indica que producir más siempre cuesta más, mientras que la variación de `$C'(q)$` revela cuándo operan economías o deseconomías de escala.

### Paso 3: Concavidad, Puntos de Inflexión y Segunda Derivada

Si `$f''(x) > 0$` en `$(a, b)$`, las tangentes giran en sentido antihorario y la gráfica es **cóncava hacia arriba**; si `$f''(x) < 0$`, es **cóncava hacia abajo**. Para clasificar un número crítico `$c$` con `$f'(c) = 0$`:

| Signo de `$f''(c)$` | Curvatura Local | Clasificación de `$f(c)$` |
| :--- | :--- | :--- |
| `$f''(c) < 0$` | Cóncava hacia abajo | **Máximo relativo** |
| `$f''(c) > 0$` | Cóncava hacia arriba | **Mínimo relativo** |
| `$f''(c) = 0$` | Prueba no concluyente | Aplicar criterio de la primera derivada |

> **Error común:** Suponer que todo punto donde `$f''(c) = 0$` es un punto de inflexión. En `$f(x) = x^4 + 1$`, `$f''(0) = 0$` pero `$f''(x) = 12x^2 \ge 0$` no cambia de signo, por lo que `$(0, 1)$` es un mínimo absoluto y no un punto de inflexión.

> **Espacio para gráfica 2:** (Basada en Zill, Fig. 4.6.3 y 4.7.4). Panel doble. Panel izquierdo: `$f(x) = x^3 - 3x^2 - 9x + 2$` con recta numérica de signos de `$f'$`, máximo relativo en `$(-1, 7)$`, mínimo relativo en `$(3, -25)$` e inflexión en `$(1, -9)$`. Panel derecho: sombreado con tintas sólidas diferenciando concavidad hacia abajo —`$f'' < 0$`— y hacia arriba —`$f'' > 0$`— a cada lado de la inflexión.

### Paso 4: Protocolo Sistemático de Trazado de Curvas

Para graficar cualquier función `$f$` usando cálculo: (1) determinar dominio, intersecciones y simetría; (2) identificar asíntotas verticales, horizontales u oblicuas; (3) hallar intervalos de monotonía y extremos con `$f'$`; (4) hallar concavidad e inflexiones con `$f''$`; y (5) trazar uniendo puntos críticos y comportamiento asintótico.

**Ejemplo resuelto paso a paso (asíntota oblicua y extremos):**
Analicemos `$f(x) = \frac{x^2 + 1}{x} = x + \frac{1}{x}$` para `$x \neq 0$`:
1. **Asíntotas:** vertical en `$x = 0$` (el denominador se anula) y oblicua `$y = x$`, ya que `$\lim_{x\to\pm\infty}[f(x) - x] = \lim_{x\to\pm\infty}\frac{1}{x} = 0$`.
2. **Primera derivada:** `$f'(x) = 1 - \frac{1}{x^2} = \frac{x^2 - 1}{x^2} = 0 \implies x = \pm 1$`.
3. **Segunda derivada:** `$f''(x) = \frac{2}{x^3}$`. En `$x = -1$`, `$f''(-1) = -2 < 0$` (máximo relativo en `$(-1, -2)$`); en `$x = 1$`, `$f''(1) = 2 > 0$` (mínimo relativo en `$(1, 2)$`).

> **Espacio para gráfica 3:** Panel sincronizado verticalmente para `$f(x) = x^3 - 3x^2 - 9x + 2$`, `$f'(x) = 3x^2 - 6x - 9$` y `$f''(x) = 6x - 6$` alineados en el mismo eje `$x$`, más gráfica adjunta de `$f(x) = x + \frac{1}{x}$` mostrando la asíntota oblicua `$y = x$` y la vertical `$x = 0$`.

> **Intuición económica:** En la función de producción neoclásica clásica con tramo inicial de rendimientos crecientes y luego decrecientes, el **punto de inflexión** marca exactamente el nivel de insumo donde el producto marginal alcanza su máximo antes de empezar a caer.


### Simulador Interactivo: Extremos y Optimización

Explora cómo cambian el beneficio $\Pi(Q)$, los puntos críticos donde $\Pi'(Q)=0$ y la concavidad:

<eco-lab model="optimizacion-monopolio-impuesto" layout="3"></eco-lab>

## Mini-glosario

- **Número crítico:** Valor `$c \in \text{Dom}(f)$` donde `$f'(c) = 0$` o `$f'(c)$` no existe.
- **Concavidad hacia arriba:** Propiedad geométrica de un intervalo donde `$f'(x)$` es creciente —`$f''(x) > 0$`— y la curva queda por encima de sus tangentes.
- **Punto de inflexión:** Punto continuo con recta tangente definida donde cambia el signo de la concavidad.

> **Siguiente paso:** En la [Clase 03: Optimización Económica, Rolle y Teorema del Valor Medio](/cursos/matematicas-ii/matematicas-ii-03-clase-03-optimizacion-economica-y-teorema-valor-medio) aplicamos estos criterios a problemas reales de beneficio, costos e inventarios y demostramos los teoremas del valor medio.
