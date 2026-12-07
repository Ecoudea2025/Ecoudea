---
title: "Clase 08: La Derivada, Recta Tangente y Reglas de Derivación"
course: "matematicas-i"
order: 13
classType: "clase"
description: "Recta tangente, definición de derivada, diferenciabilidad, reglas básicas, cadena, derivación implícita y trascendentes."
math: true
unit: "Unidad 5: La Derivada y sus Aplicaciones"
conceptos: ["Derivada", "Regla de la cadena", "Derivación implícita"]
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 07A](/cursos/matematicas-i/matematicas-i-clase-07a-limites-laterales-y-formas-indeterminadas) estudiamos las formas indeterminadas `$0/0$`. El límite más importante del cálculo diferencial tiene precisamente esa forma: el **cociente diferencial**, que mide la pendiente exacta de una curva en un punto y su razón de cambio instantánea (Zill & Wright, 2011; Grajales et al., 2015).

Mientras la razón de cambio promedio `$\frac{f(a+h)-f(a)}{h}$` mide la pendiente de la recta secante entre dos puntos, la economía necesita tasas instantáneas en un nivel específico de producción: el **costo marginal** `$C'(q)$`, el **ingreso marginal** `$I'(q)$` y la **elasticidad precio**. Al hacer `$h \to 0$`, las rectas secantes giran hasta convertirse en la recta tangente.

## Definición de Variables y Supuestos

- `$h = \Delta x$`: incremento en la variable independiente alrededor de `$x$` o `$a$`.
- `$m_{\text{sec}}, m_{\text{tan}}$`: pendientes de la recta secante y de la recta tangente en `$(a, f(a))$`.
- `$f'(x), \frac{dy}{dx}, y'$`: notaciones equivalentes de la primera derivada respecto a `$x$`.
- `$f^{(n)}(x), \frac{d^n y}{dx^n}$`: derivada de orden superior `$n \ge 2$`.
- `$u = g(x)$`: función intermedia diferenciable en la regla de la cadena.

## Desarrollo Analítico y Visual

Construimos la derivada desde su origen geométrico en la recta tangente hasta las técnicas avanzadas para funciones compuestas, implícitas y trascendentes.

### Paso 1: El Problema de la Recta Tangente y la Definición de Derivada

Dada una función `$f$` continua en `$a$`, la recta secante que pasa por `$P(a, f(a))$` y `$Q(a + h, f(a + h))$` tiene pendiente `$m_{\text{sec}} = \frac{f(a+h) - f(a)}{h}$`. La **derivada** de `$f$` en `$x$` se define como el límite del cociente diferencial cuando existe:

$$
f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h} \tag{M1-8.1}
$$

Su cálculo directo sigue cuatro pasos: (i) evaluar `$f(x+h)$`, (ii) simplificar `$f(x+h) - f(x)$` buscando un factor `$h$`, (iii) dividir entre `$h$` cancelando `$h \ne 0$`, y (iv) tomar el límite cuando `$h \to 0$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/secante-tangente-light.svg" alt="Recta secante entre (a, f(a)) y (a+h, f(a+h)) convergiendo a la recta tangente cuando h → 0." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/secante-tangente-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: interpretación geométrica de la derivada como límite de rectas secantes.</figcaption>
</figure>

### Paso 2: Diferenciabilidad frente a Continuidad

Un teorema central establece que **si `$f$` es diferenciable en `$a$`, entonces `$f$` es continua en `$a$`**:

$$
\lim_{x \to a} [f(x) - f(a)] = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}(x - a) = f'(a) \cdot 0 = 0 \tag{M1-8.2}
$$

Sin embargo, el recíproco es falso. Una función continua en `$a$` **no es diferenciable en `$a$`** si presenta cualquiera de estas tres geometrías:

1. Un **pico o esquina**, donde las derivadas laterales `$f'_-(a)$` y `$f'_+(a)$` existen pero son distintas (caso `$f(x) = |x|$` en `$x = 0$`, con pendientes `$-1$` y `$+1$`).
2. Una **tangente vertical**, donde `$\lim_{x \to a} |f'(x)| = \infty$` (caso `$f(x) = x^{1/3}$` en `$x = 0$`).
3. Una **cúspide**, donde la tangente es vertical y `$f'(x)$` cambia de signo a ambos lados (caso `$f(x) = x^{2/3}$` en `$x = 0$`).

> **Error común:** Escribir `$y - y_0 = f'(x) \cdot (x - x_0)$` como ecuación de la recta tangente. La derivada `$f'(x)$` es una función que entrega la pendiente; para obtener la recta tangente en `$(x_0, y_0)$` debe evaluarse primero en `$x_0$`: `$y - y_0 = f'(x_0)(x - x_0)$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/derivada-no-existe-light.svg" alt="Esquina en f(x) = |x| y tangente vertical en f(x) = x^(1/3) en el origen." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/derivada-no-existe-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: dos casos clásicos de no derivabilidad en x = 0: esquina y tangente vertical.</figcaption>
</figure>

### Paso 3: Reglas Básicas, Producto, Cociente y Orden Superior

Para evitar el cociente diferencial en cada ejercicio, se deducen las reglas operativas para funciones diferenciables `$f$` y `$g$` y constante `$c \in \mathbb{R}$`:

| Regla | Fórmula de Derivación | Comentario Analítico |
| :--- | :--- | :--- |
| Constante y potencia | `$\frac{d}{dx}(c) = 0, \quad \frac{d}{dx}(x^n) = nx^{n-1}$` | Válida para todo exponente real `$n \in \mathbb{R}$` |
| Linealidad | `$\frac{d}{dx}[c\,f(x) \pm g(x)] = c\,f'(x) \pm g'(x)$` | Conserva combinaciones lineales |
| Producto | `$\frac{d}{dx}[f(x)g(x)] = f(x)g'(x) + g(x)f'(x)$` | Nunca es el producto de las derivadas |
| Cociente | `$(f/g)' = \frac{gf' - fg'}{g^2}$` | Requiere `$g(x) \ne 0$` |

Al derivar `$f'(x)$` de forma sucesiva se obtienen las **derivadas de orden superior** `$f''(x)$`, `$f'''(x)$`, ..., `$f^{(n)}(x)$`. En particular, `$f''(x)$` mide la razón de cambio de la pendiente de `$f$`.

> **Intuición económica:** Si el ingreso total es `$I(q) = p(q) \cdot q$`, la regla del producto muestra inmediatamente por qué el ingreso marginal es `$I'(q) = p(q) + q\,p'(q)$`: al vender una unidad adicional se gana el precio `$p(q)$`, pero se pierde `$q\,|p'(q)|$` por la caída del precio sobre las unidades previas.

### Paso 4: Regla de la Cadena y Derivación de Funciones Trascendentes

Si `$y = f(u)$` es diferenciable en `$u = g(x)$` y `$g$` es diferenciable en `$x$`, entonces la composición `$y = f(g(x))$` tiene derivada:

$$
\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx} = f'(g(x)) \cdot g'(x) \tag{M1-8.3}
$$

Combinando (M1-8.3) con los límites trigonométricos y las propiedades de `$e^x$` y `$\ln x$`, se construye la tabla completa de derivadas elementales:

$$
\begin{align*}
\frac{d}{dx} \sin u &= \cos u \frac{du}{dx}, & \frac{d}{dx} \cos u &= -\sin u \frac{du}{dx}, & \frac{d}{dx} \tan u &= \sec^2 u \frac{du}{dx} \\
\frac{d}{dx} e^u &= e^u \frac{du}{dx}, & \frac{d}{dx} b^u &= b^u (\ln b) \frac{du}{dx}, & \frac{d}{dx} \ln|u| &= \frac{1}{u} \frac{du}{dx}
\end{align*} \tag{M1-8.4}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/gaussiana-extremos-light.svg" alt="Gráfica de y = 3x²e^(-x²) con mínimo en (0, 0) y máximos simétricos en (±1, 3/e)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/gaussiana-extremos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: puntos con tangente horizontal en y = 3x²e^(-x²).</figcaption>
</figure>

### Paso 5: Derivación Implícita, Inversas y Logarítmica

Cuando una ecuación `$F(x, y) = 0$` no permite despejar `$y$` de forma explícita (como `$x^3 + y^3 = 3xy$`), se aplica **derivación implícita**: se derivan ambos miembros respecto a `$x$` tratando `$y$` como función diferenciable de `$x$` mediante `$\frac{d}{dx}(y^n) = n y^{n-1} \frac{dy}{dx}$`, y luego se despeja `$\frac{dy}{dx}$`.

Para una función inyectiva `$f$` con inversa `$f^{-1}$`, la reflexión respecto a `$y = x$` implica que las pendientes en `$(a, b)$` y `$(b, a)$` son recíprocas:

$$
\frac{d}{dx} f^{-1}(x) = \frac{1}{f'(f^{-1}(x))}, \qquad \text{con } f'(f^{-1}(x)) \ne 0 \tag{M1-8.5}
$$

De (M1-8.5) se deducen las derivadas de las trigonométricas inversas, como `$\frac{d}{dx}\arcsin x = \frac{1}{\sqrt{1 - x^2}}$` y `$\frac{d}{dx}\arctan x = \frac{1}{1 + x^2}$`. Finalmente, para funciones de tipo `$y = [f(x)]^{g(x)}$` o cocientes con múltiples factores y radicales, se aplica **derivación logarítmica**: tomar `$\ln$` a ambos lados, expandir con leyes de los logaritmos y derivar implícitamente `$\frac{1}{y}\frac{dy}{dx}$`.

> **Intuición económica:** La tasa de variación porcentual de cualquier variable económica positiva `$Y(t)$` es precisamente `$\frac{d}{dt} \ln Y(t) = \frac{Y'(t)}{Y(t)}$`, y la **elasticidad** de `$y$` respecto a `$x$` se expresa de forma compacta como `$\eta_{y,x} = \frac{x}{y}\frac{dy}{dx}$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/inversa-pendientes-light.svg" alt="Simetría de f(x)=x²+1 y f⁻¹(x)=√(x-1) mostrando tangentes con pendientes recíprocas 4 y 1/4." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/inversa-pendientes-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: relación recíproca entre las pendientes de f y su inversa en puntos reflejados.</figcaption>
</figure>

## Exploración Interactiva en Vivo

Laboratorio interactivo: encoge $h \to 0$ para ver la secante convertirse en tangente (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=derivada-optimizacion)):

<eco-lab model="derivada-optimizacion" layout="3"></eco-lab>

## Mini-glosario

- **Cociente diferencial:** Razón `$\frac{f(x+h)-f(x)}{h}$` cuya convergencia al hacer `$h \to 0$` define la derivada.
- **Tangente vertical:** Punto continuo donde la pendiente de la recta tangente diverge `$(|f'(x)| \to \infty)$` y la función no es diferenciable.
- **Regla de la cadena:** Fórmula que multiplica la derivada de la función externa evaluada en la interna por la derivada de la función interna.
- **Derivación logarítmica:** Técnica que transforma potencias variables, productos y cocientes complejos en sumas mediante `$\ln y$`.
- **Tasa marginal:** Derivada de una función económica total respecto a la cantidad ($C'(q)$, $I'(q)$), que mide el cambio aproximado por unidad adicional.

> **Siguiente paso:** En la [Clase 09: Aplicaciones de la Derivada: Análisis Gráfico y Optimización](/cursos/matematicas-i/matematicas-i-clase-09-aplicaciones-de-la-derivada) usamos la primera y segunda derivada para trazar curvas completas, resolver límites avanzados y optimizar funciones económicas.
