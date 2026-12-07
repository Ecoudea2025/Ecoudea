---
title: "Clase 03: Restricción Presupuestaria y Estática Comparativa"
course: "microeconomia-i"
order: 3
classType: "clase"
description: "Conjunto de consumo, recta presupuestaria, bien compuesto, numerario, ausencia de ilusión monetaria y estática de precios y renta."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Restricción presupuestaria", "Bien compuesto", "Numerario", "Costo de oportunidad"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-02"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con las herramientas de optimización restringida y homogeneidad de la [Clase 02](/cursos/microeconomia-i/microeconomia-i-clase-02), iniciamos la **Unidad 2 (Teoría del Consumidor)**. Antes de modelar qué desea un hogar, debemos delimitar con exactitud qué cestas puede pagar.

La teoría del consumidor explica cómo un individuo elige la mejor cesta asequible dados su ingreso y los precios de mercado (Varian, 2014). Delimitar primero la frontera de posibilidades de consumo permite separar las restricciones objetivas del mercado (precios e ingreso) de los gustos subjetivos del individuo.

## Definición de Variables y Supuestos

- $x_1, x_2 \ge 0$: cantidades consumidas del bien 1 y del bien 2 (o **bien compuesto** con $p_2 = 1$).
- $p_1, p_2 > 0$: precios unitarios exógenos (supuesto de consumidor **precio-aceptante**).
- $W \ge 0$: ingreso o riqueza nominal exógena disponible para el periodo.
- $B(p_1, p_2, W) = \{(x_1, x_2) \in \mathbb{R}_+^2 : p_1 x_1 + p_2 x_2 \le W\}$: conjunto presupuestario.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Conjunto y Recta Presupuestaria

En una economía de dos bienes divisibles, una cesta $(x_1, x_2)$ es asequible si el gasto total no supera el ingreso $W$. La frontera donde se agota todo el ingreso es la **recta presupuestaria** (Varian, 2014):

$$
p_1 x_1 + p_2 x_2 = W \iff x_2 = \frac{W}{p_2} - \frac{p_1}{p_2} x_1 \tag{MIC1-3.1}
$$

- **Intercepto vertical ($W/p_2$):** ingreso real medido en unidades del bien 2.
- **Intercepto horizontal ($W/p_1$):** ingreso real medido en unidades del bien 1.
- **Pendiente ($-p_1/p_2$):** costo de oportunidad de una unidad adicional de $x_1$ en términos de unidades sacrificadas de $x_2$ (Nicholson & Snyder, 2018).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/restriccion-presupuestaria-base-light.svg" alt="Recta presupuestaria 12x1 + 10x2 = 120 con interceptos (0, 12) y (10, 0), pendiente -1.2 y conjunto presupuestario sombreado." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/restriccion-presupuestaria-base-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: geometría del conjunto presupuestario, interceptos de ingreso real y pendiente de costo de oportunidad.</figcaption>
</figure>

#### Ejemplo resuelto 1: Trazado e interpretación de interceptos

Un estudiante dispone de $W = 120$ semanales para gastar en almuerzos ($p_1 = 12$) y transporte ($p_2 = 10$).

1. **Ecuación de la recta:** $12x_1 + 10x_2 = 120 \iff x_2 = 12 - 1.2x_1$.
2. **Interceptos:** si solo almuerza, compra $120/12 = 10$ almuerzos; si solo usa transporte, compra $120/10 = 12$ pasajes.
3. **Costo de oportunidad:** cada almuerzo adicional obliga a sacrificar $p_1/p_2 = 12/10 = 1.2$ pasajes.

### Paso 2: Bien Numerario y Ausencia de Ilusión Monetaria

Si multiplicamos todos los precios y el ingreso por cualquier constante $t > 0$, la desigualdad $(tp_1)x_1 + (tp_2)x_2 \le tW$ es idéntica a $p_1 x_1 + p_2 x_2 \le W$. Esto demuestra la **ausencia de ilusión monetaria**: duplicar precios e ingreso nominales deja intacto el conjunto de oportunidades reales. Dividiendo por $p_2$ convertimos al bien 2 en **numerario** ($p_2 = 1$):

$$
\left(\frac{p_1}{p_2}\right) x_1 + x_2 = \frac{W}{p_2} \tag{MIC1-3.2}
$$

> **Intuición económica:** El dinero actúa aquí solo como unidad de cuenta. Lo que restringe las posibilidades reales de consumo no son los precios nominales aislados, sino los precios relativos ($p_1/p_2$) y el poder adquisitivo real ($W/p_2$).

> **Intuición económica:** Cuando se analiza un solo mercado (por ejemplo, café $x_1$), agrupar todo el resto de bienes en un **bien compuesto** $x_2$ con $p_2 = 1$ permite interpretar $x_2$ directamente como el dinero restante tras comprar café.

### Paso 3: Estática Comparativa de Precios y Renta

| Perturbación exógena | Cambio en interceptos | Cambio en pendiente | Movimiento geométrico |
| :--- | :--- | :--- | :--- |
| Sube el ingreso ($W' > W$) | Suben ambos ($W'/p_1, W'/p_2$) | Sin cambio ($-p_1/p_2$) | Desplazamiento paralelo hacia afuera |
| Baja el ingreso ($W' < W$) | Bajan ambos | Sin cambio | Desplazamiento paralelo hacia adentro |
| Sube $p_1$ ($p_1' > p_1$) | Baja $W/p_1'$; $W/p_2$ fijo | Más empinada ($-p_1'/p_2$) | Rotación hacia adentro sobre $(0, W/p_2)$ |
| Baja $p_1$ ($p_1' < p_1$) | Sube $W/p_1'$; $W/p_2$ fijo | Más plana | Rotación hacia afuera sobre $(0, W/p_2)$ |
| Suben $p_1, p_2$ en factor $\alpha > 1$ | Bajan ambos en $1/\alpha$ | Sin cambio | Desplazamiento paralelo hacia adentro |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/restriccion-estatica-comparativa-light.svg" alt="Comparación entre desplazamiento paralelo por aumento de ingreso W'=150 y rotaciones por caídas o alzas del precio p1." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/restriccion-estatica-comparativa-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: desplazamientos paralelos ante variaciones del ingreso y rotaciones ante cambios de precio relativo.</figcaption>
</figure>

#### Ejemplo resuelto 2: Inflación general frente a cambio de precio relativo

Partiendo de $W = 120, p_1 = 12, p_2 = 10$:
- Si el precio $p_1$ cae a $8$ (manteniendo $W$ y $p_2$), la recta pivota hacia afuera desde $(0, 12)$ hasta $(15, 0)$ y la pendiente se suaviza a $-0.8$.
- Si todos los precios suben $25\%$ ($p_1' = 15, p_2' = 12.5$) y $W$ permanece en $120$, el poder adquisitivo real cae como si $W$ bajara a $120/1.25 = 96$: la recta se desplaza paralelamente hacia $(8, 0)$ y $(0, 9.6)$.

> **Error común:** Suponer que cuando sube $p_1$ el consumidor pierde capacidad máxima en ambos ejes. Si destina todo su ingreso al bien 2 ($x_1 = 0$), sigue comprando exactamente $W/p_2$ unidades, por lo que el intercepto vertical queda anclado.

> **Advertencia metodológica:** Verifica siempre si un cambio simultáneo de precios mantiene constante la razón $p_1/p_2$. Solo si ambos precios cambian en idéntica proporción el desplazamiento es paralelo; de lo contrario cambia también la pendiente.

## Mini-glosario

- **Restricción presupuestaria:** Desigualdad $p_1 x_1 + p_2 x_2 \le W$ que delimita las cestas asequibles dados los precios y el ingreso.
- **Bien compuesto:** Variable agregada que representa el gasto monetario en todos los bienes distintos al bien analizado, con precio $p_2 = 1$.
- **Numerario:** Bien cuyo precio se normaliza a $1$ para expresar precios e ingreso en unidades relativas.
- **Equilibrio:** Situación en que las elecciones óptimas dentro de las restricciones resultan mutuamente compatibles en el mercado.

> **Siguiente paso:** En la [Clase 04: Restricciones No Lineales, Impuestos, Subsidios y Tarifas](/cursos/microeconomia-i/microeconomia-i-clase-04) analizamos restricciones quebradas por impuestos, subsidios en especie, racionamiento y tarifas por tramos.
