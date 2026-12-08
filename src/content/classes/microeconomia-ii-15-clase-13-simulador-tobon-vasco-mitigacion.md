---
title: "Clase 13: Modelo Tobón-Vasco y Simulador de Externalidades"
course: "microeconomia-ii"
order: 15
classType: "clase"
description: "Formalización del modelo de tecnología de mitigación de Tobón y Vasco con salto en CMg y simulador interactivo de normas frente a impuestos."
math: true
interactive: true
unit: "Unidad 3: Externalidades"
bloom: [entender, aplicar, analizar]
conceptos: ["Mitigación", "Costo marginal", "Impuesto pigouviano"]
---

## Tecnología de mitigación discreta y salto en el costo marginal

> **Conexión previa:** En la [Clase 12](/cursos/microeconomia-ii/microeconomia-ii-14-clase-12-normas-impuestos-colombia "Recorderis: Clase 12: Normas, Impuestos Pigouvianos y Casos Colombia") comparamos normas e impuestos asumiendo una sola función de costo marginal continuo. Ahora damos un paso adelante con el modelo de Tobón y Vasco, donde la empresa puede elegir entre tecnologías de mitigación con distintos costos, generando un salto discontinuo en su costo marginal.

Supongamos que una empresa contaminante debe decidir cómo reducir sus emisiones o controlar su descarga. Dispone de dos opciones tecnológicas con costos cuadráticos en la cantidad controlada o producida `$q$`:

1. **Tecnología barata (o convencional de bajo costo inicial, `$D$`, respectivamente):** Tiene función de costo total `$C_D(q_D) = \alpha q_D^2$` con `$\alpha > 0$`. Su costo marginal es creciente y lineal: `$CMg_D(q_D) = 2\alpha q_D$`.
2. **Tecnología costosa (o de abatimiento avanzado, `$C$`, respectivamente):** Tiene función de costo total `$C_C(q_C) = \beta q_C^2$` con `$\beta > \alpha$`. Su costo marginal es más empinado: `$CMg_C(q_C) = 2\beta q_C$`.

Cuando la empresa utiliza primero la tecnología más barata `$D$` hasta alcanzar su límite técnico o umbral de capacidad `$\bar{q}$` y, a partir de ese umbral, se ve obligada a activar la tecnología más costosa `$C$`, la curva de costo marginal agregada presenta una **discontinuidad o salto vertical** exactamente en `$q = \bar{q}$`:

$$
\begin{aligned}
CMg(q) = \begin{cases} 2\alpha q, & 0 \le q \le \bar{q} \\ 2\beta q, & q > \bar{q} \end{cases}
\end{aligned}
$$

La magnitud del salto en el umbral `$\bar{q}$` es `$\Delta CMg = 2(\beta - \alpha)\bar{q}$`. Este salto tiene una implicación clave para el regulador: si el impuesto pigouviano `$t$` cae dentro del intervalo abierto `$(2\alpha \bar{q}, 2\beta \bar{q})$`, pequeñas variaciones en la tarifa del impuesto no modifican el nivel de actividad en el umbral `$\bar{q}$`, a diferencia de lo que ocurre en curvas suaves.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/tobon-vasco-mitigacion-light.svg" alt="Modelo Tobón-Vasco de mitigación ambiental mostrando umbral de tasa y salto discreto hacia tecnología limpia." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/tobon-vasco-mitigacion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Modelo Tobón-Vasco de mitigación ambiental mostrando umbral de tasa y salto discreto hacia tecnología limpia.</figcaption>
</figure>

## Simulador interactivo: normas, impuestos y mitigación

> **Espacio para gráfica 1:** Utiliza el simulador interactivo para modificar el intercepto de demanda `$(BMg)$`, el costo marginal privado, el daño externo `$d$` y los parámetros tecnológicos `$\alpha$` y `$\beta$` de Tobón y Vasco. Observa en la tabla cómo cambian simultáneamente la `$PIE$`, el recaudo fiscal y el salto de costo marginal.

<micro2-sim model="externalidades-tobon-vasco"></micro2-sim>

## Comparación numérica paso a paso desde el simulador

Tomemos los valores iniciales del simulador: `$BMg(Q) = 100 - Q$`, `$CMgP = 20$`, `$d = 15$`, `$\alpha = 0.4$` y `$\beta = 0.8$`.

1. **Sin intervención estatal:** El mercado iguala `$100 - Q = 20$`, produciendo `$Q_m = 80$` a un precio `$P_m = 20$`. Como el daño externo es `$15$` por unidad, el costo social verdadero es `$35$`, generando una pérdida irrecuperable de `$\frac{1}{2}(80 - 65)(15) = 112.5$`.
2. **Con impuesto pigouviano `$t^* = 15$`:** El nuevo costo marginal efectivo para la firma es `$20 + 15 = 35$`. La firma reduce la producción al óptimo social `$Q^* = 65$`, el precio al consumidor sube a `$35$` y el Estado recauda `$15 \times 65 = 975$`.
3. **Con norma de comando y control `$(Q \le 65)$`:** Se alcanza también `$Q^* = 65$` y `$P^* = 35$`, eliminando la pérdida de `$112.5$`, pero el recaudo fiscal es cero y los `\$975$` quedan como renta extraordinaria en manos de la firma regulada.
4. **Salto tecnológico de mitigación:** Con umbral en `$\bar{q} = 42$` (el `$65\%$` de `$Q^*$`, respectivamente), el costo marginal salta de `$2(0.4)(42) = 33.6$` a `$2(0.8)(42) = 67.2$`, un salto de `$33.6$` unidades monetarias.

> **Error común:** Asumir que la curva de costo marginal de mitigación siempre es continua. En la práctica industrial, pasar de un filtro mecánico básico a una planta de tratamiento químico introduce saltos discretos que explican por qué ciertas empresas responden rápido a impuestos bajos y luego se vuelven insensibles hasta que la tasa supera el umbral `$\beta$`.

> **Siguiente paso:** En la [Práctica 03](/cursos/microeconomia-ii/microeconomia-ii-16-practica-03-externalidades "Recorderis: Práctica 03: Taller de Externalidades Ambientales") (Taller 3) resolveremos los problemas completos de la Guía de Estudio de Externalidades Ambientales aplicando tanto el análisis gráfico como el algebraico.

## Mini-glosario

**Externalidad:** Efecto externo cuyo control requiere tecnologías de mitigación con costos marginales crecientes y posibles saltos discretos.

**Equilibrio:** Nivel de producción o abatimiento donde el beneficio marginal iguala al costo marginal regulado.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
