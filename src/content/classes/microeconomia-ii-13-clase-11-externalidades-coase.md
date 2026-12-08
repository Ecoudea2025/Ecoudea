---
title: "Clase 11: Externalidades, Óptimo Social y Teorema de Coase"
course: "microeconomia-ii"
order: 13
classType: "clase"
description: "Brecha entre costo marginal privado y social, derivación del óptimo social frente al equilibrio de mercado y Teorema de Coase."
math: true
interactive: true
unit: "Unidad 3: Externalidades"
bloom: [entender, aplicar, analizar]
conceptos: ["Externalidad", "Costo marginal social", "Teorema de Coase"]
---

## Qué es una externalidad y por qué rompe la mano invisible

> **Conexión previa:** En la [Clase 01](/cursos/microeconomia-ii/microeconomia-ii-01-clase-01-mano-invisible-supuestos "Recorderis: Clase 01: La Mano Invisible, Supuestos e Instituciones") vimos que el Primer Teorema del Bienestar requiere ausencia de externalidades. En esta Unidad 3 levantamos ese supuesto y examinamos qué sucede cuando las decisiones privadas imponen costos o beneficios directos a terceros sin compensación monetaria.

Una **externalidad** ocurre cuando la actividad de producción o consumo de un agente afecta directamente la función de utilidad o de producción de otro agente, sin que ese efecto se refleje en el sistema de precios (Nicholson y Snyder, 2015). Si una acería vierte residuos químicos en un río, aumenta los costos de una piscifactoría río abajo: como el uso del río limpio no tiene precio de mercado, la acería trata el daño ambiental como si costara cero.

Esto genera una divergencia entre dos costos marginales fundamentales:

- **Costo Marginal Privado `$(CMgP)$`:** El costo que paga directamente la empresa productora por producir una unidad adicional (insumos, mano de obra, energía).
- **Costo Marginal Externo (como `$CMgE$` o `$d$`, respectivamente):** El daño marginal adicional impuesto sobre terceros por cada unidad producida.
- **Costo Marginal Social `$(CMgS)$`:** La suma del costo privado más el daño externo: `$CMgS(Q) = CMgP(Q) + CMgE(Q)$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/externalidad-cmgp-cmgs-pie-light.svg" alt="Externalidad negativa, brecha CMgP vs CMgS y PIE" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/externalidad-cmgp-cmgs-pie-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Externalidad negativa, brecha CMgP vs CMgS y PIE.</figcaption>
</figure>
## Deducción paso a paso: equilibrio privado frente a óptimo social

Consideremos una industria competitiva con demanda inversa dada por el Beneficio Marginal `$BMg(Q) = 100 - Q$`, costo total privado `$CT_P(Q) = 25Q$` (luego `$CMgP = 25$`, respectivamente) y daño ambiental total `$D(Q) = 20Q$` (luego `$CMgE = 20$`, respectivamente).

1. **Equilibrio descentralizado de mercado `$(Q_m)$`:**
   Las empresas ignoran el daño externo e igualan el precio (beneficio marginal del consumidor) a su costo marginal privado:

   $$
   \begin{aligned}
   BMg(Q_m) = CMgP(Q_m) &\implies 100 - Q_m = 25 \\
   Q_m &= 75, \qquad P_m = 25
   \end{aligned}
   $$

2. **Óptimo social `$(Q^*)$`:**
   El planificador social maximiza el excedente neto total `$W(Q) = \int_0^Q BMg(q)\,dq - CT_P(Q) - D(Q)$`. Derivando respecto a `$Q$`:

   $$
   \begin{aligned}
   \frac{dW}{dQ} = BMg(Q^*) - CMgP(Q^*) - CMgE(Q^*) &= 0 \\
   100 - Q^* = 25 + 20 = 45 &\implies Q^* = 55, \qquad P^* = 45
   \end{aligned}
   $$

3. **Pérdida Irrecuperable de Eficiencia `$(PIE)$`:**
   Entre `$Q^* = 55$` y `$Q_m = 75$`, cada unidad producida le cuesta a la sociedad `$45$` pero los consumidores la valoran por debajo de `$45$`. El triángulo de pérdida social es:

   $$
   \begin{aligned}
   PIE = \frac{1}{2} (Q_m - Q^*) \cdot CMgE = \frac{1}{2} (75 - 55)(20) = 200
   \end{aligned}
   $$

> **Espacio para gráfica 1:** Explora en el laboratorio interactivo cómo crece la pérdida irrecuperable `$PIE$` al aumentar el daño marginal externo `$d$` y cómo el impuesto pigouviano corrige exactamente la brecha.

<eco-lab model="micro2-externalidades" layout="3"></eco-lab>

## El Teorema de Coase: negociación privada sin Estado

En 1960, Ronald Coase propuso una solución revolucionaria frente a la intervención estatal directa: si el problema es que el río o el aire limpio carecen de dueño, basta con **definir y asignar claramente los derechos de propiedad** (Coase, 1960).

El **Teorema de Coase** establece que, si los derechos de propiedad están bien definidos y los **costos de transacción son cero**, las partes involucradas negociarán voluntariamente y alcanzarán el **óptimo social `$Q^*$`** independientemente de quién reciba el derecho inicial.

Para entenderlo con claridad, considera dos escenarios en el problema del fumador y el no fumador (o la acería y la piscifactoría):

1. **El derecho lo tiene el afectado (derecho al aire limpio):** La acería parte de `$Q = 0$` y debe pagarle a la piscifactoría al menos `$20$` por cada unidad para que tolere la contaminación. Como en `$Q < 55$` la ganancia marginal de la acería supera los `$20$`, la acería le ofrece pagos compensatorios hasta llegar exactamente a `$Q^* = 55$`.
2. **El derecho lo tiene el contaminador (derecho a contaminar):** La acería parte de `$Q_m = 75$`. En el tramo entre `$55$` y `$75$`, el beneficio neto privado de la acería por cada unidad es menor que los `$20$` de daño que sufre la piscifactoría. Por ello, la piscifactoría le paga a la acería para que reduzca su producción desde `$75$` hasta `$Q^* = 55$`.

> **Intuición económica:** La asignación inicial del derecho de propiedad no altera la cantidad eficiente final `$(Q^* = 55)$`, pero sí cambia radicalmente la **distribución del ingreso** entre las partes, pues determina quién le paga a quién.

> **Advertencia metodológica:** El Teorema de Coase falla en la realidad cuando hay **costos de transacción altos**, información asimétrica sobre los daños reales o miles de afectados dispersos (como ocurre con las emisiones urbanas de vehículos o gases de efecto invernadero), donde negociar contrato por contrato es inviable.

> **Siguiente paso:** En la [Clase 12](/cursos/microeconomia-ii/microeconomia-ii-14-clase-12-normas-impuestos-colombia "Recorderis: Clase 12: Normas, Impuestos Pigouvianos y Casos Colombia") estudiaremos las soluciones públicas cuando Coase no es viable: normas de comando y control, impuestos pigouvianos, permisos negociables y la regulación ambiental aplicada en Colombia.

## Mini-glosario

**Externalidad:** Efecto no compensado en el mercado de la acción de un agente sobre el bienestar o costo de otro.

**Equilibrio:** Nivel de producción privado `$(Q_m)$` que difiere del óptimo social `$(Q^*)$` cuando existen externalidades sin internalizar.

## Referencias

Coase, R. H. (1960). The Problem of Social Cost. *Journal of Law and Economics*, 3, 1–44.

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.
