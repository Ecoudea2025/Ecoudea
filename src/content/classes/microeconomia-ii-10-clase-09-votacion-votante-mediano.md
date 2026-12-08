---
title: "Clase 09: Mecanismos de Votación y Votante Mediano"
course: "microeconomia-ii"
order: 10
classType: "clase"
description: "Preferencias unimodales, Teorema de Black, modelo de gasto público con corrupción y comparación entre Pluralidad, Borda, Approval y Runoff."
math: true
unit: "Unidad 2: Elección Social y Bienestar"
bloom: [entender, aplicar, analizar]
conceptos: ["Votante mediano", "Preferencias unimodales", "Approval voting"]
---

## Preferencias unimodales y el Teorema de Black

> **Conexión previa:** En la [Clase 08](/cursos/microeconomia-ii/microeconomia-ii-09-clase-08-eleccion-social-condorcet-arrow "Recorderis: Clase 08: Elección Social, Condorcet y Teorema de Arrow") vimos que sin restricciones en las preferencias aparece la paradoja de Condorcet. ¿Qué pasa si relajamos el axioma de Dominio Universal de Arrow y ordenamos las alternativas en una única dimensión ideológica o presupuestaria?

Cuando las alternativas se ubican en un espectro unidimensional (por ejemplo, nivel de gasto público `$g$` de izquierda a derecha), decimos que un votante tiene **preferencias unimodales** (*single-peaked*) si posee un único punto ideal `$g_i^*$` y su utilidad disminuye de manera continua a medida que la política se aleja de `$g_i^*$` en cualquiera de las dos direcciones.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/preferencias-unimodales-black-light.svg" alt="Preferencias unimodales y Teorema del Votante Mediano" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/preferencias-unimodales-black-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Preferencias unimodales y Teorema del Votante Mediano.</figcaption>
</figure>
El **Teorema de Black (1948)** demuestra que si el número de votantes es impar y todos tienen preferencias unimodales en una dimensión, entonces **desaparecen los ciclos de Condorcet** y el ganador único frente a cualquier otra propuesta por regla de mayoría es exactamente el punto ideal del **votante mediano `$g_m^*$`** (aquel que deja la mitad de los votantes a su izquierda y la mitad a su derecha).

> **Intuición económica:** Cualquier propuesta `$g' < g_m^*$` pierde contra `$g_m^*$` porque el votante mediano y todos los votantes a su derecha (más del `$50\%$`, respectivamente) prefieren `$g_m^*$`. De igual forma, cualquier propuesta `$g'' > g_m^*$` pierde contra `$g_m^*$` porque el votante mediano y toda la izquierda la rechazan. Por eso en elecciones bipartidistas las campañas tienden a converger hacia el centro político.

## Modelo formal de gasto público `$g$` y corrupción `$K$`

Consideremos una economía con `$N$` ciudadanos donde cada individuo `$i$` tiene ingreso `$y_i$` y paga un impuesto proporcional `$\tau$` sobre su ingreso para financiar un bien público `$g$` sujeto a una tasa de desvío o corrupción `$K \in [0, 1)$`. La restricción presupuestaria del Estado es:

$$
\begin{aligned}
g = (1 - K) \tau \sum_{i=1}^N y_i = (1 - K) \tau N \bar{y}
\end{aligned}
$$

Despejando la tasa impositiva requerida para financiar `$g$`, tenemos `$\tau(g) = \frac{g}{(1-K) N \bar{y}}$`. La utilidad del ciudadano `$i$` combina su consumo privado después de impuestos con el beneficio del bien público:

$$
\begin{aligned}
U_i(g) = (1 - \tau) y_i + \ln(g) = y_i - \frac{y_i}{(1-K) N \bar{y}} g + \ln(g)
\end{aligned}
$$

Derivamos respecto a `$g$` e igualamos a cero para hallar la política ideal `$g_i^*$` del individuo `$i$` (verificando que `$U_i''(g) = -1/g^2 < 0$`, luego sus preferencias son estrictamente cóncavas y unimodales):

$$
\begin{aligned}
\frac{dU_i}{dg} = -\frac{y_i}{(1-K) N \bar{y}} + \frac{1}{g} &= 0 \\
g_i^* &= \frac{(1-K) N \bar{y}}{y_i}
\end{aligned}
$$

Bajo regla de mayoría, el gasto público ganador es el del votante con ingreso mediano `$y_m$`: `$g_m^* = \frac{(1-K) N \bar{y}}{y_m}$`. Observa dos predicciones potentes: cuanto mayor es la desigualdad (como `$\bar{y} / y_m$` alto), mayor gasto redistributivo demanda el votante mediano; y cuanto mayor es la corrupción `$K$`, menor es el gasto público óptimo porque el impuesto se encarece por cada unidad efectiva de bien público.

## Comparación de mecanismos de votación reales

En elecciones con tres o más candidatos, distintos sistemas electorales arrojan ganadores opuestos a partir de las mismas boletas:

| Mecanismo | Regla de conteo | Ventaja principal | Debilidad frente a Arrow / estrategia |
| :--- | :--- | :--- | :--- |
| Pluralidad | Gana quien tenga más primeros lugares | Simple y rápida | Desperdicio de voto y efecto spoiler (viola `$IIA$`, respectivamente) |
| Segunda vuelta (Runoff) | Pasan los 2 más votados a ronda final | Asegura mayoría absoluta final | Puede eliminar a un ganador de Condorcet moderado |
| Conteo de Borda | Puntos decrecientes según posición | Valora el consenso general | Muy vulnerable a manipulación y candidatos clon |
| Votación por Aprobación | Cada votante marca todos los candidatos aceptables | Evita el voto útil y es sencilla | Depende del umbral subjetivo de aprobación |
| Ganador de Condorcet | Gana quien venza a todos en duelos por pares | Garantiza estabilidad mayoritaria | Puede no existir si hay ciclos (preferencias bimodales) |

> **Error común:** Suponer que las preferencias siempre son unimodales en la práctica. Si un electorado extremo prefiere "o educación totalmente gratuita o educación totalmente privada, pero odia el sistema mixto intermedio", su curva de utilidad tiene forma de U (bimodal), rompiendo el Teorema de Black y reabriendo la puerta a los ciclos de Condorcet.

> **Siguiente paso:** En la [Clase 10](/cursos/microeconomia-ii/microeconomia-ii-11-clase-10-funciones-bienestar-social "Recorderis: Clase 10: Funciones de Bienestar Social y Justicia") analizaremos cómo comparar el bienestar agregado entre distintas asignaciones utilizando las funciones sociales de bienestar (Benthamita, Rawlsiana, Bergson-Samuelson, Nozick y Varian).

## Mini-glosario

**Equilibrio:** Nivel de política pública `$(g_m^*)$` que derrota por mayoría a cualquier alternativa en una elección unidimensional.

**Utilidad:** Función cóncava de un solo pico que garantiza preferencias unimodales sobre el nivel de gasto público.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Center for Election Science. (2024). *Approval Voting*. https://electionscience.org/education/approval-voting
