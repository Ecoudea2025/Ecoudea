---
title: "Clase 05: Preferencias, Axiomas, Curvas de Indiferencia y TMS"
course: "microeconomia-i"
order: 5
classType: "clase"
description: "Relación de preferencia, axiomas de racionalidad (completitud y transitividad), curvas de indiferencia, convexidad y Tasa Marginal de Sustitución."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Preferencias", "Transitividad", "Convexidad", "Tasa Marginal de Sustitución"]
bibliography: "../../referencias.bib"
bloom: "recordar, entender, analizar"
prerequisites: "microeconomia-i-clase-04"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras delimitar en las [Clases 03](/cursos/microeconomia-i/microeconomia-i-clase-03) y [04](/cursos/microeconomia-i/microeconomia-i-clase-04) qué cestas puede pagar el consumidor, ahora modelamos qué cestas **prefiere**.

La teoría moderna no pretende medir psicológicamente el placer, sino establecer reglas lógicas mínimas de consistencia sobre las elecciones entre cestas (Mas-Colell et al., 1995; Varian, 2014). Estas reglas permiten representar gráficamente los gustos mediante curvas de indiferencia suaves.

## Definición de Variables y Supuestos

- $x = (x_1, x_2), y = (y_1, y_2) \in X = \mathbb{R}_+^2$: cestas de consumo en el primer cuadrante.
- $\succsim$: relación binaria primitiva de **preferencia débil** ("al menos tan buena como").
- $\succ$: **preferencia estricta** ($x \succsim y$ y no $y \succsim x$).
- $\sim$: **indiferencia** ($x \succsim y$ y $y \succsim x$).
- $TMS_{1,2}$: Tasa Marginal de Sustitución del bien 2 por el bien 1.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Axiomas de Racionalidad y Regularidad

| Axioma | Formulación formal | Significado económico |
| :--- | :--- | :--- |
| **Completitud** | $\forall x, y \in X,\; x \succsim y \lor y \succsim x$ | El consumidor siempre puede comparar dos cestas |
| **Reflexividad** | $\forall x \in X,\; x \succsim x$ | Toda cesta es al menos tan buena como sí misma |
| **Transitividad** | $x \succsim y \land y \succsim z \implies x \succsim z$ | Evita ciclos inconsistentes ("bomba de dinero") |
| **Monotonicidad fuerte** | $x \ge y \land x \ne y \implies x \succ y$ | Más de un bien sin menos del otro es mejor |
| **Convexidad estricta** | $x \sim y, x \ne y \implies tx + (1-t)y \succ x$ | Preferencia por cestas balanceadas sobre extremos |

Completitud y transitividad definen conjuntamente la **racionalidad** de las preferencias. Un supuesto más débil que la monotonicidad es la **no saciedad local**: en cualquier vecindad de $x$ existe al menos una cesta estrictamente preferida.

#### Ejemplo resuelto 1: Por qué la intransitividad crea una bomba de dinero

Suponga que un individuo tiene preferencias cíclicas: $A \succ B$, $B \succ C$, pero $C \succ A$.
1. Si posee la cesta $C$, estaría dispuesto a pagar una pequeña suma $\varepsilon > 0$ para cambiar $C$ por $B$ (porque $B \succ C$).
2. Luego pagaría otro $\varepsilon$ para cambiar $B$ por $A$ (porque $A \succ B$).
3. Finalmente pagaría otro $\varepsilon$ para cambiar $A$ por $C$ (porque $C \succ A$), regresando al punto inicial tras perder $3\varepsilon$ sin ganar nada real. La transitividad descarta esta irracionalidad.

### Paso 2: Curvas de Indiferencia y Tasa Marginal de Sustitución ($TMS$)

La **curva de indiferencia** $I(x) = \{y \in X : y \sim x\}$ separa el **conjunto contorno superior** $\{y : y \succsim x\}$ del contorno inferior. Bajo monotonicidad y transitividad, las curvas de indiferencia tienen pendiente negativa y **nunca pueden cortarse**.

La **Tasa Marginal de Sustitución** mide cuántas unidades del bien 2 está dispuesto a sacrificar el individuo por una unidad adicional del bien 1 manteniendo constante su bienestar (Nicholson & Snyder, 2018):

$$
TMS_{1,2} = -\left.\frac{dx_2}{dx_1}\right|_{I(x)} \tag{MIC1-5.1}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/curvas-indiferencia-tms-light.svg" alt="Mapa de tres curvas de indiferencia convexas con conjunto contorno superior sombreado y recta tangente de pendiente -TMS = -2.25." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/curvas-indiferencia-tms-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: curvas de indiferencia convexas, conjunto contorno superior y TMS decreciente.</figcaption>
</figure>

> **Intuición económica:** La $TMS$ refleja la disposición marginal subjetiva a pagar por el bien 1 medida en unidades del bien 2. Bajo convexidad estricta, la $TMS$ es decreciente: cuanto más abunda $x_1$ en la cesta, menos unidades de $x_2$ se sacrifican por otra unidad de $x_1$.

#### Ejemplo resuelto 2: Lectura numérica de la $TMS$ decreciente

Sobre la curva de indiferencia $x_1 x_2 = 36$, la ecuación explícita es $x_2 = 36/x_1$, luego $TMS_{1,2} = -\frac{dx_2}{dx_1} = \frac{36}{x_1^2} = \frac{x_2}{x_1}$.
- En $(2, 18)$: $TMS = 18/2 = 9$ (entrega hasta $9$ unidades de $x_2$ por una de $x_1$).
- En $(6, 6)$: $TMS = 6/6 = 1$.
- En $(12, 3)$: $TMS = 3/12 = 0.25$ (solo entrega $0.25$ unidades de $x_2$).

### Paso 3: Casos Especiales e Imposibilidad de Cruce

- **Bien neutral:** no afecta el bienestar; si $x_1$ es neutral, las curvas de indiferencia son rectas horizontales.
- **Mal:** reduce el bienestar; exige compensar más del mal con más del bien deseable (pendiente positiva).
- **Punto de saciedad:** existe una cesta ideal $(x_1^s, x_2^s)$ rodeada de curvas concéntricas.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/preferencias-especiales-transitividad-light.svg" alt="Panel triple: (a) bien neutral con curvas horizontales, (b) punto de saciedad con curvas concéntricas, (c) imposibilidad de cruce de curvas de indiferencia." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/preferencias-especiales-transitividad-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: preferencias con bien neutral, punto de saciedad y contradicción lógica si dos curvas se cortaran.</figcaption>
</figure>

> **Error común:** Afirmar que la monotonicidad prohíbe los males. Todo mal $m$ puede redefinirse como el bien "ausencia de mal" ($-m$), recuperando curvas con pendiente negativa al cambiar la orientación del eje.

> **Advertencia metodológica:** Nunca confundas la pendiente negativa de la curva de indiferencia ($-TMS$) con la $TMS$ misma. Por convención en microeconomía, $TMS > 0$ para bienes deseables y la pendiente geométrica es $-TMS$.

> **Intuición económica:** Si dos curvas de indiferencia se cortaran en $A$, con $B$ en la inferior y $C$ dominante sobre $B$ ($C > B$), tendríamos $A \sim B$ y $A \sim C$, lo cual obligaría por transitividad a $B \sim C$, contradiciendo que más es mejor.

## Mini-glosario

- **Transitividad:** Axioma de consistencia según el cual $x \succsim y$ y $y \succsim z$ implica $x \succsim z$.
- **Convexidad:** Propiedad que expresa gusto por la variedad y garantiza conjuntos contorno superior sin hendiduras.
- **Tasa Marginal de Sustitución (TMS):** Valor absoluto de la pendiente de la curva de indiferencia en una cesta dada.
- **Consistencia:** Coherencia lógica del ordenamiento de preferencias que impide ciclos de elección.

> **Siguiente paso:** En la [Clase 06: Función de Utilidad Ordinal y Familias Funcionales](/cursos/microeconomia-i/microeconomia-i-clase-06) representamos las preferencias mediante funciones numéricas y estudiamos las cinco familias clásicas.
