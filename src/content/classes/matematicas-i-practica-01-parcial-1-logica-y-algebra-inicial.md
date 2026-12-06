---
title: "Práctica 01 (Parcial 1): Lógica, Conjuntos y Álgebra Inicial"
course: "matematicas-i"
order: 10
classType: "practica"
description: "Práctica del Parcial 1 (U1 a U2.4) con tablas de verdad, demostraciones, conjuntos, exponentes y gráficas de Venn."
math: true
unit: "Prácticas por Parcial"
conceptos: ["Parcial 1: Lógica y Álgebra"]
---

## Lista de ejercicios

Prepara el **Parcial 1** (Unidad 1 hasta Productos notables de la Unidad 2) resolviendo cada bloque de forma progresiva.

### Bloque 1: Lógica Matemática, Cuantificadores y Conjuntos

> **Exam tip:** Al negar un cuantificador anidado, cambia `$\forall$` por `$\exists$` (y viceversa) antes de negar el predicado interno.

1. **(Ejemplo resuelto — Implicación y contrarrecíproco):** Escriba el recíproco y el contrarrecíproco de *"Si `$f$` es diferenciable en `$a$`, entonces `$f$` es continua en `$a$`"* e indique cuál es equivalente al enunciado original.
2. **(Ejercicio guiado — Inclusión-exclusión y Venn):** En una encuesta a `$120$` estudiantes de Economía UdeA, `$75$` estudian Estadística `$(E)$`, `$55$` estudian Macroeconomía `$(M)$` y `$25$` cursan ambas. Halle cuántos estudian al menos una y cuántos no cursan ninguna.
   *Pista: Aplica `$n(E \cup M) = n(E) + n(M) - n(E \cap M)$` y resta del universo `$U = 120$`.*

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/practica1-venn-light.svg" alt="Diagrama de Venn con n(U)=120, solo E=50, intersección E∩M=25, solo M=30 y exterior=15." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/practica1-venn-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: conteo de regiones disjuntas en el diagrama de Venn del Parcial 1.</figcaption>
</figure>

### Bloque 2: Reales, Exponentes y Productos Notables

> **Exam tip:** Convierte toda raíz `$\sqrt[n]{x^m}$` a potencia fraccionaria `$x^{m/n}$` antes de simplificar cocientes.

3. **(Ejemplo resuelto — Exponentes negativos y radicales):** Simplifique `$x^2 \cdot \frac{1}{2}(x^2 + 4)^{-1/2}(2x) + 2x\sqrt{x^2 + 4}$` (Zill, Autoevaluación #7).
4. **(Problema independiente — Expansión y cubos):**
   a) Desarrolle `$(1 - 2x)^3$` y determine el coeficiente de `$x^2$`.
   b) Evalúe sin calculadora `$(-27)^{5/3}$` y complete el cuadrado en `$2x^2 + 6x + 5$`.

## Solucionario y Guía Analítica Paso a Paso

Revisa el procedimiento completo de cada punto antes de pasar al siguiente bloque.

### Solución 1
- **Recíproco:** *"Si `$f$` es continua en `$a$`, entonces `$f$` es diferenciable en `$a$`"* (Falso; contraejemplo `$f(x) = \lvert x \rvert$` en `$0$`—.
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

## Rúbrica de autoevaluación

| Criterio | Peso | Indicador de Logro Esperado |
| :--- | :--- | :--- |
| Rigor lógico y de conjuntos | 35% | Distingue recíproco de contrarrecíproco y evita doble conteo |
| Leyes de exponentes | 30% | Opera potencias fraccionarias y negativas sin distribuir sobre sumas |
| Productos notables | 20% | Expande binomios y completa cuadrados sin errores de signo |
| Presentación KaTeX | 15% | Pasos algebraicos ordenados y justificados |
