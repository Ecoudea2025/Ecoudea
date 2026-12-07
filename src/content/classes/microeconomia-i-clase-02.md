---
title: "Clase 02: Herramientas Matemáticas para la Optimización"
course: "microeconomia-i"
order: 2
classType: "clase"
description: "Optimización libre y restringida con multiplicadores de Lagrange, Teorema de la Envolvente, concavidad, cuasicóncavidad y homogeneidad."
math: true
unit: "Unidad 1: Introducción a la Microeconomía"
conceptos: ["Lagrangiano", "Teorema de la Envolvente", "Convexidad", "Homoteticidad"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-01"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 01](/cursos/microeconomia-i/microeconomia-i-clase-01) establecimos que los modelos microeconómicos descansan en los principios de **optimización** y **equilibrio**. Ahora traducimos el principio de optimización al lenguaje operativo del cálculo diferencial para resolver decisiones bajo escasez.

Consumidores y empresas eligen cestas o insumos maximizando un objetivo sujeto a restricciones presupuestarias o tecnológicas (Nicholson & Snyder, 2018). Dominar el método de Lagrange, el Teorema de la Envolvente y la geometría de la concavidad permite derivar demandas, costos y estática comparativa sin tropiezos algebraicos.

## Definición de Variables y Supuestos

- $x = (x_1, x_2) \in \mathbb{R}^2$: vector de variables de elección, diferenciable en el dominio de trabajo.
- $f(x_1, x_2)$: función objetivo (utilidad o beneficio), de clase $C^2$.
- $g(x_1, x_2) = c$: restricción de igualdad con parámetro exógeno $c \in \mathbb{R}$.
- $\lambda \in \mathbb{R}$: multiplicador de Lagrange o **precio sombra** de la restricción.
- $V(a) = \max_x f(x, a)$: función valor óptimo respecto al parámetro exógeno $a$.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Optimización Sin Restricciones (CPO y CSO)

Para maximizar una función diferenciable $f(x)$ en una variable sin restricciones, la **condición necesaria de primer orden (CPO)** exige $f'(x^*) = 0$, mientras que la **condición suficiente de segundo orden (CSO)** exige $f''(x^*) < 0$. En dos variables, un máximo local requiere $f_1 = f_2 = 0$ y una matriz hessiana definida negativa:

$$
f_{11} < 0, \qquad f_{22} < 0, \qquad f_{11}f_{22} - f_{12}^2 > 0 \tag{MIC1-2.1}
$$

> **Intuición económica:** La CPO iguala el beneficio marginal al costo marginal de la última unidad, anulando la ganancia neta adicional. La CSO garantiza que, más allá de $x^*$, el beneficio marginal cae por debajo del costo marginal, evitando confundir un máximo con un mínimo.

#### Ejemplo resuelto 1: Beneficio cuadrático libre

Una firma enfrenta la función de beneficio $\Pi(q) = 40q - 2q^2 - 50$. Halle el nivel óptimo de producción y verifique la CSO.

1. **CPO:** $\Pi'(q) = 40 - 4q = 0 \implies q^* = 10$.
2. **CSO:** $\Pi''(q) = -4 < 0$, confirmando que $q^* = 10$ es máximo global con beneficio $\Pi(10) = 400 - 200 - 50 = 150$.

### Paso 2: Optimización con Restricciones y Método de Lagrange

Para maximizar $f(x_1, x_2)$ sujeto a $g(x_1, x_2) = c$, formamos el **lagrangiano** (Nicholson & Snyder, 2018):

$$
\mathcal{L}(x_1, x_2, \lambda) = f(x_1, x_2) + \lambda \bigl(c - g(x_1, x_2)\bigr) \tag{MIC1-2.2}
$$

Sus condiciones de primer orden son:

$$
\begin{align*}
\frac{\partial \mathcal{L}}{\partial x_1} &= f_1 - \lambda g_1 = 0 \\
\frac{\partial \mathcal{L}}{\partial x_2} &= f_2 - \lambda g_2 = 0 \\
\frac{\partial \mathcal{L}}{\partial \lambda} &= c - g(x_1, x_2) = 0
\end{align*} \tag{MIC1-2.3}
$$

Dividiendo las dos primeras ecuaciones (siempre que $f_2, g_2 \ne 0$) se elimina $\lambda$ y resulta la **condición de tangencia**: $\frac{f_1}{f_2} = \frac{g_1}{g_2}$. Asimismo, $\lambda^* = \frac{f_1}{g_1} = \frac{f_2}{g_2}$ mide el **precio sombra**: la variación marginal del valor óptimo al relajar la restricción $c$ en una unidad.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/optimizacion-restriccion-light.svg" alt="Curvas de nivel de f(x1,x2)=x1*x2 tangentes a la restricción lineal x1+x2=10 en el punto óptimo (5,5)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/optimizacion-restriccion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: condición geométrica de tangencia entre curva de nivel óptima y restricción lineal.</figcaption>
</figure>

#### Ejemplo resuelto 2: Lagrangiano completo con precio sombra

Maximice $f(x_1, x_2) = x_1 x_2$ sujeto a $x_1 + x_2 = 10$.

1. **Lagrangiano:** $\mathcal{L} = x_1 x_2 + \lambda(10 - x_1 - x_2)$.
2. **CPO:**
   - $\mathcal{L}_{x_1} = x_2 - \lambda = 0 \implies x_2 = \lambda$
   - $\mathcal{L}_{x_2} = x_1 - \lambda = 0 \implies x_1 = \lambda$
   - $\mathcal{L}_{\lambda} = 10 - x_1 - x_2 = 0$
3. **Solución:** Igualando $x_1 = x_2$ en la restricción: $2x_1 = 10 \implies x_1^* = 5,\; x_2^* = 5$, $\lambda^* = 5$ y $f^* = 25$. Si $c$ sube de $10$ a $11$, el valor óptimo aumenta aproximadamente en $\lambda^* = 5$ unidades.

### Paso 3: El Teorema de la Envolvente

Si $V(a) = \max_x f(x, a)$ y $x^*(a)$ satisface $f_x(x^*(a), a) = 0$, la regla de la cadena entrega el **Teorema de la Envolvente** (Mas-Colell et al., 1995):

$$
\frac{dV(a)}{da} = \underbrace{\frac{\partial f}{\partial x}}_{=\,0}\frac{dx^*}{da} + \frac{\partial f}{\partial a} = \left.\frac{\partial f(x, a)}{\partial a}\right|_{x = x^*(a)} \tag{MIC1-2.4}
$$

En problemas con restricción, $\frac{dV(c)}{dc} = \left.\frac{\partial \mathcal{L}}{\partial c}\right|_{(x^*, \lambda^*)} = \lambda^*$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/optimizacion-envolvente-light.svg" alt="Panel doble con familia de funciones f(x,a) a la izquierda y su función valor envolvente V(a) a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/optimizacion-envolvente-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: estática comparativa de la función valor mediante el Teorema de la Envolvente.</figcaption>
</figure>

> **Error común:** Derivar primero $x^*(a)$ y sumar el término indirecto al aplicar el Teorema de la Envolvente. Como $x^*(a)$ anula la derivada parcial respecto a $x$, todo efecto indirecto de primer orden sobre $x^*$ se cancela y solo sobrevive el efecto directo del parámetro.

> **Advertencia metodológica:** El Teorema de la Envolvente solo es válido en soluciones **interiores** diferenciables donde $f_x(x^*, a) = 0$. En soluciones de esquina, el valor marginal debe evaluarse directamente sobre la frontera activa.

#### Ejemplo resuelto 3: Verificación directa de la envolvente

Sea $f(x, a) = -(x - a)^2 + 2a + 1$.
1. **Solución óptima:** $f_x = -2(x - a) = 0 \implies x^*(a) = a$.
2. **Función valor:** $V(a) = -(a - a)^2 + 2a + 1 = 2a + 1$, luego $\frac{dV}{da} = 2$.
3. **Por Envolvente:** $\left.\frac{\partial f}{\partial a}\right|_{x=a} = \left.2(x - a) + 2\right|_{x=a} = 2$, coincidiendo exactamente.

### Paso 4: Concavidad, Cuasicóncavidad, Homogeneidad y Homoteticidad

| Propiedad | Definición formal | Relevancia en microeconomía |
| :--- | :--- | :--- |
| **Concavidad** | $f(tx + (1-t)y) \ge tf(x) + (1-t)f(y)$ | Todo punto estacionario es máximo global |
| **Cuasicóncavidad** | Contornos superiores $\{x : f(x) \ge k\}$ convexos | Caracteriza preferencias convexas; se preserva bajo $h(f)$ |
| **Homogeneidad grado $k$** | $f(tx_1, tx_2) = t^k f(x_1, x_2)$ para $t > 0$ | Teorema de Euler: $x_1 f_1 + x_2 f_2 = k f$; rendimientos |
| **Homoteticidad** | $h(f(x_1, x_2))$ con $h'>0$ y $f$ homogénea | $TMS$ constante a lo largo de rayos desde el origen |

> **Intuición económica:** Las demandas marshallianas son homogéneas de grado $0$ en precios e ingreso: si todos los precios y el ingreso nominal se duplican a la vez (inflación pura sin ilusiones monetarias), las cantidades reales elegidas permanecen inalteradas.

## Mini-glosario

- **Lagrangiano:** Función auxiliar que incorpora restricciones multiplicadas por precios sombra para resolver óptimos restringidos.
- **Equilibrio:** Estado de compatibilidad mutua donde ningún agente tiene incentivos para cambiar su elección.
- **Utilidad:** Representación numérica de las preferencias empleada como función objetivo del consumidor.
- **Convexidad:** Propiedad de un conjunto que contiene íntegramente el segmento que une cualquier par de sus puntos.
- **Homoteticidad:** Propiedad de funciones cuyas curvas de nivel son expansiones radiales proporcionales desde el origen.

> **Siguiente paso:** En la [Clase 03: Restricción Presupuestaria y Estática Comparativa](/cursos/microeconomia-i/microeconomia-i-clase-03) iniciamos la **Unidad 2 (Teoría del Consumidor)** aplicando la geometría del plano al conjunto de cestas asequibles.
