---
title: "Clase 02: Números Reales, Exponentes y Polinomios"
course: "matematicas-i"
order: 2
classType: "clase"
description: "Conjuntos numéricos, axiomas de campo de los reales, leyes de exponentes y radicales, polinomios y productos notables."
math: true
unit: "Unidad 2: Álgebra Real y Geometría Analítica"
conceptos: ["Números reales", "Leyes de exponentes", "Radicales", "Productos notables"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con las herramientas de demostración de la [Clase 01](/cursos/matematicas-i/matematicas-i-clase-01-logica-conjuntos-y-demostraciones) abordamos la primera parte de la **Unidad 2 (Elementos de álgebra)** del programa oficial de Matemáticas I (Grajales et al., 2015).

Toda ecuación económica —desde el interés compuesto `$A = P(1 + r)^t$` hasta una función de producción Cobb-Douglas `$Y = A K^\alpha L^{1-\alpha}$`— depende de manipular con precisión exponentes fraccionarios, radicales y expansiones polinomiales. Un error de signo o de potencia en estas operaciones invalida cualquier cálculo posterior de límites o derivadas.

## Definición de Variables y Supuestos

- `$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}$`: jerarquía de los conjuntos numéricos; `$\mathbb{Q}^* = \mathbb{R} - \mathbb{Q}$` denota los irracionales.
- `$a, b, c \in \mathbb{R}$`: números reales arbitrarios sujetos a los axiomas de campo.
- `$m, n \in \mathbb{Z}$` o `$\mathbb{Q}$`: exponentes e índices de radicación.
- `$P(x) = \sum_{k=0}^n a_k x^k$`: polinomio de grado `$n$` con `$a_n \ne 0$`.

## Desarrollo Analítico y Visual

Recorremos la estructura algebraica de `$\mathbb{R}$`, las leyes de exponentes y radicales, y las identidades de productos notables.

### Paso 1: Conjuntos Numéricos y Axiomas de Campo

Los números reales se clasifican en **racionales** —`$\mathbb{Q}$`, cocientes `$p/q$` con `$q \ne 0$` y expansión decimal finita o periódica) e **irracionales** —`$\mathbb{Q}^*$`, como `$\sqrt{2}, \pi, e$`, con expansión decimal infinita no periódica). Sobre `$\mathbb{R}$` rigen los axiomas de campo (clausura, asociatividad, conmutatividad, neutro `$0$` y `$1$`, inversos `$-a$` y `$a^{-1}$` para `$a \ne 0$`, y distributividad `$a(b+c) = ab + ac$`—.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/recta-real-light.svg" alt="Diagrama de inclusión N ⊂ Z ⊂ Q ⊂ R y recta real graduada ubicando racionales e irracionales (√2, e, π)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/recta-real-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: jerarquía de los conjuntos numéricos y su ubicación sobre la recta real.</figcaption>
</figure>

### Paso 2: Leyes de los Exponentes y Radicales

Para `$a, b > 0$` y exponentes racionales `$m, n$`, la potenciación y la radicación `$(a^{m/n} = \sqrt[n]{a^m})$` obedecen las reglas fundamentales:

$$
a^m a^n = a^{m+n}, \qquad \frac{a^m}{a^n} = a^{m-n}, \qquad (a^m)^n = a^{mn}, \qquad (ab)^n = a^n b^n \tag{M1-2.1}
$$

> **Common misconception:** Escribir `$\sqrt{a^2 + b^2} = a + b$` o `$(a + b)^2 = a^2 + b^2$`. La radicación y la potenciación **no** son distributivas respecto a la suma ni a la resta. Además, para todo real `$x$` se cumple `$\sqrt{x^2} = |x|$`, no `$x$`.

> **Intuición económica:** En modelos de crecimiento y funciones de producción con rendimientos constantes a escala, verificar que `$F(\lambda K, \lambda L) = \lambda^\alpha K^\alpha \lambda^{1-\alpha} L^{1-\alpha} = \lambda F(K, L)$` depende directamente de las leyes `(1)`.

### Paso 3: Polinomios y Productos Notables

Un **polinomio** de grado `$n$` en `$x$` es una suma finita de potencias enteras no negativas de `$x$`. Las identidades de **productos notables** aceleran tanto la expansión como la factorización inversa:

| Producto Notable | Identidad Algebraica | Uso Frecuente en Cálculo |
| :--- | :--- | :--- |
| Cuadrado de binomio | `$(a \pm b)^2 = a^2 \pm 2ab + b^2$` | Completar el cuadrado y cocientes diferenciales |
| Suma por diferencia | `$(a + b)(a - b) = a^2 - b^2$` | Racionalización con conjugados en límites |
| Cubo de binomio | `$(a \pm b)^3 = a^3 \pm 3a^2b + 3ab^2 \pm b^3$` | Derivada de `$x^3$` por definición |
| Suma/diferencia de cubos | `$a^3 \pm b^3 = (a \pm b)(a^2 \mp ab + b^2)$` | Factorización de indeterminaciones `$0/0$` |

> **Advertencia metodológica:** Al calcular el cociente diferencial de `$f(x) = x^3$` o `$f(x) = \sqrt{x}$`, expandir incorrectamente `$(x + h)^3$` o olvidar el término cruzado `$2xh$` destruye la cancelación de `$h$`.

> **Intuición económica:** Si el precio sube un `$10\%$` y la cantidad demandada cae un `$10\%$`, el ingreso `$(1 + 0.1)(1 - 0.1) = 1 - 0.01 = 0.99$` cae un `$1\%$` por la identidad de suma por diferencia.

## Mini-glosario

- **Número irracional:** Real que no puede expresarse como cociente de dos enteros; posee representación decimal infinita no periódica.
- **Axioma de campo:** Propiedad básica que rige la suma y la multiplicación en `$\mathbb{R}$`, garantizando existencia de neutros e inversos.
- **Producto notable:** Multiplicación algebraica con estructura fija que se expande por inspección sin efectuar la distribución término a término.

> **What's next:** En la [Clase 03: Factorización, Expresiones Racionales y Fracciones Parciales](/cursos/matematicas-i/matematicas-i-clase-03-factorizacion-racionales-y-fracciones-parciales) revertimos los productos notables para factorizar polinomios, simplificar cocientes, resolver sistemas lineales y descomponer fracciones racionales.
