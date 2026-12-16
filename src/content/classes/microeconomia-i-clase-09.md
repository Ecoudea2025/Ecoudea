---
title: "Clase 09: Curvas de Engel, Agregación y Elasticidades"
course: "microeconomia-i"
order: 10
classType: "clase"
description: "Senda de expansión del ingreso, curvas de Engel, bienes normales e inferiores, agregación horizontal de demanda, elasticidades y Curva de Laffer."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Curva de Engel", "Elasticidad", "Agregación de demanda", "Bien normal e inferior"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-08"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con las demandas marshallianas $x_i^*(p_1, p_2, W)$ derivadas en las [Clases 07](/cursos/microeconomia-i/microeconomia-i-clase-07) y [08](/cursos/microeconomia-i/microeconomia-i-clase-08), analizamos ahora cómo varía el consumo cuando cambia el ingreso o un precio, cómo se suman las demandas individuales y cómo se miden estas respuestas mediante **elasticidades**.

En el análisis empírico y de política fiscal, la sensibilidad porcentual de la demanda determina si un alza de precio eleva o reduce la recaudación de una empresa o de un impuesto (Varian, 2014; Nicholson & Snyder, 2018).

## Definición de Variables y Supuestos

- $x_1^*(W)$: Curva de Engel del bien 1 manteniendo constantes los precios $(p_1, p_2)$.
- $X_1(p_1) = \sum_{j=1}^n x_{1j}^*(p_1)$: demanda agregada de mercado por suma horizontal.
- $\epsilon_{x_1, p_1} = \frac{\partial x_1}{\partial p_1}\frac{p_1}{x_1}$: elasticidad-precio propia de la demanda.
- $\epsilon_{x_1, W} = \frac{\partial x_1}{\partial W}\frac{W}{x_1}$: elasticidad-ingreso de la demanda.
- $s_i = \frac{p_i x_i}{W}$: participación del bien $i$ en el presupuesto total.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Senda de Expansión del Ingreso y Curvas de Engel

Al variar $W$ con precios fijos, el lugar geométrico de los óptimos en $(x_1, x_2)$ es la **curva oferta-renta**; su proyección $(W, x_1^*)$ es la **Curva de Engel** (Varian, 2014).

| Tipo de bien | Signo de $\partial x_1^*/\partial W$ | Rango de $\epsilon_{x_1, W}$ | Ejemplo característico |
| :--- | :--- | :--- | :--- |
| **Bien necesario** | $> 0$ | $0 < \epsilon_{x_1, W} < 1$ | Alimentos básicos |
| **Bien de lujo** | $> 0$ | $\epsilon_{x_1, W} > 1$ | Turismo internacional |
| **Bien homotético** | $> 0$ | $\epsilon_{x_1, W} = 1$ | Preferencias Cobb-Douglas |
| **Bien inferior** | $< 0$ | $\epsilon_{x_1, W} < 0$ | Transporte público básico a alto ingreso |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/engel-y-oferta-renta-light.svg" alt="Panel doble: curva oferta-renta lineal en Cobb-Douglas a la izquierda y perfiles de Curva de Engel (homotético, lujo e inferior) a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/engel-y-oferta-renta-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: senda de expansión del ingreso y clasificación de bienes mediante la Curva de Engel.</figcaption>
</figure>

#### Ejemplo resuelto 1: Curva de Engel y elasticidad-ingreso

Para $U = x_1^{0.4} x_2^{0.6}$ con $p_1 = 4$, la demanda marshalliana es $x_1^* = \frac{0.4 W}{4} = 0.1 W$. Su elasticidad-ingreso es:
$$
\epsilon_{x_1, W} = \frac{\partial x_1^*}{\partial W}\frac{W}{x_1^*} = 0.1 \cdot \frac{W}{0.1W} = 1
$$
Por tanto, toda preferencia homotética tiene elasticidad-ingreso unitaria.

### Paso 2: Agregación Horizontal y Elasticidad-Precio

La **demanda de mercado** $X_1(p_1)$ se obtiene sumando horizontalmente las cantidades demandadas individuales a cada precio $p_1 \ge 0$. Cuando los consumidores tienen distintos precios de reserva, aparecen **vértices** donde entran nuevos compradores (**margen extensivo**).

La relación entre la **elasticidad-precio** $\epsilon_{x_1, p_1}$ y el ingreso total $IT = p_1 x_1$ es:

$$
\frac{\partial IT}{\partial p_1} = x_1\bigl(1 + \epsilon_{x_1, p_1}\bigr) = x_1\bigl(1 - |\epsilon_{x_1, p_1}|\bigr) \tag{MIC1-9.1}
$$

- Si $|\epsilon| > 1$ (**elástica**): subir el precio reduce el ingreso total.
- Si $|\epsilon| < 1$ (**inelástica**): subir el precio aumenta el ingreso total.
- Si $|\epsilon| = 1$ (**unitaria**): el ingreso total alcanza su máximo ($IMg = 0$).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/agregacion-demanda-y-elasticidad-light.svg" alt="Panel doble: agregación horizontal de dos demandas lineales con vértice en p=6 y parábola del ingreso total con tramos elástico e inelástico." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/agregacion-demanda-y-elasticidad-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: suma horizontal de demandas con vértice (izquierda) y relación entre elasticidad e ingreso total (derecha).</figcaption>
</figure>

#### Ejemplo resuelto 2: Agregación con vértice y máximo de ingreso

Dos consumidores tienen demandas $q_1(p) = 10 - p$ (para $p \le 10$) y $q_2(p) = 6 - p$ (para $p \le 6$).
1. **Demanda agregada:**
   $$
   Q_M(p) = \begin{cases} 0 & \text{si } p > 10 \\ 10 - p & \text{si } 6 < p \le 10 \\ 16 - 2p & \text{si } 0 \le p \le 6 \end{cases}
   $$

2. **Elasticidad e ingreso en un mercado $Q = 10 - p$ ($p = 10 - Q$):** $IT(Q) = (10 - Q)Q$, cuyo máximo ocurre en $Q = 5, p = 5$, donde $|\epsilon| = |-1 \cdot \frac{5}{5}| = 1$ y $IT_{\max} = 25$.

### Paso 3: Identidades de Engel y Cournot, y Curva de Laffer

Diferenciando la identidad presupuestaria $\sum_i p_i x_i^* = W$ respecto a $W$ y a $p_j$ se obtienen dos restricciones contables exactas (Nicholson & Snyder, 2018):
- **Agregación de Engel:** $\sum_i s_i \epsilon_{x_i, W} = 1$ (no todos los bienes pueden ser inferiores ni todos de lujo).
- **Agregación de Cournot:** $\sum_i s_i \epsilon_{x_i, p_j} = -s_j$.

> **Intuición económica:** En política tributaria, si un impuesto eleva el precio en un tramo donde la demanda es muy elástica ($|\epsilon| > 1$), la base gravable se contrae más que proporcionalmente y la recaudación cae, dando forma de campana a la **Curva de Laffer**.

> **Intuición económica:** La agregación de Engel impide que un hogar gaste más del $100\%$ de su aumento de ingreso en bienes normales sin reducir algún otro bien o, inversamente, que todos los bienes caigan cuando sube el ingreso.

> **Error común:** Confundir la pendiente de la recta de demanda ($dx/dp$) con su elasticidad ($\epsilon$). En una demanda lineal $Q = a - bp$, la pendiente $-b$ es constante en toda la recta, pero la elasticidad varía desde $-\infty$ en el intercepto vertical hasta $0$ en el intercepto horizontal.

> **Advertencia metodológica:** Al agregar demandas individuales, nunca sumes algebraicamente expresiones lineales sin respetar sus condiciones de no negatividad ($q_j \ge 0$); sumar $q_2 = 6 - p$ para $p > 6$ introduciría cantidades negativas ficticias.

## Mini-glosario

- **Curva de Engel:** Relación entre el ingreso del consumidor y la cantidad óptima demandada de un bien a precios constantes.
- **Elasticidad:** Medida adimensional del cambio porcentual de una variable ante un cambio del $1\%$ en otra.
- **Bien normal:** Bien cuya cantidad demandada aumenta cuando crece el ingreso.
- **Bien inferior:** Bien cuya cantidad demandada cae cuando crece el ingreso.

> **Siguiente paso:** En la [Clase 10: Descomposición de Slutsky y Hicks y Ley de la Demanda](/cursos/microeconomia-i/microeconomia-i-clase-10) separamos el efecto total de un cambio de precio en efecto sustitución y efecto ingreso.
