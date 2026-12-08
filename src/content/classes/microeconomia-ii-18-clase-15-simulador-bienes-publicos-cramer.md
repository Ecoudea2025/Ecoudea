---
title: "Clase 15: Simulador Bienes Públicos (2 Agentes y 5 Clases)"
course: "microeconomia-ii"
order: 18
classType: "clase"
description: "Clase-simulador que reemplaza los Excel de Bienes Públicos con Cramer 3x3 y 6x6, Lindahl-Samuelson y Eficiencia-Equidad de Tobón y Jaramillo."
math: true
interactive: true
unit: "Unidad 4: Bienes Públicos y Redes"
bloom: [entender, aplicar, analizar]
conceptos: ["Regla de Samuelson", "Equilibrio de Lindahl", "Criterio de Cramer"]
---

## Dos agentes en un apartamento: cinco regímenes de provisión

> **Conexión previa:** En la [Clase 14](/cursos/microeconomia-ii/microeconomia-ii-17-clase-14-diferenciacion-bienes-samuelson-lindahl "Recorderis: Clase 14: Diferenciación Conceptual II (Bienes y Samuelson)") dedujimos teóricamente la Regla de Samuelson `$(\sum RMS_i = P_y / P_x)$` y el Equilibrio de Lindahl. Ahora convertimos las dos hojas de cálculo oficiales del curso en simuladores web interactivos para explorar cada régimen con datos reales y matrices resueltas al instante.

Consideremos dos personas que comparten un apartamento, con preferencias Cobb-Douglas sobre un bien privado `$(X_i)$` y un bien público compartido (como `$Y$`, como limpieza o internet):

$$
\begin{aligned}
U_1(X_1, Y) = X_1^\alpha Y^{1-\alpha}, \qquad U_2(X_2, Y) = X_2^\beta Y^{1-\beta}
\end{aligned}
$$

Sus ingresos son `$M_1, M_2$` y los precios de mercado son `$P_x, P_y$`. El primer simulador compara cinco escenarios ordenados de menor a mayor coordinación social:

1. **Viven solos (autarquía):** Cada uno paga por su propio `$Y_i = (1-\alpha_i) M_i / P_y$` sin compartir costos ni beneficios.
2. **Agente 1 polizón (*free rider*):** El Agente 2 financia solo su nivel privado de `$Y$`, y el Agente 1 gasta todo su ingreso `$M_1$` en bien privado `$X_1$` disfrutando gratis de `$Y_2$`.
3. **Contribuciones voluntarias (Nash):** Cada uno optimiza tomando como dada la contribución del otro; típicamente provee quien valora más o tiene mayor ingreso, quedando muy por debajo del óptimo social.
4. **Lindahl-Samuelson (sistema Cramer `$3\times 3$`, respectivamente):** Se calculan precios personalizados `$\phi_1 + \phi_2 = P_y$` proporcionales a `$(1-\alpha)M_1$` y `$(1-\beta)M_2$`, alcanzando el nivel eficiente `$Y^* = \frac{(1-\alpha)M_1 + (1-\beta)M_2}{P_y}$`.
5. **Eficiencia y Equidad (Tobón y Jaramillo, 2011):** Mantiene la cantidad óptima eficiente `$Y^*$` de Samuelson, pero sustituye los precios de Lindahl por cargas tributarias `$\gamma_i P_y$` proporcionales a la capacidad de pago `$(\gamma_i = M_i / (M_1 + M_2))$`, reduciendo la regresividad cuando los ingresos son desiguales (Tobón y Jaramillo, 2011).

<micro2-sim model="bienes-publicos-2agentes"></micro2-sim>

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/bienes-publicos-freerider-light.svg" alt="Mejores respuestas privadas en bienes públicos y subprovisión del equilibrio de Nash frente al óptimo de Samuelson." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/bienes-publicos-freerider-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Mejores respuestas privadas en bienes públicos y subprovisión del equilibrio de Nash frente al óptimo de Samuelson.</figcaption>
</figure>

## Extensión a cinco clases sociales: sistema de Cramer `$6 \times 6$`

En una economía real no hay dos compañeros de apartamento, sino grupos poblacionales con ingresos y preferencias heterogéneas. Siguiendo la segunda hoja de Excel del curso, consideremos cinco clases sociales `$(a, b, c, d, e)$` ordenadas de menor a mayor ingreso `$(R_1 < R_2 < R_3 < R_4 < R_5)$`, con utilidades `$U_i = X_i^{1-\alpha_i} Y^{\alpha_i}$`.

El equilibrio eficiente con seis incógnitas `$(X_a, X_b, X_c, X_d, X_e, Y)$` se resuelve mediante un sistema lineal `$A\mathbf{x} = \mathbf{b}$` de dimensión `$6 \times 6$` donde las primeras cinco filas corresponden a las restricciones presupuestarias con precios personalizados `$\phi_i$` (o impuestos equitativos `$\gamma_i P_y$`, respectivamente) y la sexta fila impone la Regla de Samuelson:

$$
\begin{aligned}
\sum_{i=1}^5 \frac{\alpha_i}{1-\alpha_i} \frac{X_i}{Y} = \frac{P_y}{P_x}
\end{aligned}
$$

> **Intuición económica:** Observa en el simulador de abajo el contraste entre `$\phi_i$` (Lindahl) y `$\gamma_i P_y$` (Tobón y Jaramillo). Bajo Lindahl puro, si la clase baja valora mucho el bien público (como `$\alpha_1$` alto, como transporte o salud pública), podría terminar pagando una fracción alta de su escaso ingreso. El criterio de Eficiencia y Equidad corrige ese sesgo ponderando el financiamiento por capacidad contributiva `$\gamma_i$` en línea con el criterio de Ramsey-Feldstein (1972).

<micro2-sim model="bienes-publicos-5clases"></micro2-sim>

## Cómo conectar los resultados del simulador con los cálculos manuales

Para verificar manualmente cualquier fila del simulador de dos agentes, toma `$P_x = 2, P_y = 4, M_1 = 100, M_2 = 120, \alpha = 0.4, \beta = 0.6$`:

1. **Valoraciones del bien público:** El peso en `$Y$` es `$1 - \alpha = 0.6$` para el Agente 1 y `$1 - \beta = 0.4$` para el Agente 2. Sus gastos deseados en `$Y$` son `$0.6(100) = 60$` y `$0.4(120) = 48$`.
2. **Cantidad eficiente de Samuelson:** `$Y^* = (60 + 48) / 4 = 108 / 4 = 27$` unidades.
3. **Precios de Lindahl:** `$\phi_1 = 4(60 / 108) = 2.22$` y `$\phi_2 = 4(48 / 108) = 1.78$`, cumpliendo `$\phi_1 + \phi_2 = 4.00 = P_y$`.
4. **Cargas de Eficiencia y Equidad:** Como `$M_1 / (M_1 + M_2) = 100 / 220 \approx 0.45$` y `$M_2 / 220 \approx 0.55$`, el Agente 2 (de mayor ingreso) asume el `$55\%$` del financiamiento de `$Y^* = 27$`.

> **Siguiente paso:** En la [Clase 16](/cursos/microeconomia-ii/microeconomia-ii-19-clase-16-economia-digital-redes "Recorderis: Clase 16: Economía Digital, Redes y Mercados Bilaterales") cerramos la Unidad 4 pasando de los bienes públicos tradicionales a la **economía digital**, las **externalidades de red** y los **mercados bilaterales** (*two-sided markets*).

## Mini-glosario

**Equilibrio:** Vector de consumos privados, provisión pública y precios personalizados o cargas tributarias que satisface simultáneamente los presupuestos y la Regla de Samuelson.

**Utilidad:** Medida de bienestar que permite comparar el impacto distributivo entre Lindahl puro y el criterio de Eficiencia y Equidad.

## Referencias

Samuelson, P. A. (1954). The Pure Theory of Public Expenditure. *Review of Economics and Statistics*, 36(4), 387–389.

Tobón, D. y Jaramillo, J. (2011). Provisión de bienes públicos con criterios de eficiencia y equidad. *Lecturas de Economía*, (74), 103–130.
