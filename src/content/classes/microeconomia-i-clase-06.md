---
title: "Clase 06: Función de Utilidad Ordinal y Familias Funcionales"
course: "microeconomia-i"
order: 6
classType: "clase"
description: "Utilidad ordinal, invariancia ante transformaciones monótonas crecientes, utilidad marginal y familias Cobb-Douglas, Leontief, lineal, cuasilineal y CES."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Utilidad ordinal", "Transformación monótona", "Cobb-Douglas", "Preferencias cuasilineales"]
bibliography: "../../referencias.bib"
bloom: "recordar, entender, aplicar"
prerequisites: "microeconomia-i-clase-05"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 05](/cursos/microeconomia-i/microeconomia-i-clase-05) definimos las preferencias mediante la relación $\succsim$ y sus axiomas. Ahora traducimos ese ordenamiento a una **función de utilidad** numérica que permite usar cálculo diferencial para hallar demandas.

El Teorema de Representación de Debreu garantiza que si las preferencias son completas, transitivas y continuas, existe una función continua $U: X \to \mathbb{R}$ tal que $x \succsim y \iff U(x) \ge U(y)$ (Mas-Colell et al., 1995).

## Definición de Variables y Supuestos

- $U(x_1, x_2)$: función de utilidad ordinal ($x \succsim y \iff U(x) \ge U(y)$).
- $f(U)$: transformación monótona estrictamente creciente ($f'(U) > 0$).
- $UMg_i = \frac{\partial U}{\partial x_i}$: utilidad marginal respecto al bien $i$.
- $\alpha, \beta, a, b > 0$ y $\rho \le 1$ ($\rho \ne 0$): parámetros tecnológicos o de gusto en cada familia.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Utilidad Ordinal y Transformaciones Monótonas

Bajo certidumbre, la utilidad es estrictamente **ordinal**, no cardinal: el número $U(x)$ solo ordena cestas, no mide unidades psicológicas absolutas (Varian, 2014). Si $f'(u) > 0$, la función compuesta $V(x_1, x_2) = f(U(x_1, x_2))$ preserva el mismo ordenamiento y la misma $TMS$:

$$
TMS_{1,2}^V = \frac{\partial V / \partial x_1}{\partial V / \partial x_2} = \frac{f'(U)\,UMg_1}{f'(U)\,UMg_2} = \frac{UMg_1}{UMg_2} = TMS_{1,2}^U \tag{MIC1-6.1}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/transformacion-monotona-invariancia-light.svg" alt="Comparación de U(x1,x2)=x1*x2 y su transformación monótona V=ln(U) mostrando curvas de indiferencia idénticas y misma TMS=2.25 en (4,9)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/transformacion-monotona-invariancia-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: invariancia geométrica del mapa de indiferencia y la TMS ante una transformación monótona creciente.</figcaption>
</figure>

#### Ejemplo resuelto 1: Invariancia de la $TMS$ bajo logaritmos

Considere $U(x_1, x_2) = x_1^{0.4} x_2^{0.6}$ y su transformación monótona creciente $V = \ln U = 0.4 \ln x_1 + 0.6 \ln x_2$.
- Con $U$: $TMS = \frac{0.4 x_1^{-0.6} x_2^{0.6}}{0.6 x_1^{0.4} x_2^{-0.4}} = \frac{2}{3}\frac{x_2}{x_1}$.
- Con $V$: $TMS = \frac{0.4/x_1}{0.6/x_2} = \frac{2}{3}\frac{x_2}{x_1}$. Ambas producen exactamente las mismas elecciones óptimas.

> **Intuición económica:** Aunque $UMg_1$ y $UMg_2$ cambian tras aplicar una transformación monótona, su cociente ($TMS$) mide cuántos bienes reales sacrifica el consumidor por otro bien, una magnitud observable e invariante.

### Paso 2: Las Cinco Familias Funcionales Fundamentales

| Familia funcional | Fórmula $U(x_1, x_2)$ | $TMS_{1,2}$ | Sustituibilidad ($\sigma$) |
| :--- | :--- | :--- | :--- |
| **Sustitutos perfectos** | $a x_1 + b x_2$ | $a/b$ (constante) | $\sigma = \infty$ |
| **Complementos perfectos** | $\min\{a x_1, b x_2\}$ | No dif. en vértice ($a x_1 = b x_2$) | $\sigma = 0$ |
| **Cobb-Douglas** | $A x_1^\alpha x_2^\beta$ | $\frac{\alpha}{\beta}\frac{x_2}{x_1}$ | $\sigma = 1$ |
| **Cuasilineal** | $v(x_1) + x_2$ ($v'>0, v''<0$) | $v'(x_1)$ (independiente de $x_2$) | Variable |
| **CES** | $[a x_1^\rho + (1-a)x_2^\rho]^{1/\rho}$ | $\frac{a}{1-a}\left(\frac{x_2}{x_1}\right)^{1-\rho}$ | $\sigma = \frac{1}{1 - \rho}$ |

La familia CES (Elasticidad de Sustitución Constante) unifica los casos extremos: $\rho \to 1$ reproduce sustitutos perfectos, $\rho \to 0$ converge a Cobb-Douglas y $\rho \to -\infty$ converge a Leontief (Arrow et al., 1961).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/familias-utilidad-light.svg" alt="Cuadrícula 2x2 con mapas de indiferencia para Cobb-Douglas, sustitutos perfectos, complementos perfectos de Leontief y preferencias cuasilineales." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/familias-utilidad-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comparación geométrica de las cuatro familias de utilidad más frecuentes en microeconomía.</figcaption>
</figure>

#### Ejemplo resuelto 2: Cálculo de $TMS$ en preferencias cuasilineales

Sea $U(x_1, x_2) = 4\sqrt{x_1} + x_2$. Sus utilidades marginales son $UMg_1 = \frac{2}{\sqrt{x_1}}$ y $UMg_2 = 1$, luego $TMS_{1,2} = \frac{2}{\sqrt{x_1}}$. Observe que la $TMS$ no depende de $x_2$: todas las curvas de indiferencia son copias desplazadas verticalmente.

> **Intuición económica:** En las preferencias cuasilineales, si el consumidor tiene suficiente ingreso para comprar ambos bienes, todo ingreso adicional se destina íntegramente al bien $2$ (bien compuesto), anulando el efecto ingreso sobre $x_1$.

> **Error común:** Aplicar derivadas parciales a una función de Leontief $\min\{a x_1, b x_2\}$ para igualar $TMS = p_1/p_2$. En los tramos rectos la pendiente es cero o infinita, y en el vértice no es diferenciable; el óptimo siempre se encuentra igualando $a x_1 = b x_2$.

> **Advertencia metodológica:** Una transformación monótona **decreciente** (como multiplicar $U$ por $-1$) invierte las preferencias y transforma máximos en mínimos; verifica siempre que $f'(u) > 0$ en todo el dominio relevante.

## Mini-glosario

- **Utilidad:** Función numérica ordinal que asigna un valor real a cada cesta preservando el ordenamiento de preferencias.
- **Transformación monótona:** Función estrictamente creciente aplicada sobre $U$ que conserva intactas las curvas de indiferencia.
- **Homoteticidad:** Propiedad de Cobb-Douglas, lineales, Leontief y CES por la cual la $TMS$ depende solo del cociente $x_2/x_1$.
- **Convexidad:** Propiedad geométrica reflejada en $TMS$ decreciente o no creciente a lo largo de la curva de indiferencia.

> **Siguiente paso:** En la [Clase 07: Problema de Maximización de la Utilidad y Demanda Marshalliana](/cursos/microeconomia-i/microeconomia-i-clase-07) combinamos presupuesto y preferencias para hallar cestas óptimas interiores, de esquina y en vértices.
