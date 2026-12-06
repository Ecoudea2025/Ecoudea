---
title: "Clase 14: Producción a Largo Plazo: Isocuantas, TMST y Escala"
course: "microeconomia-i"
order: 15
classType: "clase"
description: "Producción a largo plazo: mapas de isocuantas, Tasa Marginal de Sustitución Técnica, elasticidad de sustitución, escala y progreso técnico."
unit: "Unidad 3: Teoría del Productor"
math: true
conceptos: ["Rendimientos constantes a escala (RCE)", "Rendimientos crecientes a escala (RCRE)", "Rendimientos decrecientes a escala (RDE)", "Isocuanta", "Tasa Marginal de Sustitución Técnica (TMST)"]
---

Cuando la empresa opera a largo plazo puede ajustar libremente tanto el capital , `$K$`, como el trabajo , `$L$`. El análisis geométrico de la tecnología se construye entonces mediante curvas de nivel en el plano de factores `$(L, K)$` denominadas **isocuantas** (Nicholson y Snyder, 2018; Varian, 2014).

## Isocuantas y Tasa Marginal de Sustitución Técnica (TMST)

Una **isocuanta** de nivel `$q_0$` es el conjunto de todas las combinaciones eficientes de trabajo y capital capaces de generar exactamente `$q_0$` unidades de producto:

$$
\begin{align*}
I(q_0) &= \bigl\{(L, K) \in \mathbb{R}_+^2 : f(K, L) = q_0\bigr\}
\end{align*}
$$

En la región económica relevante (donde `$PMg_L > 0$` y `$PMg_K > 0$` en este caso), las isocuantas tienen pendiente negativa, no se cortan entre sí y son convexas hacia el origen. Diferenciando `$f(K, L) = q_0$` totalmente , `$dq = 0$`, se define la **Tasa Marginal de Sustitución Técnica , `$TMST_{L,K}$`,**:

$$
\begin{align*}
PMg_L \, dL + PMg_K \, dK &= 0 \implies TMST_{L,K} = -\left.\frac{dK}{dL}\right|_{q = q_0} = \frac{PMg_L}{PMg_K}
\end{align*}
$$

> **Intuición económica:** La `$TMST_{L,K}$` mide cuántas unidades de capital puede ahorrar la empresa al contratar una unidad adicional de trabajo sin alterar su volumen de producción. A diferencia de la `$TMS$` del consumidor (que solo refleja un ordenamiento ordinal), la `$TMST$` se asocia a niveles de producción cardinalmente observables en unidades físicas.

## Elasticidad de sustitución , `$\sigma$`, y tecnologías paramétricas

Para medir qué tan fácil resulta sustituir capital por trabajo a lo largo de una misma isocuanta, se define la **elasticidad de sustitución , `$\sigma$`,** como el cambio porcentual en la razón capital-trabajo frente a un cambio porcentual del 1% en la `$TMST$` (Arrow et al., 1961; Nicholson y Snyder, 2018):

$$
\begin{align*}
\sigma &= \frac{\partial \ln(K / L)}{\partial \ln(TMST_{L,K})} = \frac{d(K/L)/(K/L)}{d(TMST)/TMST} \ge 0
\end{align*}
$$

Cuanto mayor es `$\sigma$`, más plana es la isocuanta y mayor flexibilidad tiene la empresa para reemplazar un factor encarecido por otro. Las cuatro tecnologías clásicas abarcan todo el rango de `$\sigma$`:
1. **Tecnología lineal (sustitutos perfectos):** `$q = a K + b L$` , `$\sigma = \infty$`, isocuantas rectas con `$TMST = b/a$` constante.
2. **Tecnología de Leontief (proporciones fijas):** `$q = \min\{a K, b L\}$` , `$\sigma = 0$`, isocuantas en ángulo recto donde los factores deben combinarse exactamente en la proporción `$a K = b L$`.
3. **Cobb-Douglas:** `$q = A K^{\alpha} L^{\beta}$` , `$\sigma = 1$`, con `$TMST = \frac{\beta K}{\alpha L}$` independiente de la escala `$A$`.
4. **Función CES (Elasticidad de Sustitución Constante):** `$q = \left[a K^{\rho} + (1-a) L^{\rho}\right]^{\gamma/\rho}$` con `$\rho \le 1, \rho \neq 0$`, cuya elasticidad de sustitución es constante e igual a `$\sigma = \frac{1}{1 - \rho}$` (Arrow et al., 1961).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-18-isocuantas-y-elasticidad-sustitucion-light.svg" alt="Mapa de isocuantas, TMST y comparación de curvatura según elasticidad de sustitución" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-18-isocuantas-y-elasticidad-sustitucion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: mapa de isocuantas, TMST y comparación de curvatura según elasticidad de sustitución.</figcaption>
</figure>

## Rendimientos a escala y progreso tecnológico

Mientras la `$TMST$` estudia el intercambio de factores manteniendo `$q$` fijo, los **rendimientos a escala** evalúan cómo cambia la producción cuando todos los insumos aumentan simultáneamente en una misma proporción `$t > 1$` (Varian, 2014):

- **Rendimientos constantes a escala (RCE):** `$f(t K, t L) = t f(K, L)$`. Duplicar todos los insumos duplica exactamente la producción.
- **Rendimientos crecientes a escala (RCRE):** `$f(t K, t L) > t f(K, L)$`. Duplicar los insumos más que duplica el producto (economías de escala por especialización o geometría de planta).
- **Rendimientos decrecientes a escala (RDE):** `$f(t K, t L) < t f(K, L)$`. Duplicar los insumos genera menos del doble de producto (deseconomías por complejidad de coordinación).

Para una función homogénea de grado `$k$`, `$f(tK, tL) = t^k f(K, L)$`: si `$k = 1$` presenta RCE; si `$k > 1$`, RCRE; si `$k < 1$`, RDE. En el caso Cobb-Douglas `$q = A K^{\alpha} L^{\beta}$`, el grado de homogeneidad es exactamente `$\alpha + \beta$`.

Por último, el **progreso tecnológico** permite obtener mayor producción con los mismos insumos desplazando todas las isocuantas hacia el origen. En forma neutral de Hicks, `$q = A(t) f(K, L)$`, donde `$A(t)$` captura la Productividad Total de los Factores (PTF) empleada en contabilidad del crecimiento (Nicholson y Snyder, 2018).

> **Error común:** Suponer que si una función tiene rendimientos marginales decrecientes en cada factor , `$f_{LL} < 0, f_{KK} < 0$`, entonces tiene rendimientos decrecientes a escala. Por ejemplo, `$q = K^{0{,}5} L^{0{,}5}$` tiene rendimientos marginales decrecientes en cada factor por separado, pero presenta rendimientos **constantes** a escala , `$0{,}5 + 0{,}5 = 1$`.

## Mini-glosario

- **Isocuanta:** Curva que agrupa todas las combinaciones técnicamente eficientes de factores capaces de generar un mismo nivel de producción.
- **Tasa Marginal de Sustitución Técnica (TMST):** Pendiente absoluta de una isocuanta, igual al cociente de los productos marginales de ambos factores.
- **Elasticidad de sustitución:** Medida adimensional del grado de curvatura de una isocuanta que cuantifica la facilidad técnica para sustituir capital por trabajo.

> **Siguiente clase:** En la Clase 15 introduciremos los precios de los factores , `$w, r$`, para resolver el problema de minimización de costos, deducir la senda de expansión, las demandas condicionadas y el Lema de Shephard del productor.
