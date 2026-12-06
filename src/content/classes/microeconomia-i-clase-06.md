---
title: "Clase 06: Función de Utilidad Ordinal y Familias Funcionales"
course: "microeconomia-i"
order: 6
classType: "clase"
description: "Utilidad ordinal, transformaciones monótonas crecientes, utilidad marginal y familias funcionales Cobb-Douglas, Leontief, lineal, cuasilineal y CES."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Utilidad", "Transformación monótona", "Homoteticidad"]
---

Trabajar directamente con relaciones binarias `$\succsim$` resulta engorroso cuando se busca calcular demandas exactas mediante cálculo diferencial. Una **función de utilidad** `$U : X \to \mathbb{R}$` traduce el ordenamiento de preferencias a números reales de modo que:

$$
\begin{align*}
x \succsim y &\iff U(x_1, x_2) \ge U(y_1, y_2)
\end{align*}
$$

El Teorema de Representación de Debreu garantiza que si las preferencias son completas, transitivas y continuas, siempre existe una función de utilidad continua que las representa (Mas-Colell et al., 1995).

## Utilidad ordinal y transformaciones monótonas

En la teoría moderna del consumidor bajo certidumbre, la utilidad tiene carácter estrictamente **ordinal** y no **cardinal**. El número `$U(x)$` carece de unidades físicas comparables entre personas; únicamente importa si una cesta recibe un número mayor o menor que otra (Varian, 2014).

Como consecuencia, si `$U(x_1, x_2)$` representa unas preferencias dadas y `$f : \mathbb{R} \to \mathbb{R}$` es cualquier **transformación monótona estrictamente creciente** , `$f'(u) > 0$`, entonces la función compuesta `$V(x_1, x_2) = f(U(x_1, x_2))$` representa exactamente las mismas preferencias y genera idénticas curvas de indiferencia. Por el contrario, una transformación decreciente invierte el ordenamiento y destruye la representación.

Para verificar que la `$TMS$` es invariante ante transformaciones monótonas crecientes, diferenciemos `$U(x_1, x_2) = \bar{U}$` totalmente:

$$
\begin{align*}
\frac{\partial U}{\partial x_1} dx_1 + \frac{\partial U}{\partial x_2} dx_2 &= 0 \implies TMS_{1,2} = -\frac{dx_2}{dx_1} = \frac{UMg_1}{UMg_2}
\end{align*}
$$

Si aplicamos `$V = f(U)$`, por la regla de la cadena la nueva `$TMS$` es:

$$
\begin{align*}
TMS_{1,2}^{V} &= \frac{f'(U) \cdot UMg_1}{f'(U) \cdot UMg_2} = \frac{UMg_1}{UMg_2} = TMS_{1,2}^{U}
\end{align*}
$$

El factor `$f'(U)$` se cancela por completo, demostrando que aunque las utilidades marginales individuales cambian tras una transformación monótona, su cociente , `$TMS$`, permanece inalterado (Nicholson y Snyder, 2018).

> **Intuición económica:** La utilidad marginal por sí sola es una magnitud ordinalmente arbitraria, pero el cociente de utilidades marginales mide cuántos bienes reales está dispuesto a intercambiar el individuo, una cantidad observable y estable.

## Las cinco familias funcionales fundamentales

La práctica microeconómica utiliza cinco familias paramétricas que cubren todo el espectro de sustituibilidad entre bienes (Varian, 2014; Arrow et al., 1961):

1. **Sustitutos perfectos (lineal):** `$U(x_1, x_2) = a x_1 + b x_2$` con `$a, b > 0$`. Sus curvas de indiferencia son rectas paralelas con `$TMS = a/b$` constante. El consumidor intercambia ambos bienes a una razón fija sin valorar la variedad.
2. **Complementos perfectos (Leontief):** `$U(x_1, x_2) = \min\{a x_1, b x_2\}$` con `$a, b > 0$`. Sus curvas de indiferencia tienen forma de ángulo recto con vértices sobre el rayo `$a x_1 = b x_2$`. No es diferenciable en el vértice, por lo que no admite `$TMS$` única allí.
3. **Cobb-Douglas:** `$U(x_1, x_2) = A x_1^{\alpha} x_2^{\beta}$` con `$A, \alpha, \beta > 0$`. Mediante la transformación monótona creciente `$\ln(\cdot)$` se expresa equivalentemente como `$\alpha \ln x_1 + \beta \ln x_2$`. Su `$TMS$` es:

$$
\begin{align*}
TMS_{1,2} &= \frac{\alpha A x_1^{\alpha - 1} x_2^{\beta}}{\beta A x_1^{\alpha} x_2^{\beta - 1}} = \frac{\alpha}{\beta}\frac{x_2}{x_1}
\end{align*}
$$

4. **Preferencias cuasilineales:** `$U(x_1, x_2) = v(x_1) + x_2$` con `$v'(x_1) > 0$` y `$v''(x_1) < 0$`. Sus curvas de indiferencia son desplazamientos verticales paralelos entre sí. Su `$TMS = v'(x_1)$` depende exclusivamente de `$x_1$`, eliminando el efecto ingreso sobre el bien 1 en soluciones interiores.
5. **Elasticidad de Sustitución Constante (CES):** `$U(x_1, x_2) = \left[a x_1^{\rho} + (1-a) x_2^{\rho}\right]^{1/\rho}$` con `$\rho \le 1, \rho \neq 0$`. Agrupa como casos límite a los sustitutos perfectos , `$\rho \to 1$`, la función Cobb-Douglas , `$\rho \to 0$`, y la función Leontief , `$\rho \to -\infty$`, (Arrow et al., 1961).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-06-familias-utilidad-light.svg" alt="Comparación geométrica de las principales familias de funciones de utilidad" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-06-familias-utilidad-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comparación geométrica de las principales familias de funciones de utilidad.</figcaption>
</figure>

> **Error común:** Intentar aplicar derivadas parciales a una función de Leontief `$\min\{a x_1, b x_2\}$` para hallar la `$TMS$`. En los tramos rectos la pendiente es cero o infinita, y en los vértices la función no es diferenciable; el óptimo se halla siempre igualando los argumentos dentro del operador mínimo , `$a x_1 = b x_2$`.

## Mini-glosario

- **Utilidad:** Función numérica que asigna un valor real a cada cesta de consumo preservando el orden de preferencias del individuo.
- **Transformación monótona:** Función estrictamente creciente aplicada sobre una función de utilidad que conserva intactas las curvas de indiferencia y las elecciones óptimas.
- **Homoteticidad:** Propiedad compartida por las funciones Cobb-Douglas, lineales, Leontief y CES según la cual la `$TMS$` depende únicamente de la razón `$x_2/x_1$`.

> **Siguiente clase:** En la Clase 7 combinaremos la restricción presupuestaria con la función de utilidad para resolver el Problema de Maximización de la Utilidad (PMU) en soluciones interiores, de esquina y vértices, derivando las demandas marshallianas.
