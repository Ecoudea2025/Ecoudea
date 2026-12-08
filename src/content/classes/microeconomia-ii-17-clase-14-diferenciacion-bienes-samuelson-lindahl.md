---
title: "Clase 14: Diferenciación Conceptual II (Bienes y Samuelson)"
course: "microeconomia-ii"
order: 17
classType: "clase"
description: "Clasificación de bienes (públicos, comunes, club), diferencia entre suma horizontal y vertical de Samuelson, Lindahl, Tiebout y VCG."
math: true
unit: "Unidad 4: Bienes Públicos y Redes"
bloom: [entender, aplicar, analizar]
conceptos: ["Bien público", "Regla de Samuelson", "Polizón"]
---

## Tipología de bienes: por qué no todo fallo es un bien público puro

> **Conexión previa:** En la Unidad 3 levantamos el supuesto de ausencia de externalidades. En esta Unidad 4 levantamos el supuesto de bienes privados puros, aclarando primero la frontera entre cuatro categorías que se confunden con frecuencia en teoría y política pública.

Siguiendo a Laffont y Nicholson, los bienes se clasifican según dos criterios independientes (Nicholson y Snyder, 2015):
1. **Rivalidad en el consumo:** El consumo de una unidad por un individuo impide que otro consuma esa misma unidad.
2. **Exclusión:** Es técnica y económicamente factible impedir el acceso a quien no pague por el bien.

| Exclusión / Rivalidad | Rival en el consumo | No rival en el consumo |
| :--- | :--- | :--- |
| **Excluible** | **Bien privado puro** (pan, calzado) | **Bien club** (autopista de peaje, plataforma streaming) |
| **No excluible** | **Recurso común** (pesquería, acuífero, bosque abierto) | **Bien público puro** (alumbrado, defensa nacional, aire limpio) |

Además de estos dos ejes, la literatura distingue tres conceptos complementarios clave:
- **No divisibilidad:** Imposibilidad de fraccionar el bien en unidades individuales para venderlas por separado.
- **Jurisdicción:** Alcance geográfico del beneficio (un parque de barrio es un bien público local; la estabilidad climática es un bien público global).
- **Bienes preferentes o meritorios (Musgrave, 1957):** Bienes que podrían ser privados (educación básica, vacunas), pero que la sociedad decide proveer o subsidiar públicamente porque generan externalidades positivas o corrigen miopía individual.

> **Error común:** Llamar "bien público" a un río con peces o a una carretera congestionada. Si el consumo es no excluible pero **rival** (lo que pesca un bote no lo pesca otro), es un **recurso común**, cuyo problema es la sobreexplotación (tragedia de los comunes), no la subprovisión del bien público puro.

## Diferencia matemática clave: suma horizontal frente a suma vertical

¿Cómo cambia la condición de eficiencia cuando pasamos de un bien privado `$X$` a un bien público puro `$Y$`?

1. **Bien privado `$(X)$`:** La oferta total se reparte entre los consumidores `$(X = x_1 + x_2)$`, y todos enfrentan el mismo precio `$P_x$`. Por ello, la demanda de mercado se obtiene mediante **suma horizontal de cantidades**, y la eficiencia exige igualar las `$RMS$` individuales al costo marginal relativo:
   `
   $$
   RMS_1 = RMS_2 = \frac{P_x}{P_y} = TMT_{x,y}
   $$
`
2. **Bien público puro `$(Y)$`:** Como es no rival, ambos consumen exactamente la **misma cantidad** `$(Y_1 = Y_2 = Y)$`. En cambio, cada agente puede valorar ese bien de forma distinta. Para hallar el beneficio marginal social de una unidad adicional de `$Y$`, debemos sumar verticalmente lo que cada individuo está dispuesto a pagar por esa misma unidad (Samuelson, 1954).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/samuelson-suma-vertical-light.svg" alt="Regla de Samuelson: suma vertical de RMS individuales" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/samuelson-suma-vertical-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Regla de Samuelson: suma vertical de RMS individuales.</figcaption>
</figure>
Formalmente, maximizamos `$U_1(x_1, Y)$` fijando `$U_2(x_2, Y) = \bar{U}_2$` sujeto a la frontera tecnológica lineal `$x_1 + x_2 + (P_y / P_x) Y = M_1 + M_2$` (con `$P_x = 1$` y costo marginal relativo `$CMg_Y / CMg_X = P_y / P_x$`, respectivamente):

$$
\begin{aligned}
\mathcal{L} = U_1(x_1, Y) + \lambda \left[ U_2(x_2, Y) - \bar{U}_2 \right] + \mu \left[ M_1 + M_2 - x_1 - x_2 - \frac{P_y}{P_x} Y \right]
\end{aligned}
$$

Al tomar las condiciones de primer orden respecto a `$x_1, x_2, Y$` y cancelar `$\lambda$` y `$\mu$`, obtenemos la célebre **Regla de Samuelson**:

$$
\begin{aligned}
RMS_{Y,X}^1 + RMS_{Y,X}^2 = \frac{P_y}{P_x} = TMT_{Y,X}
\end{aligned}
$$

## Equilibrio de Lindahl, problema del polizón, Tiebout y VCG

En la práctica, si el Estado pregunta a cada ciudadano su `$RMS$` para cobrarle un **precio personalizado de Lindahl** (como `$\phi_i = RMS_i \cdot P_x$`, tal que `$\sum \phi_i = P_y$`, respectivamente), aparece el **problema del polizón** (*free rider*): como el bien es no excluible, cada persona tiene incentivos a subdeclarar su valoración esperando que los demás financien el bien. Bajo contribuciones voluntarias (equilibrio de Nash), los agentes aportan demasiado poco y el bien público queda subprovisto respecto al óptimo de Samuelson.

Para resolver este problema de revelación existen tres mecanismos clásicos:
- **Hipótesis de Tiebout (1956):** En bienes públicos locales, los ciudadanos "votan con los pies" mudándose al municipio que ofrece la combinación de impuestos y servicios públicos más cercana a sus preferencias.
- **Mecanismo de Clarke-Groves (VCG):** Impone un impuesto pivote que cobra a cada individuo únicamente el daño marginal neto que su voto impone sobre el bienestar de los demás, haciendo que decir la verdad sea estrategia dominante.
- **Subasta de Vickrey:** Para bienes asignables, el ganador paga el segundo precio más alto, garantizando también revelación honesta de valoraciones.

> **Siguiente paso:** En la [Clase 15](/cursos/microeconomia-ii/microeconomia-ii-18-clase-15-simulador-bienes-publicos-cramer "Recorderis: Clase 15: Simulador Bienes Públicos (2 Agentes y 5 Clases)") llevaremos la Regla de Samuelson, el Equilibrio de Lindahl y el modelo de Eficiencia y Equidad de Tobón y Jaramillo directamente a nuestro simulador interactivo de 2 agentes y 5 clases sociales con matrices de Cramer en vivo.

## Mini-glosario

**Equilibrio:** Nivel de provisión pública donde la suma de las valoraciones marginales iguala al costo marginal, o bien equilibrio voluntario de Nash con subprovisión.

**Utilidad:** Función que depende del consumo privado individual `$X_i$` y del nivel compartido del bien público `$Y$`.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Samuelson, P. A. (1954). The Pure Theory of Public Expenditure. *Review of Economics and Statistics*, 36(4), 387–389.
