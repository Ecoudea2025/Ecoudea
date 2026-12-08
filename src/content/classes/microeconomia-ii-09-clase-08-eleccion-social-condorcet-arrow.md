---
title: "Clase 08: Elección Social, Condorcet y Teorema de Arrow"
course: "microeconomia-ii"
order: 9
classType: "clase"
description: "Agregación de preferencias colectivas, paradoja del voto de Condorcet y los cinco axiomas del Teorema de Imposibilidad de Arrow."
math: true
unit: "Unidad 2: Elección Social y Bienestar"
bloom: [entender, analizar]
conceptos: ["Paradoja de Condorcet", "Teorema de Arrow", "Regla de mayoría"]
---

## El problema de agregar preferencias individuales

> **Conexión previa:** En la Unidad 1 demostramos que el Segundo Teorema del Bienestar requiere elegir qué punto de la curva de contrato prefiere la sociedad y redistribuir dotaciones en consecuencia. Pero, ¿cómo decide una sociedad democrática qué asignación prefiere sin caer en contradicciones lógicas?

En el siglo XVIII, el marqués de Condorcet descubrió que incluso cuando cada ciudadano tiene preferencias perfectamente racionales (completas y transitivas), la votación por regla de mayoría simple puede producir **ciclos colectivos intransitivos**. Considera tres votantes `$(1, 2, 3)$` que eligen entre tres políticas `$(A, B, C)$`:

| Posición | Votante 1 | Votante 2 | Votante 3 |
| :--- | :--- | :--- | :--- |
| Primera opción | `$A$` | `$B$` | `$C$` |
| Segunda opción | `$B$` | `$C$` | `$A$` |
| Tercera opción | `$C$` | `$A$` | `$B$` |

Si comparamos por pares mediante mayoría simple:
- `$A$` frente a `$B$`: votan por `$A$` los votantes `$1$` y `$3$` (como `$2$` contra `$1$`, respectivamente), luego `$A \succ_{\text{soc}} B$`.
- `$B$` frente a `$C$`: votan por `$B$` los votantes `$1$` y `$2$` (como `$2$` contra `$1$`, respectivamente), luego `$B \succ_{\text{soc}} C$`.
- `$C$` frente a `$A$`: votan por `$C$` los votantes `$2$` y `$3$` (como `$2$` contra `$1$`, respectivamente), luego `$C \succ_{\text{soc}} A$`.

El resultado colectivo es el ciclo `$A \succ_{\text{soc}} B \succ_{\text{soc}} C \succ_{\text{soc}} A$`. Esta **paradoja de Condorcet** revela un peligro enorme: quien controla el orden de la agenda (qué par se vota primero y quién enfrenta al ganador después) puede manipular el resultado final aunque las preferencias de los votantes no cambien en absoluto.

> **Intuición económica:** La transitividad individual no garantiza transitividad colectiva. Cuando hay tres o más opciones y las preferencias están polarizadas en distintas direcciones, la mayoría simple pierde la brújula y depende del procedimiento de votación.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/condorcet-ciclo-arrow-light.svg" alt="Ciclo mayoritario de Condorcet entre tres alternativas (A vence a B, B a C y C a A)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/condorcet-ciclo-arrow-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Ciclo mayoritario de Condorcet entre tres alternativas (A vence a B, B a C y C a A).</figcaption>
</figure>

## Los cinco axiomas y el Teorema de Imposibilidad de Arrow

En 1950, Kenneth Arrow generalizó este hallazgo preguntándose si existe *alguna* regla de elección social (no solo la mayoría simple) capaz de transformar cualquier perfil de preferencias individuales racionales en un ordenamiento social completo y transitivo cumpliendo cinco condiciones éticas y lógicas mínimas (Arrow, 1950):

1. **Dominio universal `$(U)$`:** La regla debe funcionar para cualquier combinación posible de preferencias individuales racionales, sin prohibir opiniones de antemano.
2. **Racionalidad colectiva `$(R)$`:** El ordenamiento social resultante debe ser completo y transitivo para evitar ciclos como el de Condorcet.
3. **Principio de Pareto débil `$(P)$`:** Si todos los individuos prefieren estrictamente `$x$` a `$y$`, la sociedad debe preferir `$x$` a `$y$`.
4. **Independencia de las alternativas irrelevantes `$(IIA)$`:** La elección social entre `$x$` e `$y$` debe depender únicamente de cómo ordena cada individuo `$x$` frente a `$y$`, sin verse alterada si cambia la posición de una tercera alternativa `$z$`.
5. **No dictadura `$(D)$`:** No existe un individuo cuyas preferencias estrictas determinen automáticamente el orden social sin importar lo que opinen los demás.

El **Teorema de Imposibilidad de Arrow** demuestra que, con al menos tres alternativas y dos o más votantes, **no existe ninguna regla de elección social que satisfaga simultáneamente estos cinco axiomas**. Toda regla democrática no dictatorial que garantice transitividad y respeto paretiano debe violar inevitablemente el dominio universal o la independencia de alternativas irrelevantes.

> **Advertencia metodológica:** El Teorema de Arrow no afirma que la democracia sea imposible, sino que **ningún sistema electoral es perfecto**. Cada método de votación que usamos en la vida real sacrifica uno de los axiomas de Arrow para funcionar.

## Ejemplo práctico: por qué falla la Independencia `$(IIA)$`

Supongamos que un jurado de cinco economistas vota con la regla de Borda (3 puntos al primero, 2 al segundo, 1 al tercero) entre dos proyectos `$A$` y `$B$` y un tercer proyecto `$C$`. Tres votantes ordenan `$A \succ B \succ C$` y dos ordenan `$B \succ C \succ A$`. Sumando puntos: `$A$` obtiene `$3(3) + 2(1) = 11$`, `$B$` obtiene `$3(2) + 2(3) = 12$` y `$C$` obtiene `$3(1) + 2(2) = 7$`. Gana `$B$` sobre `$A$` `$(12 > 11)$`.

Ahora imagina que los dos últimos votantes cambian únicamente su opinión sobre `$C$` (pasando a `$B \succ A \succ C$`, respectivamente), sin cambiar nada en su comparación entre `$B$` y `$A$` (como `$B$` sigue encima de `$A$`, respectivamente). Los nuevos puntos son: `$A = 3(3) + 2(2) = 13$` y `$B = 3(2) + 2(3) = 12$`. Ahora gana `$A$` sobre `$B$`. El cambio de una alternativa irrelevante invirtió el ganador entre `$A$` y `$B$`, violando `$IIA$`.

> **Siguiente paso:** En la [Clase 09](/cursos/microeconomia-ii/microeconomia-ii-10-clase-09-votacion-votante-mediano "Recorderis: Clase 09: Mecanismos de Votación y Votante Mediano") estudiaremos cómo escapar del Teorema de Arrow restringiendo el dominio a **preferencias unimodales** (Teorema de Black) y compararemos los sistemas electorales reales: pluralidad, Condorcet, Borda, votación por aprobación y segunda vuelta.

## Mini-glosario

**Equilibrio:** Resultado electoral estable que no puede ser derrotado por ninguna otra alternativa bajo la regla de votación vigente.

**Regla de mayoría:** Mecanismo de decisión binaria donde triunfa la alternativa que recibe más de la mitad de los votos válidos.

## Referencias

Arrow, K. J. (1950). A Difficulty in the Concept of Social Welfare. *Journal of Political Economy*, 58(4), 328–346.

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.
