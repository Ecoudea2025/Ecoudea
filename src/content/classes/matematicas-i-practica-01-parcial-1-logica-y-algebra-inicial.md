---
title: "Práctica 01 (Parcial 1): Lógica, Conjuntos y Álgebra Inicial"
course: "matematicas-i"
order: 15
classType: "practica"
description: "Práctica del Parcial 1 (U1 a U2.4) con tablas de verdad, demostraciones, conjuntos, exponentes y gráficas de Venn."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 1: Lógica y Álgebra"]
---

## Lista de ejercicios

Prepara el **Parcial 1** (Unidad 1 hasta Productos notables de la Unidad 2) resolviendo cada bloque de forma progresiva.

### Bloque 1: Lógica Matemática, Cuantificadores y Conjuntos

> **Consejo de parcial:** Al negar un cuantificador anidado, cambia `$\forall$` por `$\exists$` (y viceversa) antes de negar el predicado interno.

1. **(Ejemplo resuelto — Implicación y contrarrecíproco):** Escriba el recíproco y el contrarrecíproco de *"Si `$f$` es diferenciable en `$a$`, entonces `$f$` es continua en `$a$`"* e indique cuál es equivalente al enunciado original.
2. **(Ejercicio guiado — Inclusión-exclusión y Venn):** En una encuesta a `$120$` estudiantes de Economía UdeA, `$75$` estudian Estadística `$(E)$`, `$55$` estudian Macroeconomía `$(M)$` y `$25$` cursan ambas. Halle cuántos estudian al menos una y cuántos no cursan ninguna.
   *Pista: Aplica `$n(E \cup M) = n(E) + n(M) - n(E \cap M)$` y resta del universo `$U = 120$`.*

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/practica1-venn-light.svg" alt="Diagrama de Venn con n(U)=120, solo E=50, intersección E∩M=25, solo M=30 y exterior=15." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/practica1-venn-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: conteo de regiones disjuntas en el diagrama de Venn del Parcial 1.</figcaption>
</figure>

### Bloque 2: Reales, Exponentes y Productos Notables

> **Consejo de parcial:** Convierte toda raíz `$\sqrt[n]{x^m}$` a potencia fraccionaria `$x^{m/n}$` antes de simplificar cocientes.

3. **(Ejemplo resuelto — Exponentes negativos y radicales):** Simplifique `$x^2 \cdot \frac{1}{2}(x^2 + 4)^{-1/2}(2x) + 2x\sqrt{x^2 + 4}$` (Zill & Wright, 2011).
4. **(Problema independiente — Expansión y cubos):**
   a) Desarrolle `$(1 - 2x)^3$` y determine el coeficiente de `$x^2$`.
   b) Evalúe sin calculadora `$(-27)^{5/3}$` y complete el cuadrado en `$2x^2 + 6x + 5$`.
5. **(Verdadero, Falso o Incierto — Justificación lógica y algebraica):** Indique si cada afirmación es verdadera o falsa y justifique brevemente:
   a) Para todo $a, b \in \mathbb{R}$, $\sqrt{a^2 + b^2} = a + b$.
   b) La negación de $\forall x \in \mathbb{R},\; \exists y \in \mathbb{R} : x + y = 0$ es $\exists x \in \mathbb{R},\; \forall y \in \mathbb{R} : x + y \ne 0$.
6. **(Aplicación económica — Tasas porcentuales):** Un bien aumenta su precio un $15\%$ en enero y luego cae un $15\%$ en febrero. Use el producto notable $(1 + r)(1 - r)$ para determinar si el precio final regresa al nivel inicial.

## Solucionario y Guía Analítica Paso a Paso

Revisa el procedimiento completo de cada punto antes de pasar al siguiente bloque.

### Solución 1
- **Recíproco:** *"Si `$f$` es continua en `$a$`, entonces `$f$` es diferenciable en `$a$`"* (Falso; contraejemplo `$f(x) = \lvert x \rvert$` en `$0$`).
- **Contrarrecíproco:** *"Si `$f$` no es continua en `$a$`, entonces `$f$` no es diferenciable en `$a$`"* (**Lógicamente equivalente** al enunciado original).

### Solución 2
`$n(E \cup M) = 75 + 55 - 25 = 105$` estudiantes cursan al menos una materia; fuera de la unión quedan `$120 - 105 = 15$` estudiantes.

> **Errores frecuentes:** Sumar `$75 + 55 = 130$` olvidando descontar la intersección de `$25$` estudiantes contados dos veces.

### Solución 3
Factorizando `$(x^2 + 4)^{-1/2}$`:

$$
\frac{x^3}{\sqrt{x^2 + 4}} + 2x\sqrt{x^2 + 4} = \frac{x^3 + 2x(x^2 + 4)}{\sqrt{x^2 + 4}} = \frac{3x^3 + 8x}{\sqrt{x^2 + 4}} \tag{M1-10.1}
$$

### Solución 4
a) `$(1 - 2x)^3 = 1 - 6x + 12x^2 - 8x^3$`, luego el coeficiente de `$x^2$` es `$12$`.
b) `$(-27)^{5/3} = (\sqrt[3]{-27})^5 = (-3)^5 = -243$`. Completando el cuadrado: `$2\left(x^2 + 3x + \frac{9}{4}\right) + 5 - \frac{9}{2} = 2\left(x + \frac{3}{2}\right)^2 + \frac{1}{2}$`.

### Solución 5
a) **Falsa.** Contraejemplo: con $a = 3$ y $b = 4$, $\sqrt{3^2 + 4^2} = \sqrt{25} = 5 \ne 3 + 4 = 7$.
b) **Verdadera.** Al negar una cadena de cuantificadores se invierte cada cuantificador ($\forall \leftrightarrow \exists$) y se niega el predicado final ($x + y = 0 \to x + y \ne 0$).

### Solución 6
Sea $P_0$ el precio inicial. Tras subir y bajar $15\%$:
$$
P_f = P_0(1 + 0.15)(1 - 0.15) = P_0(1 - 0.15^2) = P_0(1 - 0.0225) = 0.9775\,P_0
$$
El precio final **no** vuelve al inicial: queda un $2.25\%$ por debajo.

## Ejercicios Reto Adicionales

1. **Reto 1 (Demostración por contradicción e irracionalidad):** Demuestre que si $a \in \mathbb{Q}$ es distinto de cero y $b \in \mathbb{R} \setminus \mathbb{Q}$ es irracional, entonces el producto $a \cdot b$ es irracional.
   - **Solución:** Suponga por contradicción que $a \cdot b = q \in \mathbb{Q}$. Como $a \in \mathbb{Q}$ y $a \ne 0$, existe su inverso multiplicativo $a^{-1} \in \mathbb{Q}$. Multiplicando ambos lados por $a^{-1}$ obtenemos $b = q \cdot a^{-1}$. Como el producto de dos números racionales es racional, resultaría $b \in \mathbb{Q}$, lo cual contradice la hipótesis de que $b$ es irracional. Por tanto, $a \cdot b$ es irracional.

2. **Reto 2 (Leyes de De Morgan en conjuntos y economía):** En una cohorte de $80$ egresados, $A$ es el conjunto de quienes trabajan en el sector financiero y $B$ el de quienes cursan posgrado. Si $n(A) = 45$, $n(B) = 32$ y $n(A \cap B) = 12$, calcule cuántos egresados pertenecen a $(A \cup B)^c$ y verifique la igualdad $(A \cup B)^c = A^c \cap B^c$.
   - **Solución:** Por inclusión-exclusión, $n(A \cup B) = 45 + 32 - 12 = 65$. Luego $n\big((A \cup B)^c\big) = 80 - 65 = 15$ egresados ni trabajan en finanzas ni cursan posgrado. En efecto, estar fuera de la unión equivale exactamente a no pertenecer a $A$ ($A^c$) y simultáneamente no pertenecer a $B$ ($B^c$), es decir $A^c \cap B^c$.
