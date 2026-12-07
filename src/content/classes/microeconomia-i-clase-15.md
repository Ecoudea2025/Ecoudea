---
title: "Clase 15: Minimización de Costos, Senda de Expansión y Dualidad"
course: "microeconomia-i"
order: 16
classType: "clase"
description: "Costo económico vs contable, isocostos, minimización de costos, senda de expansión, factores inferiores, demandas condicionadas y Shephard."
math: true
unit: "Unidad 3: Teoría del Productor"
conceptos: ["Minimización de costos", "Isocosto", "Demanda condicionada", "Senda de expansión"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-14"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 14](/cursos/microeconomia-i/microeconomia-i-clase-14) caracterizamos las isocuantas posibles. Ahora introducimos los precios de los factores $(w, r)$ para resolver cómo producir una meta $q$ al **menor costo económico posible**.

Este problema constituye el análogo exacto de la minimización del gasto del consumidor y permite construir la función de costo total que gobierna las decisiones de oferta (Varian, 2014; Nicholson & Snyder, 2018).

## Definición de Variables y Supuestos

- $w, r > 0$: salario por unidad de trabajo y costo de alquiler del capital (precios competitivos).
- $C = wL + rK$: costo económico total (incluye costos de oportunidad implícitos; excluye costos hundidos).
- $L^c(w, r, q), K^c(w, r, q)$: **demandas condicionadas** de factores para producir $q$.
- $C(w, r, q) = wL^c + rK^c$: función de costo mínimo.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Costo Económico, Rectas Isocosto y Tangencia

Despejando $K$ de $C_0 = wL + rK$ obtenemos la **recta isocosto** $K = \frac{C_0}{r} - \frac{w}{r}L$ con pendiente $-w/r$. Al minimizar $wL + rK$ sujeto a $f(K, L) = q$ mediante el lagrangiano $\mathcal{L} = wL + rK + \lambda(q - f(K, L))$, las CPO interiores exigen:

$$
TMST_{L,K} = \frac{PMg_L}{PMg_K} = \frac{w}{r} \iff \frac{PMg_L}{w} = \frac{PMg_K}{r} = \frac{1}{\lambda^*} \tag{MIC1-15.1}
$$

El multiplicador $\lambda^*$ coincide exactamente con el **costo marginal ($CMg = \partial C / \partial q$)**. Al variar $q$ con $(w, r)$ fijos, los puntos óptimos trazan la **senda de expansión**.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/minimizacion-costos-senda-light.svg" alt="Isocuantas tangentes a rectas isocosto paralelas trazando la senda de expansión de largo plazo." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/minimizacion-costos-senda-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: minimización de costos mediante tangencia isocuanta-isocosto y senda de expansión.</figcaption>
</figure>

#### Ejemplo resuelto 1: Demandas condicionadas Cobb-Douglas

Minimice $wL + rK$ sujeto a $q = K^{0.5} L^{0.5}$.
1. **Tangencia:** $TMST = \frac{K}{L} = \frac{w}{r} \implies K = \frac{w}{r}L$.
2. **Sustitución en la isocuanta:** $q = \left(\frac{w}{r}L\right)^{0.5} L^{0.5} = \left(\frac{w}{r}\right)^{0.5} L$.
3. **Demandas condicionadas y costo mínimo:**
   $$
   L^c = q\left(\frac{r}{w}\right)^{0.5}, \qquad K^c = q\left(\frac{w}{r}\right)^{0.5}, \qquad C(w, r, q) = 2q\sqrt{wr}
   $$

> **Intuición económica:** En el óptimo, el último peso gastado en trabajo aporta la misma producción adicional que el último peso gastado en capital ($PMg_L/w = PMg_K/r$).

### Paso 2: Factores Inferiores y Caso Leontief sin Tangencia

Cuando ambos insumos crecen con $q$, son **factores normales**; si algún insumo cae al expandirse la producción (por ejemplo, mano de obra no calificada sustituida por automatización a gran escala), se trata de un **factor inferior** ($\partial L^c / \partial q < 0$). En tecnología Leontief $q = \min\{aK, bL\}$, no hay tangencia y el óptimo está siempre en el vértice $aK = bL$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/costos-factor-inferior-y-esquina-light.svg" alt="Panel doble: senda de expansión doblada hacia atrás con factor inferior a la izquierda y vértices Leontief sin tangencia a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/costos-factor-inferior-y-esquina-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: senda de expansión con factor inferior (izquierda) y minimización de costos en tecnología Leontief (derecha).</figcaption>
</figure>

#### Ejemplo resuelto 2: Función de costo en Leontief

Para $q = \min\{2K, L\}$ con $w = 4, r = 6$, igualamos $2K = L = q$, luego $L^c = q$ y $K^c = 0.5q$. El costo mínimo es $C(w, r, q) = 4q + 6(0.5q) = 7q$.

### Paso 3: Lema de Shephard y Concavidad de $C(w, r, q)$

La función de costo mínimo $C(w, r, q)$ es homogénea de grado $1$ y **cóncava** en $(w, r)$ (Mas-Colell et al., 1995). Por el **Lema de Shephard del productor**:

$$
\frac{\partial C(w, r, q)}{\partial w} = L^c(w, r, q), \qquad \frac{\partial C(w, r, q)}{\partial r} = K^c(w, r, q) \tag{MIC1-15.2}
$$

Por concavidad, $\frac{\partial L^c}{\partial w} = \frac{\partial^2 C}{\partial w^2} \le 0$: las demandas condicionadas nunca tienen pendiente positiva respecto a su propio precio.

| Aspecto | Consumidor (PMG) | Productor (Minimización de costos) |
| :--- | :--- | :--- |
| **Objetivo** | $\min p_1 x_1 + p_2 x_2$ | $\min wL + rK$ |
| **Restricción** | $U(x_1, x_2) = \bar{U}$ (ordinal) | $f(K, L) = q$ (cardinal) |
| **Función valor** | Gasto $e(p, \bar{U})$ | Costo mínimo $C(w, r, q)$ |
| **Lema de Shephard** | $\partial e / \partial p_i = x_i^h$ | $\partial C / \partial w = L^c,\; \partial C / \partial r = K^c$ |

> **Intuición económica:** Un local propio sacrifica el alquiler de mercado que podría cobrarse (costo implícito incluido en $C$); en cambio, una máquina especializada ya pagada y sin reventa es un costo hundido que no entra en $C(w, r, q)$.

> **Error común:** Buscar derivadas parciales en una tecnología Leontief $\min\{aK, bL\}$ para igualar $TMST = w/r$. En Leontief los factores no son sustituibles en el margen y el costo mínimo se obtiene directamente en el vértice $aK = bL$.

> **Advertencia metodológica:** Verifica siempre que tu función de costo mínimo $C(w, r, q)$ sea homogénea de grado $1$ en $(w, r)$: si duplicas $w$ y $r$ manteniendo $q$ fijo, el costo mínimo debe duplicarse exactamente.

## Mini-glosario

- **Isocosto:** Recta que agrupa todas las combinaciones $(L, K)$ con el mismo desembolso total $C_0$.
- **Demanda condicionada:** Cantidad óptima de un insumo que minimiza costos para producir una meta fija $q$.
- **Senda de expansión:** Trayectoria de combinaciones óptimas de factores al variar $q$ con $(w, r)$ constantes.
- **Equilibrio:** Elección interna de factores donde el producto marginal por peso invertido se iguala entre insumos.

> **Siguiente paso:** En la [Clase 16: Curvas de Costos a Corto y Largo Plazo y la Envolvente](/cursos/microeconomia-i/microeconomia-i-clase-16) derivamos las curvas unitarias y la envolvente de largo plazo.
