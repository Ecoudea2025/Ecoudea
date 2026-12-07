---
title: "Clase 20: Controles de Precios, Cuotas e Incidencia de Impuestos"
course: "microeconomia-i"
order: 22
classType: "clase"
description: "Precios máximos y mínimos, cuotas de producción, invariancia legal de impuestos, traslación fiscal por elasticidades y triángulo de Harberger (PIE)."
math: true
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
conceptos: ["Controles de precios", "Incidencia fiscal", "Pérdida Irrecuperable de Eficiencia", "Elasticidad"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar, evaluar"
prerequisites: "microeconomia-i-clase-19"
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 19](/cursos/microeconomia-i/microeconomia-i-clase-19) demostramos que el equilibrio competitivo maximiza el excedente total $EC + EP$. Ahora cerramos el curso analizando qué ocurre cuando el Estado fija topes de precios, cuotas o impuestos indirectos.

El análisis microeconómico permite cuantificar con precisión quién soporta realmente la carga de un impuesto (consumidores o productores) y cuál es la **Pérdida Irrecuperable de Eficiencia ($PIE$)** asociada a cada intervención (Pindyck & Rubinfeld, 2013; Varian, 2014).

## Definición de Variables y Supuestos

- $P_{\max} < P^*$ y $P_{\min} > P^*$: precio máximo y precio mínimo vinculantes.
- $t > 0$ y $\tau \in (0, 1)$: impuesto específico por unidad y tasa *ad valorem*.
- $P_D, P_O$: precios pagado por el comprador y recibido neto por el vendedor ($P_D - P_O = t$).
- $PIE$: triángulo de Harberger, pérdida neta de excedente no capturada por ningún agente.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Controles de Precios y Cuotas de Producción

| Regulación | Condición vinculante | Desequilibrio resultante | Cantidad transada |
| :--- | :--- | :--- | :--- |
| **Precio máximo** | $P_{\max} < P^*$ | Escasez ($Q_d - Q_s > 0$) | $Q_s(P_{\max})$ (lado corto) |
| **Precio mínimo** | $P_{\min} > P^*$ | Excedente / desempleo ($Q_s - Q_d > 0$) | $Q_d(P_{\min})$ (lado corto) |
| **Cuota de producción** | $\bar{Q} < Q^*$ | Precio sube a $P_D(\bar{Q})$ | $\bar{Q}$ |

En los tres casos, se pierden las transacciones mutuamente beneficiosas entre la cantidad transada y $Q^*$, generando un triángulo de $PIE$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/controles-precios-y-cuotas-light.svg" alt="Panel doble comparando precio máximo (escasez y PIE) a la izquierda y precio mínimo (excedente y PIE) a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/controles-precios-y-cuotas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: escasez, excedente y pérdida irrecuperable de eficiencia bajo controles de precios.</figcaption>
</figure>

#### Ejemplo resuelto 1: Escasez y $PIE$ bajo precio máximo

Con demanda $P = 11 - Q$ y oferta $P = 1 + Q$ (equilibrio $Q^* = 5, P^* = 6$), se fija $P_{\max} = 4$.
1. **Cantidades:** $Q_s = 4 - 1 = 3$ y $Q_d = 11 - 4 = 7$. Escasez de $7 - 3 = 4$ unidades.
2. **Altura de demanda en $Q = 3$:** $P_D(3) = 11 - 3 = 8$.
3. **Pérdida Irrecuperable de Eficiencia:** $PIE = \frac{1}{2}(8 - 4)(5 - 3) = 4$.

### Paso 2: Incidencia Fiscal, Invariancia Legal y Traslación

Un impuesto específico $t$ abre una cuña $P_D - P_O = t$ con $Q^d(P_D) = Q^s(P_O) = Q_t$ (en impuesto *ad valorem*, $P_D = (1+\tau)P_O$). Por **invariancia legal**, la distribución económica de la carga ($P_D - P^*$ vs. $P^* - P_O$) es idéntica sin importar si la ley cobra el impuesto al comprador o al vendedor (Varian, 2014). En términos de elasticidades:

$$
\frac{dP_D}{dt} = \frac{e_{S,P}}{e_{S,P} - e_{D,P}}, \qquad \frac{dP_O}{dt} = \frac{e_{D,P}}{e_{S,P} - e_{D,P}} \tag{MIC1-20.1}
$$

> **Intuición económica:** La carga tributaria recae en mayor proporción sobre el lado del mercado más **inelástico** (con menos sustitutos o menor flexibilidad para reducir su actividad), mientras el lado más elástico traslada el impuesto.

### Paso 3: Triángulo de Harberger ($PIE$) y Largo Plazo

La recaudación fiscal es $T = t \cdot Q_t$ y la pérdida de eficiencia es $PIE = \frac{1}{2} t(Q^* - Q_t)$, la cual crece con el **cuadrado de la tasa ($t^2$)** y con las elasticidades de oferta y demanda (Nicholson & Snyder, 2018). En una industria de costos constantes a largo plazo ($e_{S,P} \to \infty$), el impuesto se traslada $100\%$ al consumidor ($dP_D/dt = 1$).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/incidencia-impuestos-pie-light.svg" alt="Equilibrio con impuesto específico t=4 mostrando carga del consumidor (9), carga del productor (3) y triángulo de Harberger PIE=4." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/incidencia-impuestos-pie-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: incidencia económica del impuesto, recaudación y triángulo de Harberger (PIE).</figcaption>
</figure>

#### Ejemplo resuelto 2: Incidencia fiscal paso a paso

Sean $D: P_D = 12 - 1.5Q$ y $S: P_O = 2 + 0.5Q$, con un impuesto específico $t = 4$.
1. **Sin impuesto:** $12 - 1.5Q = 2 + 0.5Q \implies 2Q = 10 \implies Q^* = 5,\; P^* = 4.5$.
2. **Con impuesto ($P_D - P_O = 4$):** $(12 - 1.5Q) - (2 + 0.5Q) = 4 \implies 10 - 2Q = 4 \implies Q_t = 3$.
3. **Precios, recaudación e incidencia:** $P_D = 12 - 1.5(3) = 7.5$ y $P_O = 2 + 0.5(3) = 3.5$.
   - Recaudación: $T = 4 \times 3 = 12$ (carga consumidor: $(7.5 - 4.5)\times 3 = 9$; carga productor: $(4.5 - 3.5)\times 3 = 3$).
   - Pérdida de eficiencia: $PIE = \frac{1}{2}(4)(5 - 3) = 4$.

> **Intuición económica:** Como la pérdida irrecuperable crece cuadráticamente con el impuesto ($t^2$), duplicar la alícuota de un impuesto cuadruplica la destrucción de eficiencia económica; por ello la imposición óptima prefiere bases amplias con tasas bajas.

> **Error común:** Pensar que gravar legalmente a las empresas protege a los consumidores. Si la demanda es muy inelástica (combustibles o medicamentos esenciales) y la oferta es elástica, los vendedores trasladarán casi todo el impuesto al precio final.

> **Advertencia metodológica:** En mercados con controles de precios, recuerda que la cantidad efectivamente intercambiada la determina siempre el **lado corto** del mercado ($\min\{Q_d, Q_s\}$), nunca el lado largo.

## Exploración Interactiva en Vivo

Laboratorio interactivo: ajusta la cuña fiscal $t$ y las pendientes de oferta y demanda para observar en tiempo real la traslación de precios, la recaudación y el triángulo de $PIE$ (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=equilibrio-impuestos)):

<eco-lab model="equilibrio-impuestos" layout="3"></eco-lab>

## Mini-glosario

- **Incidencia fiscal:** Distribución efectiva de la carga de un impuesto entre compradores y vendedores según sus elasticidades relativas.
- **Pérdida Irrecuperable de Eficiencia (PIE):** Reducción neta del excedente total no capturada por ningún agente.
- **Equilibrio:** Punto competitivo de referencia sin intervención donde $PIE = 0$.
- **Elasticidad:** Medida porcentual que determina qué lado del mercado absorbe la mayor parte de un impuesto.

> **Siguiente paso:** Cierra el curso aplicando todo lo aprendido en la [Práctica 03: Competencia Perfecta, Equilibrio Parcial e Intervención](/cursos/microeconomia-i/microeconomia-i-practica-03).
