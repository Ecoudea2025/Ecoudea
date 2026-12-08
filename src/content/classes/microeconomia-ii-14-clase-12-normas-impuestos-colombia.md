---
title: "Clase 12: Normas, Impuestos Pigouvianos y Casos Colombia"
course: "microeconomia-ii"
order: 14
classType: "clase"
description: "Comparación de bienestar entre comando y control, impuestos pigouvianos, cap and trade, responsabilidad social y regulación ambiental en Colombia."
math: true
unit: "Unidad 3: Externalidades"
bloom: [entender, aplicar, evaluar]
conceptos: ["Impuesto pigouviano", "Comando y control", "Cap and trade"]
---

## Instrumentos de política ambiental: visión comparada

> **Conexión previa:** En la [Clase 11](/cursos/microeconomia-ii/microeconomia-ii-13-clase-11-externalidades-coase "Recorderis: Clase 11: Externalidades, Óptimo Social y Teorema de Coase") vimos que cuando los costos de transacción son altos, la negociación coasiana fracasa y se requiere intervención regulatoria para llevar la economía desde `$Q_m$` hasta `$Q^*$`. Ahora comparamos los instrumentos disponibles para lograrlo.

Cuando el regulador busca corregir una externalidad negativa, dispone de dos grandes familias de herramientas:

1. **Comando y control (C&C o normas directas):** El Estado impone una prohibición, un límite cuantitativo máximo de producción o emisión `$(Q \le Q^*)$`, o exige una tecnología específica (filtros, catalizadores, restricciones vehiculares).
2. **Instrumentos económicos (basados en precios o mercados):** El Estado altera los incentivos monetarios mediante un **impuesto pigouviano** `$(t^* = CMgE(Q^*))$`, permisos negociables de emisión (*Cap and Trade*), depósitos reembolsables, pagos por servicios ambientales (PSA) o subsidios a la mitigación.

## Normas frente a impuestos: quién gana, quién pierde y qué pasa con el recaudo

Aunque tanto una cuota exacta `$Q = Q^*$` como un impuesto pigouviano `$t^* = CMgE(Q^*)$` logran reducir la producción al óptimo social `$Q^*$`, sus efectos distributivos y fiscales son profundamente distintos:

| Actor / Dimensión | Mercado libre `$(Q_m)$` | Norma directa `$(Q \le Q^*)$` | Impuesto Pigouviano `$(t^*)$` |
| :--- | :--- | :--- | :--- |
| Cantidad producida | `$Q_m$` (excesiva) | `$Q^*$` (óptima) | `$Q^*$` (óptima) |
| Precio al consumidor | `$P_m$` (bajo) | `$P^*$` (alto) | `$P^*$` (alto) |
| Excedente del consumidor | Máximo | Cae por menor `$Q$` y mayor `$P$` | Cae igual que con la norma |
| Renta / beneficio empresa | Normal | Gana renta de escasez `$(P^* - CMgP)Q^*$` | Paga impuesto `$t^* Q^*$` al Estado |
| Recaudo del gobierno | Cero | Cero | `$t^* Q^*$` (para compensar o bajar otros tributos) |
| Ganancia ambiental neta | Cero | Positiva (como `$PIE$` eliminada) | Positiva (como `$PIE$` eliminada) |

> **Intuición económica:** Con una norma de cantidad máxima, el precio sube a `$P^*$` porque el producto se vuelve escaso, pero esa diferencia de precio queda en manos de las empresas reguladas como una renta extraordinaria. Con el impuesto pigouviano, el Estado captura exactamente esa renta `$(t^* \cdot Q^*)$` y puede destinarla a reparar el daño ambiental o a reducir impuestos distorsionantes (doble dividendo).

Además, cuando coexisten varias empresas con distintos costos de descontaminación, la norma uniforme (obligar a todas a reducir el mismo porcentaje) resulta costosa e ineficiente, mientras que el impuesto o el sistema *Cap and Trade* logra la misma meta ambiental al mínimo costo agregado porque cada firma reduce emisiones hasta que su costo marginal de abatimiento iguala el impuesto o el precio del permiso.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/normas-vs-impuestos-light.svg" alt="Dos paneles comparando norma uniforme frente a impuesto pigouviano con costos marginales de abatimiento heterogéneos." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/normas-vs-impuestos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Dos paneles comparando norma uniforme frente a impuesto pigouviano con costos marginales de abatimiento heterogéneos.</figcaption>
</figure>

## Casos aplicados en Colombia y Responsabilidad Social Empresarial

La regulación ambiental colombiana combina ambas familias de instrumentos con resultados concretos:

- **Impuesto nacional al carbono:** Grava el contenido de carbono de combustibles fósiles con una tarifa que ronda los `\$29.070 COP` por tonelada de `$\text{CO}_2\text{e}$`, buscando internalizar el costo social del cambio climático e incentivar la transición energética.
- **Tasas retributivas por vertimientos (DBO y SST):** Cobran por cada kilogramo de demanda bioquímica de oxígeno y sólidos suspendidos totales vertidos a fuentes hídricas, ajustándose según metas regionales de descontaminación.
- **Instrumentos de comando y control recientes:** El **Pico y Placa** en ciudades como Medellín restringe directamente la circulación por placa (medida C&C vulnerable a la compra de un segundo vehículo), mientras que la **Ley 2232 de 2022** prohíbe gradualmente los plásticos de un solo uso y la **Ley 2450 de 2025** regula la contaminación acústica y la gestión del ruido en entornos urbanos.

En paralelo al debate regulatorio surge la pregunta sobre la **Responsabilidad Social Empresarial (RSE)**. En 1970, Milton Friedman argumentó que la única responsabilidad social de la empresa es maximizar beneficios para sus accionistas dentro de las reglas legales. Frente a esta postura, el enfoque moderno de *stakeholders* (partes interesadas) demuestra que las empresas también interactúan con comunidades, trabajadores y ecosistemas mediante contratos incompletos; cuidar la reputación ambiental y social crea valor sostenible a largo plazo cuando las normas formales son insuficientes.

> **Error común:** Creer que un impuesto pigouviano elimina por completo la contaminación `$(Q = 0)$`. El objetivo económico no es contaminación cero (lo que implicaría cerrar toda actividad industrial), sino llevar la contaminación al punto donde el beneficio marginal social de producir una unidad más iguala exactamente su costo marginal social `$(BMg = CMgP + CMgE)$`.

> **Siguiente paso:** En la [Clase 13](/cursos/microeconomia-ii/microeconomia-ii-15-clase-13-simulador-tobon-vasco-mitigacion "Recorderis: Clase 13: Modelo Tobón-Vasco y Simulador de Externalidades") formalizaremos el modelo de Tobón y Vasco sobre tecnologías de mitigación barata frente a costosa y usaremos nuestro simulador interactivo para visualizar el salto en el costo marginal.

## Mini-glosario

**Externalidad:** Costo ambiental no incorporado en los precios privados que justifica el uso de impuestos o normas.

**Equilibrio:** Situación regulada donde la firma internaliza el daño marginal externo mediante el pago del impuesto `$t^*$`.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
