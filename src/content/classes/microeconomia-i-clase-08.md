---
title: "Clase 08: Dualidad del Consumidor, PMG, Roy y Shephard"
course: "microeconomia-i"
order: 8
classType: "clase"
description: "Utilidad indirecta, Identidad de Roy, Problema de Minimización del Gasto (PMG), demandas hicksianas, función de gasto y Lema de Shephard."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Utilidad indirecta", "Identidad de Roy", "Demanda hicksiana", "Lema de Shephard"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-07"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 07](/cursos/microeconomia-i/microeconomia-i-clase-07) maximizamos la utilidad dado un presupuesto (problema primal). Ahora abordamos el enfoque dual: alcanzar una meta de bienestar fijada $\bar{U}$ con el **menor desembolso monetario posible**.

La dualidad del consumidor es el puente entre la teoría pura y la evaluación de políticas públicas: la función de gasto permite medir en dinero cuánto cuesta compensar a un hogar tras una subida de precios (Mas-Colell et al., 1995; Nicholson & Snyder, 2018).

## Definición de Variables y Supuestos

- $v(p_1, p_2, W)$: **función de utilidad indirecta**, máximo bienestar alcanzable dados $(p_1, p_2, W)$.
- $\bar{U}$: nivel objetivo de utilidad fijado en el Problema de Minimización del Gasto (PMG).
- $x_i^h(p_1, p_2, \bar{U})$: **demanda hicksiana** (o compensada) del bien $i$.
- $e(p_1, p_2, \bar{U})$: **función de gasto mínimo** para alcanzar $\bar{U}$ a precios $(p_1, p_2)$.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Utilidad Indirecta e Identidad de Roy

Sustituyendo las demandas marshallianas $x^*(p, W)$ en $U(x_1, x_2)$ obtenemos la **utilidad indirecta** $v(p, W)$. Es homogénea de grado $0$ en $(p, W)$, creciente en $W$, no creciente en $p_i$ y cuasiconvexa en precios. Aplicando el Teorema de la Envolvente al PMU se deduce la **Identidad de Roy**:

$$
x_i^*(p, W) = -\frac{\partial v(p, W) / \partial p_i}{\partial v(p, W) / \partial W} \tag{MIC1-8.1}
$$

> **Intuición económica:** Un alza marginal de $p_i$ reduce la utilidad indirecta a tasa $-\lambda x_i^*$. Dividir por $\partial v / \partial W = \lambda$ convierte esa pérdida de utilidad en unidades monetarias y recupera exactamente la cantidad consumida $x_i^*$.

#### Ejemplo resuelto 1: Identidad de Roy en Cobb-Douglas

Para $U = x_1^{0.5} x_2^{0.5}$, sabemos que $v(p_1, p_2, W) = \frac{W}{2\sqrt{p_1 p_2}}$. Calculamos sus derivadas parciales:
$$
\frac{\partial v}{\partial p_1} = -\frac{W}{4 p_1^{3/2} p_2^{1/2}}, \qquad \frac{\partial v}{\partial W} = \frac{1}{2\sqrt{p_1 p_2}}
$$
Aplicando (MIC1-8.1):
$$
x_1^*(p, W) = -\frac{-W / (4 p_1^{3/2} p_2^{1/2})}{1 / (2 p_1^{1/2} p_2^{1/2})} = \frac{W}{2p_1}
$$

### Paso 2: Problema de Minimización del Gasto (PMG) y Función de Gasto

El **PMG** elige $(x_1, x_2)$ para minimizar $p_1 x_1 + p_2 x_2$ sujeto a $U(x_1, x_2) \ge \bar{U}$ (Nicholson & Snyder, 2018). En una solución interior, la tangencia $TMS = p_1/p_2$ junto con la restricción $U = \bar{U}$ determinan las **demandas hicksianas** $x_i^h(p, \bar{U})$ y la **función de gasto mínimo** $e(p, \bar{U}) = p_1 x_1^h + p_2 x_2^h$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/dualidad-pmu-pmg-light.svg" alt="Tangencia común entre la curva de indiferencia U=36 y la recta isogasto mínima E*=12 en el punto (6,6)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/dualidad-pmu-pmg-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: coincidencia geométrica del óptimo primal (PMU) y dual (PMG) en la misma cesta (6, 6).</figcaption>
</figure>

#### Ejemplo resuelto 2: Demandas hicksianas y función de gasto

Minimice $p_1 x_1 + p_2 x_2$ sujeto a $x_1^{0.5} x_2^{0.5} = \bar{U}$.
1. **Tangencia:** $\frac{x_2}{x_1} = \frac{p_1}{p_2} \implies x_2 = \frac{p_1}{p_2} x_1$.
2. **Sustitución en la meta $\bar{U}$:** $x_1^{0.5}\left(\frac{p_1}{p_2} x_1\right)^{0.5} = \bar{U} \implies x_1^h = \bar{U}\left(\frac{p_2}{p_1}\right)^{0.5}$ y $x_2^h = \bar{U}\left(\frac{p_1}{p_2}\right)^{0.5}$.
3. **Función de gasto:** $e(p_1, p_2, \bar{U}) = p_1 x_1^h + p_2 x_2^h = 2\bar{U}\sqrt{p_1 p_2}$.

### Paso 3: Lema de Shephard, Concavidad e Identidades de Dualidad

Por el Teorema de la Envolvente aplicado al PMG, la derivada de $e(p, \bar{U})$ respecto a $p_i$ entrega la demanda hicksiana (**Lema de Shephard**):

$$
\frac{\partial e(p, \bar{U})}{\partial p_i} = x_i^h(p, \bar{U}) \tag{MIC1-8.2}
$$

Además, $e(p, \bar{U})$ es homogénea de grado $1$ y **cóncava** en precios (Varian, 2014). Por concavidad, $\frac{\partial^2 e}{\partial p_i^2} = \frac{\partial x_i^h}{\partial p_i} \le 0$: las demandas hicksianas siempre tienen pendiente no positiva respecto a su propio precio.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/concavidad-funcion-gasto-light.svg" alt="Curva cóncava de la función de gasto e(p1, p2, U) debajo de la recta lineal de gasto sin reajuste, tangentes en p1=2 con pendiente igual a x1^h." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/concavidad-funcion-gasto-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: concavidad de la función de gasto respecto a p1 y pendiente igual a la demanda hicksiana (Lema de Shephard).</figcaption>
</figure>

> **Intuición económica:** ¿Por qué $e(p, \bar{U})$ es cóncava en precios? Porque si sube $p_1$, el consumidor reajusta su cesta sustituyendo el bien encarecido por $x_2$, por lo que su gasto mínimo crece menos rápido que si mantuviera fija la cesta inicial.

Las cuatro identidades de dualidad conectan ambos mundos (Mas-Colell et al., 1995):

$$
\begin{align*}
e\bigl(p, v(p, W)\bigr) &= W, & v\bigl(p, e(p, \bar{U})\bigr) &= \bar{U} \\
x_i^*(p, W) &= x_i^h\bigl(p, v(p, W)\bigr), & x_i^h(p, \bar{U}) &= x_i^*\bigl(p, e(p, \bar{U})\bigr)
\end{align*} \tag{MIC1-8.3}
$$

| Concepto | Problema Primal (PMU) | Problema Dual (PMG) |
| :--- | :--- | :--- |
| **Objetivo** | $\max U(x)$ | $\min p \cdot x$ |
| **Restricción** | Presupuesto $p \cdot x \le W$ | Utilidad $U(x) \ge \bar{U}$ |
| **Demanda resultante** | Marshalliana $x^*(p, W)$ | Hicksiana $x^h(p, \bar{U})$ |
| **Función valor** | Utilidad indirecta $v(p, W)$ | Gasto mínimo $e(p, \bar{U})$ |
| **Teorema envolvente** | Identidad de Roy (con signo $-$) | Lema de Shephard (directo) |

> **Error común:** Confundir la Identidad de Roy con el Lema de Shephard. Roy deriva $v(p, W)$ con signo negativo y divide por $\partial v/\partial W$ para hallar demandas marshallianas; Shephard deriva directamente $e(p, \bar{U})$ sin cociente ni signo menos para hallar demandas hicksianas.

> **Advertencia metodológica:** Nunca sustituyas una demanda hicksiana dentro de un problema donde $W$ está fijo sin pasar antes por $e(p, \bar{U}) = W$; las demandas compensadas dependen de $\bar{U}$, no del ingreso nominal.

## Mini-glosario

- **Utilidad indirecta:** Máximo nivel de utilidad alcanzable dados los precios y el ingreso nominal.
- **Demanda hicksiana:** Cantidad demandada que minimiza el gasto para lograr una utilidad objetivo $\bar{U}$.
- **Función de gasto:** Mínimo desembolso necesario para alcanzar $\bar{U}$ a precios dados.
- **Utilidad:** Medida ordinal del bienestar que actúa como función objetivo en el PMU y como restricción en el PMG.

> **Siguiente paso:** En la [Clase 09: Curvas de Engel, Agregación y Elasticidades](/cursos/microeconomia-i/microeconomia-i-clase-09) analizamos cómo responden las demandas al ingreso y al precio y cómo se agregan al mercado.
