---
title: "Clase 01A: Lógica Proposicional, Conectivos y Tablas de Verdad"
course: "matematicas-i"
order: 1
classType: "clase"
description: "Proposiciones, conectivos lógicos, tablas de verdad completas, tautologías, contradicciones, equivalencias de De Morgan y cuantificadores."
math: true
unit: "Unidad 1: Lógica, Conjuntos y Demostraciones"
conceptos: ["Proposición lógica", "Condicional", "Tautología", "Leyes de De Morgan", "Cuantificadores"]
---

## Motivación y Puente Conceptual

En economía y matemáticas, todo teorema es una afirmación cuya validez no puede depender de la intuición ambigua del lenguaje cotidiano. Para saber con certeza cuándo una hipótesis implica una conclusión —por ejemplo, *"si la función de demanda es estrictamente decreciente y la oferta es creciente, entonces el equilibrio es único"*— necesitamos una gramática exacta: la **lógica proposicional** (Grajales et al., 2015).

---

## Proposiciones y Conectivos Lógicos

Una **proposición** es un enunciado declarativo al que puede asignarse un único valor de verdad: verdadero ($V$) o falso ($F$), pero nunca ambos. Enunciados como *"¿qué hora es?"* o *"$x + 2 = 5$"* (sin especificar el valor de $x$) no son proposiciones.

Dadas dos proposiciones $p$ y $q$, construimos proposiciones compuestas mediante cinco conectivos fundamentales:

1. **Negación ($\neg p$):** invierte el valor de verdad de $p$.
2. **Conjunción ($p \land q$, *"y"*):** es verdadera únicamente cuando $p$ y $q$ son ambas verdaderas.
3. **Disyunción inclusiva ($p \lor q$, *"o"*):** es falsa únicamente cuando $p$ y $q$ son ambas falsas.
4. **Condicional ($p \implies q$, *"si $p$, entonces $q$"*):** solo es falsa cuando el antecedente $p$ es verdadero y el consecuente $q$ es falso.
5. **Bicondicional ($p \iff q$, *"$p$ si y solo si $q$"*):** es verdadera cuando $p$ y $q$ tienen el mismo valor de verdad.

> **Error común:** Pensar que en el condicional $p \implies q$, cuando $p$ es falso el condicional es falso. En lógica matemática, una premisa falsa nunca invalida la implicación: si $p$ es falso, $p \implies q$ se considera verdadera (*verdad por vacuidad*).

### Tabla de Verdad Fundamental (2 variables)

| $p$ | $q$ | $\neg p$ | $p \land q$ | $p \lor q$ | $p \implies q$ | $p \iff q$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $V$ | $V$ | $F$ | $V$ | $V$ | $V$ | $V$ |
| $V$ | $F$ | $F$ | $F$ | $V$ | $F$ | $F$ |
| $F$ | $V$ | $V$ | $F$ | $V$ | $V$ | $F$ |
| $F$ | $F$ | $V$ | $F$ | $F$ | $V$ | $V$ |

---

## Tautologías, Contradicciones y Tablas de 3 Variables

Una proposición compuesta es una **tautología** si es verdadera en todas las filas de su tabla de verdad, una **contradicción** si es falsa en todas, y una **contingencia** si combina valores $V$ y $F$.

### Ejemplo resuelto paso a paso: tabla completa de 8 filas

Verifique mediante una tabla de verdad de 8 filas si la proposición $(p \implies q) \land (q \implies r) \implies (p \implies r)$ (transitividad del condicional) es una tautología:

| $p$ | $q$ | $r$ | $p \implies q$ | $q \implies r$ | $(p \implies q) \land (q \implies r)$ | $p \implies r$ | Implicación final |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $V$ | $V$ | $V$ | $V$ | $V$ | $V$ | $V$ | **$V$** |
| $V$ | $V$ | $F$ | $V$ | $F$ | $F$ | $F$ | **$V$** |
| $V$ | $F$ | $V$ | $F$ | $V$ | $F$ | $V$ | **$V$** |
| $V$ | $F$ | $F$ | $F$ | $V$ | $F$ | $F$ | **$V$** |
| $F$ | $V$ | $V$ | $V$ | $V$ | $V$ | $V$ | **$V$** |
| $F$ | $V$ | $F$ | $V$ | $F$ | $F$ | $V$ | **$V$** |
| $F$ | $F$ | $V$ | $V$ | $V$ | $V$ | $V$ | **$V$** |
| $F$ | $F$ | $F$ | $V$ | $V$ | $V$ | $V$ | **$V$** |

Como la última columna es verdadera en las 8 combinaciones posibles, se trata de una **tautología** (base del silogismo hipotético).

---

## Equivalencias Lógicas, Leyes de De Morgan y Cuantificadores

Dos proposiciones son **lógicamente equivalentes** ($P \equiv Q$) cuando tienen idéntica tabla de verdad. Destacan:

$$
\begin{align*}
\neg(p \land q) &\equiv \neg p \lor \neg q \qquad \text{(Primera ley de De Morgan)} \\
\neg(p \lor q) &\equiv \neg p \land \neg q \qquad \text{(Segunda ley de De Morgan)} \\
(p \implies q) &\equiv (\neg q \implies \neg p) \qquad \text{(Contrarrecíproca)} \tag{M1-1A.1}
\end{align*}
$$

Para enunciados que dependen de una variable $x$ en un universo $U$, usamos el **cuantificador universal** ($\forall x$, *"para todo $x$"*) y el **cuantificador existencial** ($\exists x$, *"existe al menos un $x$"*). Su negación invierte el cuantificador y niega el predicado:

$$
\begin{align*}
\neg(\forall x,\, P(x)) \equiv \exists x,\, \neg P(x), \qquad \neg(\exists x,\, P(x)) \equiv \forall x,\, \neg P(x) \tag{M1-1A.2}
\end{align*}
$$

**Ejemplo resuelto:** Negar la afirmación *"Todos los bienes normales tienen demanda decreciente"* ($\forall x,\, N(x) \implies D(x)$).

1. Aplicamos la negación del cuantificador universal: $\exists x,\, \neg(N(x) \implies D(x))$.
2. Recordamos que $\neg(A \implies B) \equiv A \land \neg B$.
3. Resultado: $\exists x,\, (N(x) \land \neg D(x))$, es decir, *"Existe al menos un bien normal cuya demanda no es decreciente"* (un bien Giffen o un contraejemplo hipotético).

---

## Mini-glosario

- **Proposición lógica:** Enunciado declarativo que admite un único valor de verdad ($V$ o $F$).
- **Condicional:** Proposición $p \implies q$ que solo es falsa cuando $p$ es verdadera y $q$ es falsa.
- **Tautología:** Proposición compuesta que resulta verdadera para cualquier asignación de verdad de sus variables.
- **Leyes de De Morgan:** Equivalencias que muestran cómo se distribuye la negación sobre conjunciones y disyunciones.
- **Cuantificadores:** Símbolos $\forall$ y $\exists$ que indican si una propiedad vale para todo el universo o al menos para un elemento.

> **Siguiente paso:** En la [Clase 01B: Reglas de Inferencia y Métodos de Demostración](/cursos/matematicas-i/matematicas-i-clase-01b-inferencia-y-demostraciones) aprenderemos a encadenar premisas línea por línea y a construir demostraciones directas, por contradicción y contrarrecíprocas.
