---
title: "Clase 07: Elección Óptima del Consumidor y Demandas Marshallianas"
course: "microeconomia-i"
order: 7
classType: "clase"
description: "Problema de Maximización de la Utilidad (PMU): tangencia, multiplicador de Lagrange, soluciones de esquina, vértices y demandas marshallianas."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Demanda marshalliana", "Multiplicador de Lagrange", "Solución de esquina", "Vértice Leontief"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-06"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras construir la restricción presupuestaria en la [Clase 03](/cursos/microeconomia-i/microeconomia-i-clase-03) y las familias de utilidad en la [Clase 06](/cursos/microeconomia-i/microeconomia-i-clase-06), unimos ambas piezas en el **Problema de Maximización de la Utilidad (PMU)** para derivar qué elige realmente el consumidor.

Resolver el PMU de forma paramétrica genera las **funciones de demanda marshalliana** $x_i^*(p_1, p_2, W)$, que conectan precios e ingreso con las cantidades observadas en los mercados (Varian, 2014).

## Definición de Variables y Supuestos

- $x_1, x_2 \ge 0$: cantidades demandadas de cada bien.
- $p_1, p_2 > 0$ y $W > 0$: precios exógenos e ingreso nominal.
- $x_i^*(p_1, p_2, W)$: función de **demanda marshalliana** (u ordinaria) del bien $i$.
- $\lambda > 0$: multiplicador de Lagrange o **utilidad marginal del ingreso**.
- Supuesto de **continuidad y compacidad**: por el Teorema de Weierstrass, si $U$ es continua y $p \gg 0$, existe al menos una cesta óptima.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Soluciones Interiores y Regla de Tangencia

Cuando el óptimo es interior ($x_1^* > 0, x_2^* > 0$) y $U$ es diferenciable y estrictamente cuasicóncava, planteamos el lagrangiano:

$$
\mathcal{L}(x_1, x_2, \lambda) = U(x_1, x_2) + \lambda(W - p_1 x_1 - p_2 x_2) \tag{MIC1-7.1}
$$

Las condiciones de primer orden arrojan la igualdad de utilidades marginales por peso gastado y la condición de tangencia (Nicholson & Snyder, 2018):

$$
\frac{UMg_1}{p_1} = \frac{UMg_2}{p_2} = \lambda \iff TMS_{1,2} = \frac{p_1}{p_2} \tag{MIC1-7.2}
$$

> **Intuición económica:** La igualdad $\frac{UMg_1}{p_1} = \frac{UMg_2}{p_2}$ indica que el último peso destinado al bien 1 debe aportar exactamente la misma utilidad adicional que el último peso destinado al bien 2; de lo contrario convendría reasignar gasto hacia el bien más rentable en utilidad.

#### Ejemplo resuelto 1: Demandas marshallianas Cobb-Douglas

Maximice $U(x_1, x_2) = x_1^\alpha x_2^\beta$ ($\alpha, \beta > 0$) sujeto a $p_1 x_1 + p_2 x_2 = W$.

1. **Tangencia ($TMS = p_1/p_2$):**
   $$
   \frac{\alpha x_2}{\beta x_1} = \frac{p_1}{p_2} \implies p_2 x_2 = \frac{\beta}{\alpha} p_1 x_1
   $$

2. **Sustitución en la restricción presupuestaria:**
   $$
   p_1 x_1 + \frac{\beta}{\alpha} p_1 x_1 = W \implies p_1 x_1 \left(\frac{\alpha + \beta}{\alpha}\right) = W
   $$

3. **Demandas marshallianas:**
   $$
   x_1^*(p_1, p_2, W) = \frac{\alpha}{\alpha + \beta}\frac{W}{p_1}, \qquad x_2^*(p_1, p_2, W) = \frac{\beta}{\alpha + \beta}\frac{W}{p_2}
   $$
   Con estas funciones, el gasto en cada bien es una proporción fija del ingreso total.

### Paso 2: Soluciones de Esquina y Vértices Leontief

| Tipología de óptimo | Condición matemática | Geometría característica | Familia típica |
| :--- | :--- | :--- | :--- |
| **Interior** | $TMS = p_1/p_2$ con $x_1^*, x_2^* > 0$ | Tangencia suave dentro del cuadrante | Cobb-Douglas, CES ($\rho < 1$) |
| **Esquina** | $TMS > p_1/p_2$ (o $<$) en la frontera | Corte sobre uno de los ejes | Sustitutos perfectos, cuasilineal (bajo $W$) |
| **Vértice** | Proporción fija $a x_1 = b x_2$ | Intersección de recta con rayo de vértices | Complementos perfectos (Leontief) |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/eleccion-optima-casos-light.svg" alt="Panel triple comparando solución interior tangente, solución de esquina con curvas lineales y óptimo en el vértice de Leontief." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/eleccion-optima-casos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: las tres tipologías de elección óptima del consumidor (interior, esquina y vértice).</figcaption>
</figure>

#### Ejemplo resuelto 2: Óptimo en sustitutos perfectos y en Leontief

1. **Sustitutos perfectos:** Sea $U = 2x_1 + x_2$ con $W = 10$ y $p_1 = p_2 = 1$. Como $TMS = 2 > 1 = p_1/p_2$, cada peso rinde más utilidad en $x_1$, luego el óptimo es la esquina $(x_1^*, x_2^*) = (10, 0)$.
2. **Complementos perfectos:** Sea $U = \min\{x_1, 2x_2\}$ con $W = 10, p_1 = 1, p_2 = 3$. Igualamos $x_1 = 2x_2$ y sustituimos en $x_1 + 3x_2 = 10$: $2x_2 + 3x_2 = 10 \implies x_2^* = 2,\; x_1^* = 4$.

### Paso 3: Solución Interior frente a Esquina en Preferencias Cuasilineales

En $U(x_1, x_2) = 4\sqrt{x_1} + x_2$, la tangencia exige $TMS = \frac{2}{\sqrt{x_1}} = \frac{p_1}{p_2}$, de donde $x_1^* = 4\left(\frac{p_2}{p_1}\right)^2$, independiente del ingreso $W$. Sin embargo, esta fórmula solo es factible si $W \ge p_1 x_1^*$; si el ingreso cae por debajo de ese umbral, el óptimo choca contra el eje horizontal en la esquina $(W/p_1, 0)$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/cuasilineal-interior-vs-esquina-light.svg" alt="Panel doble para U = 4√x1 + x2: con W=8 se alcanza el óptimo interior (4,4), mientras con W=2.5 se alcanza la esquina (2.5, 0)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/cuasilineal-interior-vs-esquina-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: efecto umbral del ingreso en preferencias cuasilineales (interior frente a solución de esquina).</figcaption>
</figure>

> **Error común:** Aplicar ciegamente $TMS = p_1/p_2$ en preferencias cuasilineales sin comprobar si $x_2^* = (W - p_1 x_1^*)/p_2 \ge 0$. Cuando el despeje arroja $x_2^* < 0$, el verdadero óptimo es la esquina $(W/p_1, 0)$.

> **Advertencia metodológica:** Verifica siempre si la función objetivo es diferenciable y estrictamente cuasicóncava antes de usar Lagrange; en funciones Leontief o lineales, Lagrange falla y debes resolver por comparación de pendientes o igualdad de argumentos.

> **Intuición económica:** Las soluciones de esquina explican por qué los consumidores no compran todos los bienes existentes en la economía: si el precio relativo supera su valoración marginal incluso en la primera unidad, la demanda óptima es exactamente cero.

## Mini-glosario

- **Demanda marshalliana:** Cantidad óptima elegida como función de precios e ingreso nominal en el problema de maximización de utilidad.
- **Utilidad:** Medida ordinal del bienestar maximizada por el consumidor sujeto a su presupuesto.
- **Convexidad:** Propiedad que garantiza que la condición de tangencia interior corresponda a un máximo global y no a un mínimo.
- **Solución de esquina:** Óptimo situado sobre un eje donde el consumo de uno de los bienes es nulo.

> **Siguiente paso:** En la [Clase 08: Dualidad del Consumidor, PMG, Roy y Shephard](/cursos/microeconomia-i/microeconomia-i-clase-08) invertimos el problema para minimizar el gasto dada una meta de utilidad y conectamos ambas perspectivas mediante la dualidad.
