---
title: "Clase 05: Equilibrio Walrasiano, Ley de Walras y Teoremas"
course: "microeconomia-ii"
order: 5
classType: "clase"
description: "Demandas brutas y netas, demostración algebraica de la Ley de Walras, teorema de punto fijo de Brouwer y los dos Teoremas del Bienestar."
math: true
interactive: true
unit: "Unidad 1: Equilibrio General"
bloom: [entender, aplicar, analizar]
conceptos: ["Ley de Walras", "Demanda neta", "Teoremas del bienestar"]
---

## De la planificación sin precios al equilibrio competitivo

> **Conexión previa:** En la [Clase 04](/cursos/microeconomia-ii/microeconomia-ii-04-clase-04-edgeworth-pareto "Recorderis: Clase 04: Caja de Edgeworth, Pareto y Curva de Contrato") un planificador encontraba la curva de contrato igualando `$RMS_A = RMS_B$`. En una economía de mercado no existe tal planificador: cada agente parte de una dotación inicial `$\boldsymbol{\omega}^i = (\omega_x^i, \omega_y^i)$`, observa precios `$(P_x, P_y)$` y maximiza su propia utilidad.

Cuando existen precios positivos `$P_x > 0$` y `$P_y > 0$`, la riqueza monetaria de cada consumidor `$i$` no es un número exógeno fijo, sino el valor de mercado de su dotación inicial:

$$
\begin{aligned}
M_i(\mathbf{P}) = P_x \omega_x^i + P_y \omega_y^i
\end{aligned}
$$

Al maximizar su utilidad sujeto a `$P_x x_i + P_y y_i \le M_i(\mathbf{P})$`, cada consumidor genera sus **demandas brutas** `$X_j^i(\mathbf{P})$` (cantidad total que desea consumir del bien `$j$`, respectivamente) y sus **demandas netas** o excesos de demanda individuales:

$$
\begin{aligned}
Z_j^i(\mathbf{P}) = X_j^i(\mathbf{P}) - \omega_j^i
\end{aligned}
$$

Si `$Z_j^i > 0$`, el agente es comprador neto del bien `$j$`; si `$Z_j^i < 0$`, es vendedor neto. Sumando sobre todos los agentes obtenemos el **exceso de demanda agregado** `$Z_j(\mathbf{P}) = \sum_i Z_j^i(\mathbf{P})$`. Un **equilibrio general walrasiano** es un vector de precios `$\mathbf{P}^*$` tal que `$Z_j(\mathbf{P}^*) = 0$` para todos los bienes `$j$` simultáneamente (Mas-Colell, Whinston y Green, 1995).

## Demostración algebraica de la Ley de Walras

Supongamos que las preferencias satisfacen **no saciabilidad local (LNS)**, de modo que todo consumidor gasta íntegramente el valor de su dotación en su cesta óptima:

$$
\begin{aligned}
P_x X_x^i(\mathbf{P}) + P_y X_y^i(\mathbf{P}) &= P_x \omega_x^i + P_y \omega_y^i \\
P_x \left( X_x^i(\mathbf{P}) - \omega_x^i \right) + P_y \left( X_y^i(\mathbf{P}) - \omega_y^i \right) &= 0 \\
P_x Z_x^i(\mathbf{P}) + P_y Z_y^i(\mathbf{P}) &= 0
\end{aligned}
$$

Sumando esta identidad sobre todos los consumidores `$i \in \{A, B\}$`, obtenemos la **Ley de Walras**, que se cumple para **cualquier** vector de precios `$\mathbf{P}$`, esté o no la economía en equilibrio:

$$
\begin{aligned}
P_x Z_x(\mathbf{P}) + P_y Z_y(\mathbf{P}) \equiv 0
\end{aligned}
$$

Esta identidad tiene dos consecuencias operativas fundamentales:

1. **Normalización de precios:** Como las demandas dependen únicamente de los precios relativos `$P_x / P_y$` (son homogéneas de grado cero en `$\mathbf{P}$`, respectivamente), podemos fijar un bien como numerario, por ejemplo `$P_y = 1$`, y resolver solo para `$P_x$`.
2. **Reducción de mercados independientes:** En una economía con `$L$` mercados, si `$L - 1$` mercados están en equilibrio (como `$Z_j(\mathbf{P}^*) = 0$` para `$j = 1, \dots, L-1$`, respectivamente) y `$P_L > 0$`, entonces por la Ley de Walras el mercado `$L$` también está automáticamente en equilibrio `$(Z_L(\mathbf{P}^*) = 0)$`.

> **Error común:** Pensar que la Ley de Walras solo se cumple en equilibrio. No: es una identidad presupuestaria válida para todo `$\mathbf{P} \gg \mathbf{0}$`. Si en un mercado hay exceso de demanda positivo `$(Z_x > 0)$`, obligatoriamente en el otro hay exceso de oferta `$(Z_y < 0)$` de igual valor monetario.

## Deducción completa para dos consumidores Cobb-Douglas

Sean `$U_A = x_A^\alpha y_A^{1-\alpha}$` con dotación `$(\omega_x^A, \omega_y^A)$` y `$U_B = x_B^\beta y_B^{1-\beta}$` con dotación `$(\omega_x^B, \omega_y^B)$`. Fijamos `$P_y = 1$` y llamamos `$p = P_x / P_y$`. Sus demandas brutas óptimas son:

$$
\begin{aligned}
X_x^A &= \frac{\alpha (p \omega_x^A + \omega_y^A)}{p}, & X_y^A &= (1-\alpha)(p \omega_x^A + \omega_y^A) \\
X_x^B &= \frac{\beta (p \omega_x^B + \omega_y^B)}{p}, & X_y^B &= (1-\beta)(p \omega_x^B + \omega_y^B)
\end{aligned}
$$

Igualamos a cero el exceso de demanda del bien `$X$` `$(Z_x(p) = X_x^A + X_x^B - \omega_x^A - \omega_x^B = 0)$`:

$$
\begin{aligned}
\frac{\alpha (p \omega_x^A + \omega_y^A) + \beta (p \omega_x^B + \omega_y^B)}{p} &= \omega_x^A + \omega_x^B \\
\alpha p \omega_x^A + \alpha \omega_y^A + \beta p \omega_x^B + \beta \omega_y^B &= p \omega_x^A + p \omega_x^B \\
\alpha \omega_y^A + \beta \omega_y^B &= p \left[ (1-\alpha)\omega_x^A + (1-\beta)\omega_x^B \right] \\
p^* = \left(\frac{P_x}{P_y}\right)^* &= \frac{\alpha \omega_y^A + \beta \omega_y^B}{(1-\alpha)\omega_x^A + (1-\beta)\omega_x^B}
\end{aligned}
$$

Para verificar la Ley de Walras con un ejemplo numérico, toma `$\alpha = 0.5$`, `$\beta = 0.5$`, `$\boldsymbol{\omega}^A = (8, 2)$` y `$\boldsymbol{\omega}^B = (2, 8)$`. Entonces `$p^* = (0.5\cdot 2 + 0.5\cdot 8)/(0.5\cdot 8 + 0.5\cdot 2) = 5/5 = 1$`. Evalúa fuera de equilibrio en `$p = 2$`: `$M_A = 18, M_B = 12$`, por lo que `$X_x^A = 4.5$`, `$X_x^B = 3$`, dando `$Z_x(2) = 7.5 - 10 = -2.5$`. En el bien `$Y$`, `$X_y^A = 9$`, `$X_y^B = 6$`, dando `$Z_y(2) = 15 - 10 = +5$`. Comprobamos: `$p Z_x(2) + 1\cdot Z_y(2) = 2(-2.5) + 1(5) = 0$`.

> **Espacio para gráfica 1:** Explora el exceso de demanda neto `$Z_x(P_x/P_y)$` y su cruce por cero en el simulador de la [Clase 04](/cursos/microeconomia-ii/microeconomia-ii-04-clase-04-edgeworth-pareto "Recorderis: Clase 04: Caja de Edgeworth, Pareto y Curva de Contrato") o desde el Laboratorio de Ecoudea.

<eco-lab model="micro2-edgeworth-walras" layout="3"></eco-lab>

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/walras-exceso-demanda-light.svg" alt="Curva de exceso de demanda agregada Zx(Px/Py) con ajuste hacia el equilibrio walrasiano Zx = 0." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/walras-exceso-demanda-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Curva de exceso de demanda agregada Zx(Px/Py) con ajuste hacia el equilibrio walrasiano Zx = 0.</figcaption>
</figure>

## Existencia (Brouwer) y los Teoremas del Bienestar

¿Siempre existe un vector `$\mathbf{P}^*$` que vacíe todos los mercados? Arrow y Debreu demostraron en 1954 que si las preferencias son continuas, convexas y localmente no saciables, y las dotaciones son positivas, la función de ajuste de precios sobre el **símplex unitario** `$S = \{\mathbf{P} \in \mathbb{R}_+^L : \sum P_j = 1\}$` es continua de un conjunto compacto y convexo en sí mismo (Arrow y Debreu, 1954). Por el **Teorema de Punto Fijo de Brouwer**, existe al menos un punto fijo `$\mathbf{P}^*$` donde `$\mathbf{Z}(\mathbf{P}^*) = \mathbf{0}$`. La unicidad requiere condiciones adicionales como la **sustituibilidad bruta** (como `$\partial Z_j / \partial P_k > 0$` para `$j \neq k$`, respectivamente).

Esta conexión entre precios y eficiencia culmina en dos pilares de la teoría económica:

1. **Primer Teorema del Bienestar (PTB):** Bajo LNS y mercados completos sin fallos, todo equilibrio general competitivo es **eficiente en el sentido de Pareto**. Es la formalización matemática de la mano invisible de Smith.
2. **Segundo Teorema del Bienestar (STB):** Si además las preferencias y tecnologías son convexas, cualquier asignación eficiente en Pareto deseada por la sociedad puede alcanzarse como equilibrio competitivo mediante una **redistribución inicial de dotaciones** (impuestos y transferencias de suma fija) sin distorsionar los precios.

> **Advertencia metodológica:** El STB separa en la teoría la eficiencia de la equidad, pero en la práctica exige transferencias de suma fija no distorsionantes que requieren observar características privadas de los agentes, lo cual choca con la información asimétrica de la Unidad 6.

> **Siguiente paso:** En la [Clase 06](/cursos/microeconomia-ii/microeconomia-ii-06-clase-06-produccion-comercio "Recorderis: Clase 06: Equilibrio General con Producción y Comercio") incorporaremos empresas y funciones de producción al equilibrio general, deduciendo la FPP cóncava y analizando las ganancias de apertura al comercio internacional.

## Mini-glosario

**Equilibrio:** Vector de precios relativos para el cual el exceso de demanda agregado es cero en todos los mercados.

**Utilidad:** Representación de preferencias que, bajo no saciabilidad local, obliga al gasto total a igualar el valor de la dotación.

**Convexidad:** Propiedad topológica exigida por el Teorema de Brouwer y el Segundo Teorema del Bienestar para garantizar existencia y separabilidad.

## Referencias

Arrow, K. J. y Debreu, G. (1954). Existence of an Equilibrium for a Competitive Economy. *Econometrica*, 22(3), 265–290.

Mas-Colell, A., Whinston, M. D. y Green, J. R. (1995). *Microeconomic Theory*. Oxford University Press.
