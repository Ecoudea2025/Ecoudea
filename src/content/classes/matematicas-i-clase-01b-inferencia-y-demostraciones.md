---
title: "Clase 01B: Reglas de Inferencia y Métodos de Demostración"
course: "matematicas-i"
order: 2
classType: "clase"
description: "Reglas de inferencia lógica (Modus Ponens, Modus Tollens, silogismos) aplicadas paso a paso y métodos de demostración directa, contrarrecíproca y por contradicción."
math: true
unit: "Unidad 1: Lógica, Conjuntos y Demostraciones"
conceptos: ["Modus Ponens", "Modus Tollens", "Silogismo disyuntivo", "Demostración por contradicción", "Contrarrecíproca"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 01A](/cursos/matematicas-i/matematicas-i-clase-01a-logica-proposicional-tablas) construimos tablas de verdad. Sin embargo, cuando un argumento tiene 4 o 5 proposiciones, las tablas crecen exponencialmente ($2^5 = 32$ filas). Para razonar con agilidad en matemáticas y economía usamos **reglas de inferencia** y **métodos formales de demostración** (Grajales et al., 2015).

---

## Principales Reglas de Inferencia

Una regla de inferencia es una forma argumental válida: si las premisas son verdaderas, la conclusión queda garantizada necesariamente.

1. **Modus Ponens (MP):** de $p \implies q$ y $p$, se concluye $q$.
2. **Modus Tollens (MT):** de $p \implies q$ y $\neg q$, se concluye $\neg p$.
3. **Modus Ponendo Tollens (MPT):** de $p \lor q$ (disyunción exclusiva o alternativa descartada) y $\neg p$, también conocido como **Silogismo Disyuntivo (SD):** de $p \lor q$ y $\neg p$, se concluye $q$.
4. **Silogismo Hipotético (SH):** de $p \implies q$ y $q \implies r$, se concluye $p \implies r$.
5. **Simplificación (S) y Adjunción (A):** de $p \land q$ se obtiene $p$; de $p$ y $q$ por separado se obtiene $p \land q$.

### Ejemplo resuelto paso a paso (deducción línea por línea)

Demuestre $r \land s$ a partir de las siguientes premisas:
- Premisa 1: $p \implies q$
- Premisa 2: $\neg q \lor r$
- Premisa 3: $p$
- Premisa 4: $r \implies s$

**Solución justificada:**
1. $p \implies q$ *(Premisa 1)*
2. $\neg q \lor r$ *(Premisa 2)*
3. $p$ *(Premisa 3)*
4. $r \implies s$ *(Premisa 4)*
5. $q$ *(Modus Ponens entre 1 y 3)*
6. $r$ *(Silogismo Disyuntivo entre 2 y 5, usando que $q \equiv \neg(\neg q)$)*
7. $s$ *(Modus Ponens entre 4 y 6)*
8. $r \land s$ *(Adjunción entre 6 y 7)*

---

## Los Tres Métodos de Demostración Matemática

Para probar una implicación universal $P \implies Q$:

### 1. Demostración Directa
Se asume que $P$ es verdadera y se deduce $Q$ mediante definiciones y álgebra.

**Ejemplo resuelto:** Demuestre que si $n$ es un entero impar, entonces $n^2$ es impar.
1. Por definición de impar, existe $k \in \mathbb{Z}$ tal que $n = 2k + 1$.
2. Elevamos al cuadrado: $n^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$.
3. Como $m = 2k^2 + 2k$ es un entero, $n^2 = 2m + 1$, luego $n^2$ es impar.

### 2. Demostración por Contrarrecíproca
Como $(P \implies Q) \equiv (\neg Q \implies \neg P)$, asumimos $\neg Q$ y deducimos $\neg P$. Es útil cuando negar la conclusión simplifica el álgebra.

**Ejemplo resuelto:** Demuestre que si $n^2$ es par, entonces $n$ es par.
1. Formulamos la contrarrecíproca: *"Si $n$ es impar, entonces $n^2$ es impar"*.
2. Como ya probamos esa afirmación en el método directo, el teorema original queda demostrado automáticamente.

### 3. Demostración por Contradicción (Reducción al Absurdo)
Asumimos $P \land \neg Q$ y derivamos una imposibilidad lógica (como $1 = 0$ o que un número sea par e impar a la vez).

**Ejemplo resuelto:** Demuestre que $\sqrt{2}$ es irracional.
1. Supongamos por contradicción que $\sqrt{2} = \frac{a}{b}$ es racional, con $a, b \in \mathbb{Z}$ ($b \neq 0$) y fracción irreducible ($\gcd(a, b) = 1$).
2. Elevando al cuadrado: $2 = \frac{a^2}{b^2} \implies a^2 = 2b^2$.
3. Luego $a^2$ es par, y por el ejemplo anterior $a$ debe ser par: $a = 2k$.
4. Sustituimos: $(2k)^2 = 2b^2 \implies 4k^2 = 2b^2 \implies b^2 = 2k^2$, por lo que $b$ también es par.
5. Si $a$ y $b$ son ambos pares, comparten factor $2$, contradiciendo que la fracción era irreducible. Por tanto, $\sqrt{2}$ es irracional.

> **Error común:** En una demostración por contrarrecíproca se parte de $\neg Q$ para llegar a $\neg P$; en cambio, en reducción al absurdo se parten juntas $P$ y $\neg Q$ para llegar a cualquier contradicción.

---

## Mini-glosario

- **Modus Ponens:** Regla que permite concluir $q$ a partir de $p \implies q$ y $p$.
- **Modus Tollens:** Regla que permite concluir $\neg p$ a partir de $p \implies q$ y $\neg q$.
- **Silogismo disyuntivo:** Regla que concluye $q$ cuando se sabe que $p \lor q$ es verdadera y $p$ es falsa.
- **Demostración por contradicción:** Prueba que asume la negación de la tesis para derivar un absurdo lógico.
- **Contrarrecíproca:** Proposición $\neg q \implies \neg p$, lógicamente equivalente a $p \implies q$.

> **Siguiente paso:** En la [Clase 01C: Teoría de Conjuntos y Cardinalidad](/cursos/matematicas-i/matematicas-i-clase-01c-conjuntos-y-cardinalidad) aplicaremos las leyes lógicas al álgebra de conjuntos y al conteo con diagramas de Venn.
