---
title: "Clase 14: Producción a Largo Plazo: Isocuantas, TMST y Escala"
course: "microeconomia-i"
order: 15
classType: "clase"
description: "Mapas de isocuantas, Tasa Marginal de Sustitución Técnica (TMST), elasticidad de sustitución, rendimientos a escala y progreso técnico."
math: true
unit: "Unidad 3: Teoría del Productor"
conceptos: ["Isocuanta", "TMST", "Elasticidad de sustitución", "Rendimientos a escala"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-13"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 13](/cursos/microeconomia-i/microeconomia-i-clase-13) mantuvimos fijo el capital $\bar{K}$. En el **largo plazo**, la firma puede redimensionar libremente planta, maquinaria y empleo, sustituyendo capital por trabajo según la tecnología disponible.

El análisis geométrico de esa sustitución técnica se articula mediante **isocuantas**, cuya curvatura y separación radial determinan tanto la flexibilidad ante cambios salariales como las economías de escala (Nicholson & Snyder, 2018; Varian, 2014).

## Definición de Variables y Supuestos

- $I(q_0) = \{(L, K) \in \mathbb{R}_+^2 : f(K, L) = q_0\}$: isocuanta de nivel $q_0$.
- $TMST_{L,K} = -\left.\frac{dK}{dL}\right|_{q_0} = \frac{PMg_L}{PMg_K}$: Tasa Marginal de Sustitución Técnica.
- $\sigma = \frac{\partial \ln(K/L)}{\partial \ln(TMST_{L,K})} \ge 0$: elasticidad de sustitución entre capital y trabajo.
- $t > 1$: factor de escalamiento proporcional de todos los insumos $(tK, tL)$.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Isocuantas, $TMST$ y Elasticidad de Sustitución ($\sigma$)

Diferenciando $f(K, L) = q_0$ ($dq = 0$) se obtiene $PMg_L dL + PMg_K dK = 0$, de donde $TMST_{L,K} = \frac{PMg_L}{PMg_K}$. Cuanto mayor es la **elasticidad de sustitución $\sigma$**, más fácil es reemplazar capital por trabajo sin perder producción (Arrow et al., 1961):

| Tecnología | Forma funcional $q = f(K, L)$ | $TMST_{L,K}$ | Elasticidad $\sigma$ |
| :--- | :--- | :--- | :--- |
| **Lineal** | $aK + bL$ | $b/a$ (constante) | $\sigma = \infty$ |
| **Cobb-Douglas** | $AK^\alpha L^\beta$ | $\frac{\beta K}{\alpha L}$ | $\sigma = 1$ |
| **CES** | $[aK^\rho + (1-a)L^\rho]^{\gamma/\rho}$ | $\frac{1-a}{a}\left(\frac{K}{L}\right)^{1-\rho}$ | $\sigma = \frac{1}{1-\rho}$ |
| **Leontief** | $\min\{aK, bL\}$ | No dif. en vértice ($aK = bL$) | $\sigma = 0$ |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/isocuantas-y-elasticidad-sustitucion-light.svg" alt="Panel doble: mapa de isocuantas convexas con tangente de TMST a la izquierda y comparación de curvatura (lineal, Cobb-Douglas, Leontief) a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/isocuantas-y-elasticidad-sustitucion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: mapa de isocuantas y curvatura según la elasticidad de sustitución σ.</figcaption>
</figure>

#### Ejemplo resuelto 1: Cálculo de $TMST$ y $\sigma$ en CES

Sea $q = (K^{0.5} + L^{0.5})^2$, una función CES con $\rho = 0.5$.
1. **Elasticidad de sustitución:** $\sigma = \frac{1}{1 - \rho} = \frac{1}{1 - 0.5} = 2 > 1$ (factores más sustituibles que en Cobb-Douglas).
2. **Tasa Marginal de Sustitución Técnica:** $TMST_{L,K} = \frac{L^{-0.5}}{K^{-0.5}} = \left(\frac{K}{L}\right)^{0.5}$. Si $K/L = 4$, entonces $TMST_{L,K} = 2$.

> **Intuición económica:** A diferencia de la $TMS$ del consumidor (que solo refleja un ordenamiento ordinal), la $TMST$ está ligada a niveles de producción cardinalmente medibles en unidades físicas y permite ahorrar capital al incorporar trabajo.

### Paso 2: Rendimientos a Escala y Progreso Tecnológico

Al multiplicar todos los insumos por $t > 1$:
- **Constantes (RCE):** $f(tK, tL) = tf(K, L)$ (isocuantas igualmente espaciadas sobre cualquier rayo).
- **Crecientes (RCRE):** $f(tK, tL) > tf(K, L)$ (isocuantas cada vez más juntas hacia afuera).
- **Decrecientes (RDE):** $f(tK, tL) < tf(K, L)$ (isocuantas cada vez más separadas).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/rendimientos-a-escala-light.svg" alt="Panel triple mostrando la separación radial de isocuantas q=2,4,6 bajo rendimientos constantes, crecientes y decrecientes a escala." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/rendimientos-a-escala-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: lectura radial de los rendimientos constantes, crecientes y decrecientes a escala.</figcaption>
</figure>

#### Ejemplo resuelto 2: Clasificación de escala en Cobb-Douglas

Para $q = 5 K^{0.4} L^{0.8}$, escalamos por $t > 1$:
$$
f(tK, tL) = 5(tK)^{0.4}(tL)^{0.8} = t^{0.4 + 0.8}\bigl(5K^{0.4}L^{0.8}\bigr) = t^{1.2} q > t q
$$
Como $\alpha + \beta = 1.2 > 1$, la tecnología exhibe **rendimientos crecientes a escala**. En cambio, cada factor por separado tiene rendimientos marginales decrecientes ($0.4 < 1$ y $0.8 < 1$).

> **Intuición económica:** El progreso tecnológico neutral de Hicks, $q = A(t)f(K, L)$, desplaza las isocuantas hacia el origen: una mejora organizacional o de ingeniería permite producir la misma cantidad $q_0$ con menos capital y menos trabajo.

> **Error común:** Creer que rendimientos marginales decrecientes en cada factor ($f_{LL} < 0, f_{KK} < 0$) implican rendimientos decrecientes a escala. Una función como $q = K^{0.5}L^{0.5}$ tiene productividad marginal decreciente en cada insumo, pero rendimientos **constantes** a escala ($0.5 + 0.5 = 1$).

> **Advertencia metodológica:** Nunca evalúes los rendimientos a escala multiplicando solo un factor por $t$; la definición exige escalar **todos** los insumos en la misma proporción $t > 1$.

## Mini-glosario

- **Isocuanta:** Curva de nivel que reúne las combinaciones eficientes de factores que generan un mismo volumen de producto.
- **Tasa Marginal de Sustitución Técnica (TMST):** Pendiente absoluta de la isocuanta, igual a $PMg_L / PMg_K$.
- **Elasticidad:** Medida adimensional; aquí $\sigma$ cuantifica la sensibilidad porcentual de $K/L$ ante cambios en la $TMST$.
- **Convexidad:** Propiedad geométrica de las isocuantas que garantiza una $TMST$ decreciente conforme aumenta $L$.

> **Siguiente paso:** En la [Clase 15: Minimización de Costos, Senda de Expansión y Dualidad](/cursos/microeconomia-i/microeconomia-i-clase-15) introducimos los precios de los factores $(w, r)$ para elegir la combinación más barata.
