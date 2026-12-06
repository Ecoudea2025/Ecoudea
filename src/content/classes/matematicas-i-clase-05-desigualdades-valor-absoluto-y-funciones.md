---
title: "Clase 05: Desigualdades, Valor Absoluto y Funciones"
course: "matematicas-i"
order: 5
classType: "clase"
description: "Orden en los reales, desigualdades lineales y no lineales, valor absoluto, dominio, funciones por partes, transformaciones y composición."
math: true
unit: "Unidad 3: Desigualdades y Funciones"
conceptos: ["Desigualdades", "Valor absoluto", "Función mayor entero", "Transformaciones de funciones"]
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con la geometría del plano de la [Clase 04](/cursos/matematicas-i/matematicas-i-clase-04-plano-cartesiano-recta-y-circunferencia) abierta, iniciamos la **Unidad 3 (Desigualdades, valor absoluto y funciones)** del programa oficial (`3.1` a `3.4`), integrando las gráficas de Zill Cap. 1 (Zill & Wright, 2011; Grajales et al., 2015).

Las desigualdades determinan los **dominios naturales** de las funciones con radicales, el conjunto de precios donde una empresa obtiene beneficios positivos `$(\Pi(q) > 0)$` y las franjas de proximidad `$\varepsilon$`-`$\delta$` en los límites.

## Definición de Variables y Supuestos

- `$a, b, c \in \mathbb{R}$`: extremos de intervalos abiertos `$(a, b)$`, cerrados `$[a, b]$` o semiabiertos.
- `$|x|$`: valor absoluto de `$x$`, definido como la distancia de `$x$` al origen.
- `$f: X \to Y$`: función real con dominio `$\text{Dom}(f) \subseteq \mathbb{R}$` y rango `$\text{Ran}(f)$`.
- `$c > 0$`: constante de traslación, reflexión o escalamiento sobre `$y = f(x)$`.

## Desarrollo Analítico y Visual

Abordamos la resolución de desigualdades, las propiedades del valor absoluto, el concepto de función real y su catálogo de transformaciones.

### Paso 1: Desigualdades Lineales, No Lineales y Valor Absoluto

Al multiplicar o dividir una desigualdad por un número negativo `$c < 0$`, **el sentido de la desigualdad se invierte**. Para desigualdades polinomiales o racionales no lineales (como `$x^2 + 2x - 15 \ge 0$`—:

1. Llevar todos los términos a un lado dejando cero en el otro.
2. Factorizar numerador y denominador para hallar los **valores críticos**.
3. Evaluar los signos de cada factor en los intervalos resultantes (**método del cementerio o tabla de signos**).

Para `$a > 0$`, las desigualdades con valor absoluto se traducen en intervalos:

$$
|u| < a \iff -a < u < a, \qquad |u| > a \iff u < -a \;\lor\; u > a \tag{M1-5.1}
$$

> **Common misconception:** Cancelar un denominador variable multiplicando ambos lados de `$\frac{x}{x - 2} \le 3$` por `$(x - 2)$`. Como el signo de `$(x - 2)$` depende de `$x$`, esa multiplicación destruye la dirección de la desigualdad en la mitad del dominio; siempre debe pasarse el `$3$` a restar y unificar en una sola fracción.

### Paso 2: Función Real, Dominio, Prueba Vertical y Funciones por Partes

Una función `$f: X \to Y$` asigna a cada `$x \in X$` un único `$y \in Y$`. Gráficamente, una curva representa una función si y solo si supera la **prueba de la recta vertical**. Su dominio implícito excluye ceros en denominadores y radicandos negativos en raíces de índice par.

Las **funciones definidas por partes**, como el valor absoluto o la función mayor entero `$\lfloor x \rfloor$`, modelan umbrales discretos y tarifas progresivas.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/funciones-mayor-entero-light.svg" alt="Panel doble: curva x = y^2 - 1 que falla la prueba de la recta vertical y función escalonada mayor entero." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/funciones-mayor-entero-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: prueba de la recta vertical y gráfica escalonada de la función mayor entero.</figcaption>
</figure>

> **Intuición económica:** El costo de envío postal o un impuesto a la renta por tramos marginales son funciones escalón o continuas a trozos, donde la regla algebraica cambia al cruzar un nivel crítico de peso o ingreso.

### Paso 3: Catálogo Potencia, Simetría y Transformaciones

Una función es **par** si `$f(-x) = f(x)$` (simétrica respecto al eje `$y$`— e **impar** si `$f(-x) = -f(x)$` (simétrica respecto al origen). A partir de una curva base `$y = f(x)$` y `$c > 0$`:

- **Traslaciones:** `$f(x) \pm c$` desplaza verticalmente; `$f(x \pm c)$` desplaza horizontalmente en sentido contrario al signo.
- **Reflexiones:** `$-f(x)$` refleja en el eje `$x$`; `$f(-x)$` refleja en el eje `$y$`.
- **Estiramientos/compresiones:** `$c\,f(x)$` escala verticalmente; `$f(cx)$` escala horizontalmente por factor `$1/c$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/transformaciones-raiz-light.svg" alt="Secuencia de transformaciones desde √x hasta y = 2 - 2√(x-3) con vértice en (3, 2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/transformaciones-raiz-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: reflexión, estiramiento y traslación de √x hasta el vértice (3, 2).</figcaption>
</figure>

### Paso 4: Operaciones y Composición de Funciones

Dadas `$f$` y `$g$`, el dominio de `$f \pm g$` y `$fg$` es `$\text{Dom}(f) \cap \text{Dom}(g)$`, y en `$f/g$` se excluye además `$g(x) = 0$`. La **composición** `$(f \circ g)(x) = f(g(x))$` tiene por dominio todos los `$x \in \text{Dom}(g)$` tales que `$g(x) \in \text{Dom}(f)$`, y en general `$f \circ g \ne g \circ f$`.

> **Intuición económica:** Si el ingreso `$R(q)$` depende de la producción `$q$` y la producción `$q(L)$` depende del trabajo empleado `$L$`, la composición `$(R \circ q)(L) = R(q(L))$` mide el **ingreso del producto** en función directa del número de trabajadores.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/funcion-racional-hueco-light.svg" alt="Gráfica de la función racional (x^2-2x-3)/(x^2-1) con asíntota vertical x=1, horizontal y=1 y hueco en (-1, 2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/funcion-racional-hueco-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: asíntotas vertical y horizontal junto con discontinuidad removible en (-1, 2).</figcaption>
</figure>

## Exploración Interactiva en Vivo

Laboratorio interactivo: ajusta amplitud, reflexión y traslaciones $(a, h, k)$ en tiempo real (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=transformaciones-funciones)):

<eco-lab model="transformaciones-funciones" layout="3"></eco-lab>

## Mini-glosario

- **Valor crítico (desigualdad):** Raíz del numerador o del denominador donde una expresión racional puede cambiar de signo.
- **Prueba de la recta vertical:** Criterio geométrico que valida una curva como función si ninguna vertical la corta más de una vez.
- **Composición de funciones:** Encadenamiento `$(f \circ g)(x) = f(g(x))$` que evalúa `$f$` sobre la salida de `$g$`.

> **What's next:** En la [Clase 06: Funciones Trigonométricas, Inversas, Exponenciales y Logarítmicas](/cursos/matematicas-i/matematicas-i-clase-06-funciones-trigonometricas-inversas-exp-log) completamos la Unidad 3 estudiando las funciones trascendentes y su invertibilidad.
