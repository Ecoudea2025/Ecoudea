---
title: "Clase 10B: Coordenadas Polares y Aplicaciones a Probabilidad y Economía"
course: "matematicas-iii"
order: 15
classType: "clase"
description: "Cambio de variables a coordenadas polares con jacobiano r, áreas y volúmenes polares, densidad de probabilidad conjunta y economía espacial urbana."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-iii-10a"
math: true
interactive: true
unit: "Unidad 4: Cálculo Integral en Varias Variables"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 10A](/cursos/matematicas-iii/matematicas-iii-10a-clase-10a-integrales-iteradas-fubini-e-inversion-del-orden) evaluamos integrales dobles en coordenadas cartesianas. Ahora cerramos el curso transformando integrales sobre discos, anillos y sectores circulares mediante **coordenadas polares**, y conectando la integral doble con la probabilidad conjunta y la economía espacial (Zill & Wright, Sec. 14.5).

Cuando una región tiene simetría circular (`$x^2 + y^2 \le R^2$`) o el integrando depende de la distancia al origen (`$e^{-(x^2+y^2)}$`), las coordenadas cartesianas generan raíces cuadradas incómodas que desaparecen al pasar a `$(r, \theta)$`.

## Definición de Variables y Supuestos

- Transformación polar: `$x = r\cos\theta$`, `$y = r\sin\theta$`, con `$x^2 + y^2 = r^2$` y `$r \ge 0$`.
- Diferencial de área polar (jacobiano `$r$`): `$dA = r\,dr\,d\theta$`.
- `$f_{X,Y}(x, y) \ge 0$`: función de densidad de probabilidad conjunta tal que `$\iint_{\mathbb{R}^2} f_{X,Y}(x, y)\,dA = 1$`.

## Desarrollo Analítico y Visual

### Paso 1: Cambio a Coordenadas Polares y Jacobiano `$r$`

Un rectángulo polar infinitesimal de grosor `$\Delta r$` y abertura angular `$\Delta\theta$` tiene longitud de arco `$r\Delta\theta$`, por lo que su área es `$\Delta A \approx r\,\Delta r\,\Delta\theta$`. Así, sobre una región polar `$R = \{(r, \theta) : \alpha \le \theta \le \beta, \; h_1(\theta) \le r \le h_2(\theta)\}$`:

$$
\iint_R f(x, y)\,dA = \int_\alpha^\beta \int_{h_1(\theta)}^{h_2(\theta)} f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta.
$$

**Ejemplo resuelto 1 (sector polar):** Evaluar `$\iint_R (x + y)\,dA$` donde `$R$` es la región del primer cuadrante acotada por `$x = 0$`, `$y = x$` y `$x^2 + y^2 = 8$` (Zill & Wright, Fig. 14.5.4).

1. **Límites polares:** la recta `$y = x$` corresponde a `$\theta = \frac{\pi}{4}$`, el eje `$y$` positivo a `$\theta = \frac{\pi}{2}$`, y el círculo `$x^2 + y^2 = 8$` a `$r = \sqrt{8}$`.
2. **Evaluación con el factor `$r$`:**
   $$
   \begin{align*}
   \int_{\pi/4}^{\pi/2} \int_0^{\sqrt{8}} (r\cos\theta + r\sin\theta)\,r\,dr\,d\theta &= \left(\int_{\pi/4}^{\pi/2} (\cos\theta + \sin\theta)\,d\theta\right)\left(\int_0^{\sqrt{8}} r^2\,dr\right) \\
   &= \big[\sin\theta - \cos\theta\big]_{\pi/4}^{\pi/2} \cdot \left[\frac{r^3}{3}\right]_0^{\sqrt{8}} \\
   &= (1 - 0) \cdot \frac{16\sqrt{2}}{3} = \frac{16\sqrt{2}}{3}.
   \end{align*}
   $$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c10-region-polar-light.svg" alt="Sector polar definido por 0 <= r <= sqrt(8) y pi/4 <= theta <= pi/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c10-region-polar-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: sector polar R definido por 0 ≤ r ≤ √8 y π/4 ≤ θ ≤ π/2 con malla radial y diferencial de área r dr dθ.</figcaption>
</figure>

> **Error común:** Olvidar el factor jacobiano `$r$` al escribir `$dr\,d\theta$`. Sin ese factor, los términos `$\int r\,dr$` tienen una potencia menos y el resultado geométrico o probabilístico es erróneo.

### Paso 2: Densidad de Probabilidad Conjunta y Valor Esperado

Si `$(X, Y)$` es un vector aleatorio continuo con densidad conjunta `$f_{X,Y}(x, y)$`:
- **Probabilidad de un evento `$A \subset \mathbb{R}^2$`:** `$P((X, Y) \in A) = \iint_A f_{X,Y}(x, y)\,dA$`.
- **Valor esperado de `$g(X, Y)$`:** `$E[g(X, Y)] = \iint_{\mathbb{R}^2} g(x, y) f_{X,Y}(x, y)\,dA$`.

**Ejemplo resuelto 2 (probabilidad conjunta sobre triángulo):** Sea `$f_{X,Y}(x, y) = c(x + 2y)$` sobre el triángulo `$0 \le x \le 1$`, `$0 \le y \le 1 - x$` (y `0` fuera). Hallar la constante `$c$` y calcular `$P(Y \le 0.5)$`.

1. **Normalización (`$\iint f = 1$`):**
   $$
   \begin{align*}
   \int_0^1 \int_0^{1-x} (x + 2y)\,dy\,dx &= \int_0^1 \big[xy + y^2\big]_0^{1-x}\,dx = \int_0^1 \big(x(1 - x) + (1 - x)^2\big)\,dx \\
   &= \int_0^1 (1 - x)\,dx = \frac{1}{2}.
   \end{align*}
   $$
   Como `$c \cdot \frac{1}{2} = 1$`, concluimos que `$c = 2$`, luego `$f_{X,Y}(x, y) = 2(x + 2y)$`.
2. **Cálculo de `$P(Y \le 0.5)$` (usando el complemento `$Y > 0.5$`):**
   Para `$Y > 0.5$`, `$y \in [0.5, 1]$` y `$0 \le x \le 1 - y$`:
   $$
   \begin{align*}
   P(Y > 0.5) &= 2 \int_{0.5}^1 \int_0^{1-y} (x + 2y)\,dx\,dy = 2 \int_{0.5}^1 \left[\frac{(1-y)^2}{2} + 2y(1-y)\right]\,dy \\
   &= \int_{0.5}^1 (1 + 2y - 3y^2)\,dy = \big[y + y^2 - y^3\big]_{0.5}^1 = 1 - \left(\frac{1}{2} + \frac{1}{4} - \frac{1}{8}\right) = \frac{3}{8}.
   \end{align*}
   $$
   Por complemento, `$P(Y \le 0.5) = 1 - \frac{3}{8} = \frac{5}{8} = 0.625$`.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-iii/c10b-probabilidad-conjunta-light.svg" alt="Región triangular 0 <= x+y <= 1 sombreando el evento Y <= 0.5." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-iii/c10b-probabilidad-conjunta-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: soporte triangular 0 ≤ x + y ≤ 1 de la densidad conjunta f(x, y), destacando la región del evento Y ≤ 0.5.</figcaption>
</figure>

### Paso 3: Economía Espacial Urbana (Población Agregada)

En economía urbana monocéntrica (Alonso-Muth-Mills), la densidad poblacional decae exponencialmente desde el distrito financiero central: `$\delta(r) = \delta_0 e^{-kr}$`, donde `$r = \sqrt{x^2 + y^2}$`. La población total dentro de un radio `$R$` es:

$$
P(R) = \int_0^{2\pi} \int_0^R \delta_0 e^{-kr}\,r\,dr\,d\theta = 2\pi \delta_0 \left[\frac{1 - (1 + kR)e^{-kR}}{k^2}\right],
$$

evaluada mediante **integración por partes** (Clase 01) sobre `$r e^{-kr}$`, cerrando el puente entre las técnicas de integración univariables y el cálculo multivariable.

> **Intuición económica:** Cuando el costo del transporte urbano disminuye (`$k$` baja), la densidad se aplana y el área metropolitana se expande radialmente, aumentando la población total en los anillos periféricos gracias al factor geométrico `$2\pi r$`.

### Simulador Interactivo: Integrales Dobles y Regiones Polares

Explora el cambio de límites de integración en regiones Tipo I/II y el cálculo de volúmenes en coordenadas polares:

<eco-lab model="integrales-dobles-regiones" layout="3"></eco-lab>

## Mini-glosario

- **Jacobiano polar (`$r$`)**: factor geométrico de escala en `$dA = r\,dr\,d\theta$` que compensa el ensanchamiento de los arcos circulares al alejarse del origen.
- **Densidad conjunta**: función no negativa `$f_{X,Y}(x, y)$` cuya integral doble sobre cualquier región entrega la probabilidad de que el par aleatorio caiga en ella.

> **Siguiente paso:** Pon a prueba todo el curso en las prácticas de parcial, comenzando por la [Práctica 01: Parcial 1 — Técnicas de Integración](/cursos/matematicas-iii/matematicas-iii-11-practica-01-parcial-1-tecnicas-de-integracion).
