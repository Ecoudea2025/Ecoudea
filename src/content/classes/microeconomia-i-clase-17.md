---
title: "Clase 17: Maximización del Beneficio, Hotelling y Demanda de Factores"
course: "microeconomia-i"
order: 18
classType: "clase"
description: "Maximización del beneficio a corto y largo plazo, rectas isobeneficio, Lema de Hotelling, Excedente del Productor y descomposición de demanda."
math: true
unit: "Unidad 3: Teoría del Productor"
conceptos: ["Beneficio económico", "Lema de Hotelling", "Isobeneficio", "Excedente del productor"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-16"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 16](/cursos/microeconomia-i/microeconomia-i-clase-16) derivamos las curvas de costos para un volumen dado $q$. Ahora cerramos la **Unidad 3** determinando qué nivel de producción $q^*$ y qué contratación de factores $(L^*, K^*)$ maximizan el **beneficio económico** dado el precio de venta $p$.

Al igual que la dualidad en el consumidor, la función de beneficios y el Lema de Hotelling permiten deducir de forma directa la oferta de la empresa y probar que no existe paradoja de Giffen para insumos (Varian, 2014; Mas-Colell et al., 1995).

## Definición de Variables y Supuestos

- $p, w, r > 0$: precios competitivos del producto final, del trabajo y del capital.
- $\Pi(L, K) = p f(K, L) - wL - rK$: beneficio económico total.
- $L(p, w, r), K(p, w, r)$ y $q(p, w, r)$: demandas no condicionadas de factores y función de oferta.
- $\Pi(p, w, r)$: función de beneficios máximos (homogénea de grado $1$ y convexa en precios).
- $EP = pq - CV(q) = \Pi + CF$: Excedente del Productor en el corto plazo.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Condiciones de Optimalidad y Rectas Isobeneficio

Maximizando $\Pi(L, K) = pf(K, L) - wL - rK$, las CPO interiores igualan el **valor del producto marginal** de cada factor con su precio (Nicholson & Snyder, 2018):

$$
p \cdot PMg_L = w, \qquad p \cdot PMg_K = r \tag{MIC1-17.1}
$$

Las CSO exigen concavidad estricta ($f_{LL} < 0, f_{KK} < 0, f_{KK}f_{LL} - f_{KL}^2 > 0$). Con rendimientos constantes a escala, el determinante hessiano es nulo y $\Pi^* = 0$ en competencia perfecta. En el corto plazo ($K = \bar{K}$), la **recta isobeneficio** $q = \frac{\Pi + r\bar{K}}{p} + \frac{w}{p}L$ alcanza su máximo intercepto al ser tangente a $q = f(\bar{K}, L)$ con pendiente $PMg_L = w/p$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/maximizacion-beneficio-cp-light.svg" alt="Frontera de producción q = 4√L tangente a la recta isobeneficio máxima en (L*=4, q*=8) donde PMgL = w/p." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/maximizacion-beneficio-cp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: maximización del beneficio de corto plazo mediante rectas isobeneficio tangentes.</figcaption>
</figure>

#### Ejemplo resuelto 1: Óptimo de corto plazo con isobeneficio

Sea $q = 4\sqrt{L}$ con $p = 10$, $w = 10$ y $CF = r\bar{K} = 20$.
1. **CPO ($PMg_L = w/p$):** $PMg_L = \frac{2}{\sqrt{L}} = \frac{10}{10} = 1 \implies L^* = 4$ y $q^* = 4\sqrt{4} = 8$.
2. **Beneficio y Excedente:** $\Pi^* = 10(8) - 10(4) - 20 = 20$, mientras que $EP = 80 - 40 = 40 = \Pi^* + CF$.

> **Intuición económica:** La condición $p \cdot PMg_L = w$ indica que la firma contrata trabajadores hasta que el ingreso generado por el último trabajador iguala exactamente su salario; antes de ese punto conviene contratar más.

### Paso 2: Lema de Hotelling y Demanda de Factores

Por el Teorema de la Envolvente aplicado a $\Pi(p, w, r)$, se obtiene el **Lema de Hotelling** (Mas-Colell et al., 1995):

$$
\frac{\partial \Pi}{\partial p} = q(p, w, r), \qquad \frac{\partial \Pi}{\partial w} = -L(p, w, r), \qquad \frac{\partial \Pi}{\partial r} = -K(p, w, r) \tag{MIC1-17.2}
$$

Como $\Pi(p, w, r)$ es **convexa** en precios, $\frac{\partial q}{\partial p} = \frac{\partial^2 \Pi}{\partial p^2} \ge 0$ (la oferta no decrece con el precio) y $\frac{\partial L}{\partial w} = -\frac{\partial^2 \Pi}{\partial w^2} \le 0$ (**no hay paradoja de Giffen para factores**).

#### Ejemplo resuelto 2: Lema de Hotelling en función de beneficios

Suponga que $\Pi(p, w) = \frac{p^2}{4w}$. Por Hotelling:
- Oferta del producto: $q(p, w) = \frac{\partial \Pi}{\partial p} = \frac{p}{2w}$ (creciente en $p$).
- Demanda de trabajo: $L(p, w) = -\frac{\partial \Pi}{\partial w} = \frac{p^2}{4w^2}$ (decreciente en $w$).

### Paso 3: Descomposición de Demanda de Factores y Regla de Lerner

Cuando cae el salario $w$, el empleo $L(p, w, r)$ aumenta por dos canales (Nicholson & Snyder, 2018): el **efecto sustitución técnico** (sobre la isocuanta $q_0$) y el **efecto producción o escala** (la caída de costos expande la producción óptima a $q_1 > q_0$):

$$
\frac{\partial L(p, w, r)}{\partial w} = \left.\frac{\partial L^c}{\partial w}\right|_{q_0} + \frac{\partial L^c}{\partial q}\frac{\partial q}{\partial w} \le 0 \tag{MIC1-17.3}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/descomposicion-demanda-factor-light.svg" alt="Movimiento A->B sobre la isocuanta q0 (efecto sustitución técnico) y B->C hacia q1 (efecto producción) al bajar el salario w." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/descomposicion-demanda-factor-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición de la demanda de trabajo en efecto sustitución técnico y efecto producción.</figcaption>
</figure>

Si la empresa tiene poder de mercado ($p(q)$ decreciente), $IMg = CMg$ conduce al **índice de Lerner**: $\frac{p - CMg}{p} = -\frac{1}{\epsilon_{q,p}}$. En competencia perfecta ($\epsilon_{q,p} \to -\infty$), se reduce a $p = CMg$.

| Concepto | Corto plazo ($K = \bar{K}$) | Largo plazo ($K, L$ variables) |
| :--- | :--- | :--- |
| **Beneficio vs. EP** | $EP = \Pi + CF$ | $EP = \Pi$ (pues $CF = 0$) |
| **Escala con RCE** | Hay óptimo finito por $\bar{K}$ fijo | $\Pi^* = 0$, tamaño individual indeterminado |
| **Curva de oferta** | $\partial q / \partial p \ge 0$ | $\partial q / \partial p \ge 0$ (más elástica) |

> **Intuición económica:** Aunque un factor sea inferior en la senda de expansión (efecto producción negativo), en maximización del beneficio el efecto sustitución técnico siempre domina y la demanda no condicionada del factor tiene pendiente negativa.

> **Error común:** Confundir el beneficio económico $\Pi = pq - CV - CF$ con el Excedente del Productor $EP = pq - CV$. En el corto plazo, $EP$ supera a $\Pi$ en el monto del costo fijo $CF$.

> **Advertencia metodológica:** Nunca apliques maximización de beneficio sin restricciones con tecnología de rendimientos constantes a escala tomando $p$ como dado; en ese caso el hessiano es singular y debes pasar al equilibrio competitivo de la industria.

## Mini-glosario

- **Beneficio económico:** Ingreso total menos todos los costos económicos (explícitos e implícitos).
- **Lema de Hotelling:** Resultado de envolvente que recupera la oferta y las demandas de factores derivando $\Pi(p, w, r)$.
- **Excedente del productor:** Diferencia entre ingresos totales y costos variables ($pq - CV$).
- **Elasticidad:** Aquí $\epsilon_{q,p}$ determina el margen precio-costo en el índice de Lerner.

> **Siguiente paso:** Antes de pasar a la Unidad 4, consolida la Teoría del Productor en la [Práctica 02: Producción, Costos y Beneficios](/cursos/microeconomia-i/microeconomia-i-practica-02) o continúa con la [Clase 18: La Empresa Competitiva y la Oferta de la Industria](/cursos/microeconomia-i/microeconomia-i-clase-18).
