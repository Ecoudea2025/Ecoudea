---
title: "Clase 19: Equilibrio Parcial, Estática Comparativa y Telaraña"
course: "microeconomia-i"
order: 21
classType: "clase"
description: "Equilibrio en muy corto, corto y largo plazo, estática comparativa diferencial y en elasticidades, teorema de la telaraña y eficiencia."
math: true
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
conceptos: ["Equilibrio parcial", "Teorema de la telaraña", "Excedente total", "Estabilidad dinámica"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-18"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras construir la demanda agregada en la [Clase 09](/cursos/microeconomia-i/microeconomia-i-clase-09) y la oferta competitiva en la [Clase 18](/cursos/microeconomia-i/microeconomia-i-clase-18), ahora las igualamos para estudiar el **equilibrio parcial**, su respuesta ante choques, su dinámica temporal y su eficiencia social.

Entender tanto la estática comparativa como el ajuste dinámico con rezagos de producción explica por qué ciertos mercados agrícolas oscilan en ciclos de precios mientras otros convergen rápido al equilibrio (Marshall, 1890; Nicholson & Snyder, 2018).

## Definición de Variables y Supuestos

- $Q^d = D(P, a)$ y $Q^s = S(P)$: demanda (con parámetro exógeno $a$) y oferta competitiva.
- $P^*(a), Q^*(a)$: precio y cantidad de equilibrio parcial ($D(P^*, a) = S(P^*)$).
- $e_{S,P}, e_{D,P}, e_{Q,a}$: elasticidades de oferta, de demanda y respecto al parámetro $a$.
- $EC + EP$: bienestar total del mercado.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Estática Comparativa Diferencial y en Elasticidades

Diferenciando totalmente $D(P^*(a), a) = S(P^*(a))$ respecto a $a$ obtenemos la fórmula de estática comparativa (Nicholson & Snyder, 2018):

$$
\frac{dP^*}{da} = \frac{D_a}{S_P - D_P}, \qquad \frac{d\ln P^*}{d\ln a} = \frac{e_{Q,a}}{e_{S,P} - e_{D,P}} \tag{MIC1-19.1}
$$

Como $D_P < 0$ y $S_P > 0$, el denominador $S_P - D_P > 0$, asegurando que un choque positivo de demanda ($D_a > 0$) eleva $P^*$.

> **Intuición económica:** Cuanto más inelásticas sean tanto la oferta ($e_{S,P}$ pequeño) como la demanda ($|e_{D,P}|$ pequeño), mayor será el salto en el precio de equilibrio ante una misma perturbación exógena.

### Paso 2: Dinámica del Equilibrio y Teorema de la Telaraña

Cuando la producción tarda un periodo en madurar (agricultura), la oferta responde al precio rezagado $Q_t^s = c + dP_{t-1}$ ($d > 0$) y la demanda al precio actual $Q_t^d = a - bP_t$ ($b > 0$). Igualando $Q_t^d = Q_t^s$:

$$
P_t = \frac{a - c}{b} - \frac{d}{b}P_{t-1} \tag{MIC1-19.2}
$$

| Relación de pendientes | Comportamiento dinámico | Estabilidad del equilibrio |
| :--- | :--- | :--- |
| **$d < b$** (oferta más empinada en $(Q, P)$) | Oscilaciones amortiguadas | **Convergente** hacia $P^*$ |
| **$d = b$** (pendientes iguales en magnitud) | Oscilación perpetua entre dos precios | Neutral (ciclo límite) |
| **$d > b$** (oferta más plana en $(Q, P)$) | Fluctuaciones amplificadas | **Divergente (explosiva)** |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/equilibrio-parcial-y-telarana-light.svg" alt="Panel doble: excedentes EC y EP en el equilibrio competitivo a la izquierda y telaraña convergente a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/equilibrio-parcial-y-telarana-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: bienestar social en equilibrio competitivo (izquierda) y ajuste dinámico de telaraña (derecha).</figcaption>
</figure>

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/telarana-convergente-vs-divergente-light.svg" alt="Comparación directa entre telaraña convergente cuando |D'| < S' y telaraña divergente cuando |D'| > S'." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/telarana-convergente-vs-divergente-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: criterio de estabilidad dinámica en el teorema de la telaraña.</figcaption>
</figure>

#### Ejemplo resuelto 1: Trayectoria numérica en la telaraña

Sean $Q_t^d = 12 - P_t$ ($b = 1$) y $Q_t^s = -2 + 0.5 P_{t-1}$ ($d = 0.5$), con precio inicial $P_0 = 6$.
1. **Equilibrio estacionario:** $12 - P^* = -2 + 0.5P^* \implies 1.5P^* = 14 \implies P^* = 9.33$.
2. **Estabilidad:** como $d = 0.5 < 1 = b$, la telaraña es **convergente**.
3. **Iteraciones:** en $t=1$, $Q_1^s = -2 + 0.5(6) = 1 \implies P_1 = 12 - 1 = 11$; en $t=2$, $Q_2^s = -2 + 0.5(11) = 3.5 \implies P_2 = 12 - 3.5 = 8.5$ (acercándose a $9.33$).

### Paso 3: Eficiencia Paretiana en Equilibrio Parcial

El equilibrio competitivo $(P^*, Q^*)$ maximiza el bienestar total $W = EC + EP$ (Pindyck & Rubinfeld, 2013). Para toda unidad $\tilde{Q} < Q^*$, la disposición a pagar $P_D(\tilde{Q})$ supera a $CMg(\tilde{Q})$; para toda unidad $\tilde{Q} > Q^*$, el costo marginal supera la valoración del consumidor, por lo que producir más allá de $Q^*$ destruiría excedente neto.

#### Ejemplo resuelto 2: Cálculo de excedentes en equilibrio

Para $D: P = 11 - Q$ y $S: P = 1 + Q$, igualamos $11 - Q = 1 + Q \implies Q^* = 5$ y $P^* = 6$.
- $EC = \frac{1}{2}(11 - 6)(5) = 12.5$.
- $EP = \frac{1}{2}(6 - 1)(5) = 12.5$.
- Bienestar total máximo: $EC + EP = 25$.

> **Intuición económica:** El equilibrio competitivo agota exactamente todas las ganancias del intercambio mutuamente beneficiosas y evita producir unidades cuyo costo marginal supere el valor que los compradores les asignan.

> **Error común:** Suponer que una cantidad mayor que $Q^*$ siempre mejora el bienestar porque hay más bienes disponibles. Producir más allá de $Q^*$ desvía recursos escasos hacia unidades que valen menos de lo que cuesta fabricarlas.

> **Advertencia metodológica:** En el diagrama estándar $(Q, P)$, la pendiente que ves es $\Delta P/\Delta Q$ (el inverso de $b$ y $d$). La convergencia exige que la oferta sea **más empinada** que la demanda en $(Q, P)$, equivalente a $d < b$ en la forma $Q(P)$.

## Mini-glosario

- **Equilibrio:** Situación de vaciado del mercado donde $Q^d(P^*) = Q^s(P^*)$ sin presiones de exceso de oferta o demanda.
- **Elasticidad:** Sensibilidad porcentual; aquí $e_{S,P}$ y $e_{D,P}$ gobiernan la magnitud de la variación de precios ante choques.
- **Teorema de la telaraña:** Modelo dinámico con rezago de oferta cuya convergencia requiere que la oferta sea menos sensible al precio que la demanda ($d < b$).
- **Excedente total:** Suma de $EC + EP$ generada por el mercado.

> **Siguiente paso:** En la [Clase 20: Controles de Precios, Cuotas e Incidencia de Impuestos](/cursos/microeconomia-i/microeconomia-i-clase-20) evaluamos las distorsiones e incidencias de la intervención estatal sobre el equilibrio competitivo.
