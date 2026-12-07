---
title: "Clase 13: Tecnología y Producción a Corto Plazo"
course: "microeconomia-i"
order: 14
classType: "clase"
description: "Conjunto de producción, función de producción a corto plazo, producto total, medio y marginal, ley de rendimientos decrecientes y etapas."
math: true
unit: "Unidad 3: Teoría del Productor"
conceptos: ["Función de producción", "Producto marginal", "Rendimientos decrecientes", "Etapas de producción"]
bibliography: "../../referencias.bib"
bloom: "recordar, entender, aplicar"
prerequisites: "microeconomia-i-clase-12"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Concluida la Teoría del Consumidor en la [Clase 12](/cursos/microeconomia-i/microeconomia-i-clase-12) (y tras ejercitarla en la [Práctica 01](/cursos/microeconomia-i/microeconomia-i-practica-01)), iniciamos la **Unidad 3 (Teoría del Productor)** estudiando cómo una empresa transforma insumos en bienes finales.

Así como la utilidad ordena las decisiones del hogar, la **función de producción** delimita las posibilidades técnicas de la firma y explica por qué los costos marginales terminan creciendo en el corto plazo (Varian, 2014; Nicholson & Snyder, 2018).

## Definición de Variables y Supuestos

- $L \ge 0$ y $K = \bar{K} > 0$: trabajo variable y capital fijo en el corto plazo.
- $q = f(\bar{K}, L) = PT(L)$: producto total técnicamente eficiente (sin desperdicio de insumos).
- $PMe_L = \frac{PT(L)}{L}$ y $PMg_L = \frac{\partial PT(L)}{\partial L}$: producto medio y producto marginal del trabajo.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Corto frente a Largo Plazo y Productividades

La diferencia entre **corto plazo** y **largo plazo** es operativa: en el corto plazo al menos un factor permanece fijo ($K = \bar{K}$), mientras en el largo plazo todos los insumos son ajustables. Con $\bar{K}$ fijo:
- El **Producto Medio ($PMe_L$)** es la pendiente del rayo desde el origen a $PT(L)$.
- El **Producto Marginal ($PMg_L$)** es la pendiente de la recta tangente a $PT(L)$.

Derivando $PMe_L$ respecto a $L$:

$$
\frac{\partial PMe_L}{\partial L} = \frac{1}{L}\bigl(PMg_L - PMe_L\bigr) \tag{MIC1-13.1}
$$

Por tanto, $PMg_L$ corta a $PMe_L$ exactamente en el máximo de $PMe_L$.

### Paso 2: Ley de Rendimientos Marginales Decrecientes y Etapas

La **Ley de los Rendimientos Marginales Decrecientes** establece que, manteniendo fijo $\bar{K}$, a partir de cierto nivel de empleo los incrementos sucesivos de trabajo generan aumentos cada vez menores de producto ($\partial PMg_L / \partial L < 0$) (Ricardo, 1817; Varian, 2014).

| Etapa | Rango de $L$ | Comportamiento de $PMe_L$ y $PMg_L$ | Decisión racional |
| :--- | :--- | :--- | :--- |
| **Etapa I** | $0 < L < L_{\max PMe}$ | $PMe_L$ creciente; $PMg_L > PMe_L$ | Capital subutilizado; conviene expandir $L$ |
| **Etapa II** | $L_{\max PMe} \le L \le L_{\max PT}$ | $PMe_L$ decreciente; $PMg_L \ge 0$ | **Región eficiente de operación** |
| **Etapa III** | $L > L_{\max PT}$ | $PMg_L < 0$; $PT$ cae | Congestión; nunca conviene operar aquí |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/produccion-corto-plazo-light.svg" alt="Panel vertical alineado con Producto Total arriba y PMgL y PMeL abajo delimitando las Etapas I, II y III." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/produccion-corto-plazo-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: producto total, medio y marginal junto con las tres etapas de la producción.</figcaption>
</figure>

#### Ejemplo resuelto 1: Delimitación exacta de las tres etapas

Sea $PT(L) = 6L^2 - 0.5L^3$ para $L \ge 0$.
1. **Productividades:** $PMe_L = 6L - 0.5L^2$ y $PMg_L = 12L - 1.5L^2$.
2. **Máximo de $PMg_L$ (punto de inflexión):** $\frac{dPMg_L}{dL} = 12 - 3L = 0 \implies L = 4$, donde $PMg_L(4) = 24$.
3. **Frontera Etapa I – Etapa II (máximo de $PMe_L$):** $12L - 1.5L^2 = 6L - 0.5L^2 \implies L^2 = 6L \implies L = 6$, donde $PMe_L(6) = PMg_L(6) = 18$.
4. **Frontera Etapa II – Etapa III (máximo de $PT$):** $PMg_L = 12L - 1.5L^2 = 0 \implies L = 8$, donde $PT(8) = 128$. La Etapa II eficiente es $6 \le L \le 8$.

> **Intuición económica:** Si cada trabajador adicional aporta más que el promedio del equipo ($PMg_L > PMe_L$), eleva el promedio; si aporta menos ($PMg_L < PMe_L$), lo arrastra hacia abajo.

### Paso 3: Dualidad Inversa entre Productividad y Costos

Cuando el salario $w$ es constante, el costo marginal es $CMg = w / PMg_L$ y el costo variable medio es $CVMe = w / PMe_L$. Así, la forma de campana invertida de $PMg_L$ y $PMe_L$ se refleja como curvas en forma de U para $CMg$ y $CVMe$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/dualidad-producto-costo-cp-light.svg" alt="Panel vertical comparando máximos de PMgL (L=4) y PMeL (L=6) arriba con mínimos reflejados de CMg y CVMe abajo." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/dualidad-producto-costo-cp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: dualidad inversa entre las productividades del trabajo y los costos unitarios de corto plazo.</figcaption>
</figure>

> **Intuición económica:** La eficiencia técnica de la Etapa II en el corto plazo es la contrapartida exacta de operar en el tramo creciente del costo marginal por encima del mínimo del costo variable medio.

> **Error común:** Confundir los rendimientos marginales decrecientes (corto plazo, con un factor fijo $\bar{K}$) con los rendimientos decrecientes a escala (largo plazo, cuando $K$ y $L$ crecen en igual proporción).

> **Advertencia metodológica:** Nunca supongas que el máximo de $PT$ ($L = 8$) es el óptimo económico de la empresa: maximizar producción ignora los costos salariales. La empresa maximizadora de beneficios elegirá un punto dentro de la Etapa II donde $p \cdot PMg_L = w$.

## Mini-glosario

- **Función de producción:** Relación que indica el máximo producto obtenible a partir de cada combinación de insumos.
- **Producto marginal:** Aumento de la producción ante una unidad adicional de un insumo manteniendo fijos los demás.
- **Corto plazo:** Horizonte en el que al menos un factor productivo está fijo.
- **Equilibrio:** Situación en que la firma no tiene incentivos para contratar más ni menos trabajo dado el salario y el precio del bien.

> **Siguiente paso:** En la [Clase 14: Producción a Largo Plazo: Isocuantas, TMST y Escala](/cursos/microeconomia-i/microeconomia-i-clase-14) permitimos que ambos factores varíen simultáneamente.
