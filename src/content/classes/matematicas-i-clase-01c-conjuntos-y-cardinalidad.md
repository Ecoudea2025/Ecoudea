---
title: "Clase 01C: Teoría de Conjuntos, Leyes y Cardinalidad"
course: "matematicas-i"
order: 3
classType: "clase"
description: "Operaciones entre conjuntos (unión, intersección, diferencia, complemento y diferencia simétrica), leyes de De Morgan con diagramas de Venn y problemas de cardinalidad."
math: true
unit: "Unidad 1: Lógica, Conjuntos y Demostraciones"
conceptos: ["Conjunto", "Diferencia simétrica", "Complemento", "Cardinalidad"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** En las [Clases 01A](/cursos/matematicas-i/matematicas-i-clase-01a-logica-proposicional-tablas) y [01B](/cursos/matematicas-i/matematicas-i-clase-01b-inferencia-y-demostraciones) formalizamos los conectivos lógicos. Ahora traducimos exactamente esa estructura al lenguaje de los **conjuntos**: la disyunción ($\lor$) corresponde a la unión ($\cup$), la conjunción ($\land$) a la intersección ($\cap$) y la negación ($\neg$) al complemento ($A^c$) (Grajales et al., 2015).

---

## Operaciones Fundamentales entre Conjuntos

Sea $U$ un conjunto universal y sean $A, B \subseteq U$:

1. **Unión:** $A \cup B = \{x \in U : x \in A \lor x \in B\}$.
2. **Intersección:** $A \cap B = \{x \in U : x \in A \land x \in B\}$.
3. **Diferencia:** $A - B = \{x \in U : x \in A \land x \notin B\}$.
4. **Complemento:** $A^c = U - A = \{x \in U : x \notin A\}$.
5. **Diferencia simétrica:** $A \triangle B = (A - B) \cup (B - A) = (A \cup B) - (A \cap B)$ (elementos que están en $A$ o en $B$, pero no en ambos).

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/venn-operaciones-light.svg" alt="Panel 2x2 de diagramas de Venn mostrando unión A∪B, intersección A∩B, diferencia A−B y (A∩B)−C." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/venn-operaciones-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: operaciones fundamentales entre conjuntos (unión, intersección, diferencia y combinación de tres conjuntos) en diagramas de Venn.</figcaption>
</figure>

---

## Leyes de De Morgan y Diferencia Simétrica en Diagramas de Venn

Las leyes de De Morgan para conjuntos reflejan exactamente las de la lógica proposicional:

$$
\begin{align*}
(A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c \tag{M1-1C.1}
\end{align*}
$$

La primera identidad afirma que todo lo que está *fuera* de la unión $A \cup B$ coincide exactamente con lo que está *fuera de $A$ y a la vez fuera de $B$*.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/venn-demorgan-simetrica-light.svg" alt="Diagramas de Venn comparando la ley de De Morgan (A∪B)^c = A^c∩B^c (panel izquierdo) y la diferencia simétrica A△B (panel derecho)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/venn-demorgan-simetrica-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: verificación visual de la ley de De Morgan (región exterior a la unión) y de la diferencia simétrica (unión excluyendo la intersección).</figcaption>
</figure>

---

## Cardinalidad y Principio de Inclusión-Exclusión

Si $A$ y $B$ son conjuntos finitos, $n(A)$ denota su número de elementos. Al contar $n(A \cup B)$, los elementos de $A \cap B$ se cuentan dos veces si simplemente sumamos $n(A) + n(B)$; por eso debemos restar una vez la intersección:

$$
\begin{align*}
n(A \cup B) = n(A) + n(B) - n(A \cap B) \tag{M1-1C.2}
\end{align*}
$$

Para tres conjuntos finitos $A, B, C$:

$$
\begin{align*}
n(A \cup B \cup C) = n(A) + n(B) + n(C) - n(A \cap B) - n(A \cap C) - n(B \cap C) + n(A \cap B \cap C) \tag{M1-1C.3}
\end{align*}
$$

### Ejemplo resuelto paso a paso (encuesta estudiantil)

En una facultad de 150 estudiantes, 85 cursan Microeconomía ($M$), 70 cursan Estadística ($E$) y 35 cursan ambas. ¿Cuántos estudiantes no cursan ninguna de las dos?

1. Calculamos los estudiantes en al menos una materia usando `(M1-1C.2)`:
   $$
   n(M \cup E) = 85 + 70 - 35 = 120
   $$

2. Restamos del universo $n(U) = 150$:
   $$
   n((M \cup E)^c) = 150 - 120 = 30
   $$

3. **Conclusión:** 30 estudiantes no cursan ninguna de las dos materias (50 solo $M$, 35 ambas, 35 solo $E$, y 30 fuera).

> **Error común:** Olvidar restar $n(A \cap B)$ cuando se suman dos categorías en encuestas económicas, lo que produce porcentajes mayores al 100% o conteos inflados.

---

## Mini-glosario

- **Conjunto:** Colección bien definida de objetos distintos llamados elementos.
- **Diferencia simétrica:** Conjunto $A \triangle B$ formado por los elementos que pertenecen exactamente a uno de los dos conjuntos.
- **Complemento:** Conjunto $A^c$ de todos los elementos del universo $U$ que no pertenecen a $A$.
- **Cardinalidad:** Número de elementos de un conjunto finito, denotado $n(A)$.

> **Siguiente paso:** En la [Clase 02: Números Reales, Exponentes y Polinomios](/cursos/matematicas-i/matematicas-i-clase-02-numeros-reales-exponentes-y-polinomios) iniciamos la Unidad 2 estudiando la estructura de la recta real y las operaciones algebraicas fundamentales.
