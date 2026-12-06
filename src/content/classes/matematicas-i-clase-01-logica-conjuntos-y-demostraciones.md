---
title: "Clase 01: Lógica Matemática, Demostraciones y Conjuntos"
course: "matematicas-i"
order: 1
classType: "clase"
description: "Proposiciones, tablas de verdad, cuantificadores, reglas de inferencia, métodos de demostración y teoría de conjuntos."
math: true
unit: "Unidad 1: Lógica, Conjuntos y Demostraciones"
conceptos: ["Lógica proposicional", "Cuantificadores", "Demostración por contradicción", "Operaciones con conjuntos"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** Esta clase abre la **Unidad 1 del programa oficial de Matemáticas I (1504101)** de Economía UdeA y establece el lenguaje lógico sobre el cual se construyen los axiomas de los números reales, las demostraciones de límites y las condiciones de optimización (Grajales et al., 2015).

En economía y matemáticas, todo teorema adopta la forma de una implicación: *"si se cumplen ciertos supuestos (preferencias completas, transitivas y continuas), entonces existe una función de utilidad"*. Distinguir entre una condición necesaria, una condición suficiente y el contrarrecíproco evita falacias frecuentes al leer teoremas como *"si `$f$` es diferenciable, entonces es continua"*.

## Definición de Variables y Supuestos

- `$p, q, r$`: proposiciones lógicas simples con valor de verdad único —`$V$` o `$F$`—.
- `$\neg p, p \land q, p \lor q, p \implies q, p \iff q$`: conectivos de negación, conjunción, disyunción, condicional y bicondicional.
- `$\forall x \in A, \exists x \in A$`: cuantificadores universal (*"para todo"*) y existencial (*"existe al menos un"*).
- `$A, B \subseteq U$`: subconjuntos de un conjunto referencial o universal `$U$`.

## Desarrollo Analítico y Visual

Esta sección desarrolla las herramientas formales de la lógica proposicional, los métodos de demostración y el álgebra de conjuntos.

### Paso 1: Conectivos Lógicos, Tablas de Verdad e Implicación

Una **proposición** es un enunciado declarativo al que puede asignarse un valor de verdad —`$V$` o `$F$`—, pero no ambos. El conectivo más delicado en matemáticas es el **condicional** `$p \implies q$` —*"si `$p$`, entonces `$q$`*—, que únicamente es falso cuando el antecedente `$p$` es verdadero y el consecuente `$q$` es falso.

Asociadas a `$p \implies q$` existen tres variantes clave:

| Variante | Expresión Simbólica | Equivalencia Lógica |
| :--- | :--- | :--- |
| Directa | `$p \implies q$` | Equivalente al contrarrecíproco |
| Recíproca | `$q \implies p$` | No es equivalente a la directa |
| Contrarrecíproca | `$\neg q \implies \neg p$` | **Lógicamente equivalente** a `$p \implies q$` |

> **Common misconception:** Confundir una implicación `$p \implies q$` con su recíproca `$q \implies p$`. Que toda función diferenciable sea continua no significa que toda función continua sea diferenciable (por ejemplo, `$f(x) = |x|$` en `$x = 0$`—. En cambio, su contrarrecíproco (*"si no es continua, entonces no es diferenciable"*) siempre es válido.

### Paso 2: Cuantificadores y Negación

Para enunciados con variables libres se usan el **cuantificador universal** `$(\forall)$` y el **cuantificador existencial** `$(\exists)$`. La negación invierte ambos cuantificadores según las leyes de De Morgan generalizadas:

$$
\neg(\forall x,\, P(x)) \equiv \exists x,\, \neg P(x) \qquad \text{y} \qquad \neg(\exists x,\, P(x)) \equiv \forall x,\, \neg P(x) \tag{M1-1.1}
$$

> **Intuición económica:** Para refutar la afirmación *"todos los bienes normales cumplen la ley de la demanda"* basta exhibir **un único contraejemplo** (un bien Giffen).

### Paso 3: Métodos de Demostración

Para probar teoremas `$p \implies q$` se emplean cuatro estrategias clásicas:

1. **Método directo:** Se asume `$p$` verdadero y, mediante reglas de inferencia (Modus Ponens, Silogismo Hipotético), se deduce `$q$`.
2. **Contrarrecíproco (indirecto):** Se asume `$\neg q$` y se deduce `$\neg p$`.
3. **Reducción al absurdo:** Se asume `$p \land \neg q$` y se deriva una contradicción `$r \land \neg r$`.
4. **Refutación por contraejemplo:** Para falsar `$\forall x,\, P(x)$` se exhibe un `$x_0$` con `$\neg P(x_0)$`.

### Paso 4: Teoría de Conjuntos y Diagramas de Venn

Un conjunto se determina por **extensión** o por **comprensión**. Dados `$A, B \subseteq U$`, definimos las operaciones fundamentales:

- **Unión:** `$A \cup B = \{x \in U : x \in A \lor x \in B\}$`.
- **Intersección:** `$A \cap B = \{x \in U : x \in A \land x \in B\}$`.
- **Diferencia:** `$A - B = \{x \in U : x \in A \land x \notin B\}$`.
- **Complemento:** `$A^c = U - A$`.
- **Diferencia simétrica:** `$A \triangle B = (A - B) \cup (B - A)$`.

Para conjuntos finitos, el principio de inclusión-exclusión establece:

$$
n(A \cup B) = n(A) + n(B) - n(A \cap B) \tag{M1-1.2}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/venn-operaciones-light.svg" alt="Panel 2x2 de diagramas de Venn mostrando unión A∪B, intersección A∩B, diferencia A−B y (A∩B)−C." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/venn-operaciones-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: operaciones fundamentales entre conjuntos en diagramas de Venn.</figcaption>
</figure>

> **Intuición económica:** En encuestas de hogares o segmentación de mercados, la ecuación `(2)` evita el doble conteo de consumidores que compran simultáneamente dos productos sustitutos o pertenecen a dos categorías laborales.

## Mini-glosario

- **Tautología:** Proposición compuesta que resulta verdadera bajo toda asignación posible de valores de verdad.
- **Contrarrecíproco:** Implicación `$\neg q \implies \neg p$`, lógicamente equivalente a la proposición original `$p \implies q$`.
- **Reducción al absurdo:** Prueba que demuestra una tesis mostrando que su negación conduce a una contradicción lógica.
- **Inclusión-exclusión:** Fórmula combinatoria que calcula la cardinalidad de la unión de conjuntos descontando las intersecciones repetidas.

> **What's next:** En la [Clase 02: Números Reales, Exponentes y Polinomios](/cursos/matematicas-i/matematicas-i-clase-02-numeros-reales-exponentes-y-polinomios) aplicamos la estructura axiomática a `$\mathbb{R}$` y dominamos el álgebra de potencias, radicales y productos notables.
