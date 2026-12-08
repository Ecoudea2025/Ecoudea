---
title: "Clase 21: Riesgo Moral, Principal-Agente y Fudenberg-Tirole"
course: "microeconomia-ii"
order: 25
classType: "clase"
description: "Contratos con acción oculta, esquemas de pago (aparcería, franquicia, salario fijo), problema de Grossman-Hart y Teorema de Fudenberg-Tirole."
math: true
unit: "Unidad 6: Información Asimétrica"
bloom: [entender, aplicar, analizar]
conceptos: ["Riesgo moral", "Restricción de participación", "Restricción de incentivos"]
---

## Acción oculta y esquemas contractuales alternativos

> **Conexión previa:** En la [Clase 20](/cursos/microeconomia-ii/microeconomia-ii-24-clase-20-diferenciacion-asimetria-spence "Recorderis: Clase 20: Diferenciación Conceptual IV (Asimetría y Spence)") diferenciamos la selección adversa (ex ante) del riesgo moral (ex post). Ahora modelamos matemáticamente cómo debe diseñar el contrato un Principal (dueño, aseguradora o empleador) cuando no puede observar el esfuerzo del Agente, sino únicamente el resultado final aleatorio.

Consideremos un propietario de tierras (Principal neutral al riesgo) que contrata a un agricultor (Agente averso al riesgo) cuyo esfuerzo `$e \in \{e_L, e_H\}$` (bajo o alto) no es observable. Si ocurre un mal clima o una buena cosecha, el resultado `$x \in \{x_1, x_2\}$` (cosecha mala o buena) solo depende estocásticamente del esfuerzo: la probabilidad de cosecha buena es mayor bajo esfuerzo alto `$(p_H > p_L)$`.

En la historia económica existen tres contratos típicos para repartir el riesgo y los incentivos:
1. **Salario fijo (contrato sin riesgo para el agente):** El Principal asume todo el riesgo y paga un salario constante `$w$`. Es óptimo si el esfuerzo fuera observable (*first best*), pero con acción oculta el agente siempre elige esfuerzo bajo `$e_L$` porque cobra igual sin importar el resultado.
2. **Franquicia o renta fija (el agente compra el proyecto):** El agente paga un canon fijo `$R$` al dueño y se queda con el `$100\%$` de la cosecha `$(x - R)$`. Genera incentivos máximos `$(e_H)$`, pero traslada todo el riesgo climático al agente averso al riesgo, perdiendo eficiencia en el reparto del riesgo.
3. **Aparcería o contrato con salario contingente `$(w_1, w_2)$`:** El pago depende del resultado observado `$(w_2 > w_1)$`, equilibrando el incentivo para esforzarse con el seguro parcial contra la mala suerte (*second best*).

## El modelo formal de Grossman y Hart (1983): *First Best* frente a *Second Best*

Supongamos que el Agente tiene utilidad aditiva separable `$V(w, e) = u(w) - c(e)$` con `$u' > 0, u'' < 0$`, utilidad de reserva `$\bar{u}$`, y costos de esfuerzo `$c(e_H) > c(e_L)$`. El Principal desea inducir esfuerzo alto `$e_H$` maximizando su beneficio esperado `$(1 - p_H)(x_1 - w_1) + p_H(x_2 - w_2)$`, o equivalentemente minimizando el pago esperado:

$$
\begin{aligned}
\min_{w_1, w_2} \quad (1 - p_H) w_1 + p_H w_2
\end{aligned}
$$

sujeto a dos restricciones fundamentales:

1. **Restricción de Participación `$(RP)$`:** El Agente debe aceptar el contrato obteniendo al menos su utilidad de reserva:
   `
   $$
   (1 - p_H) u(w_1) + p_H u(w_2) - c(e_H) \ge \bar{u}
   $$
`
2. **Restricción de Compatibilidad de Incentivos `$(RI)$`:** El Agente debe preferir elegir `$e_H$` frente a `$e_L$` (y frente a cualquier otro esfuerzo posible):
   `
   $$
   (1 - p_H) u(w_1) + p_H u(w_2) - c(e_H) \ge (1 - p_L) u(w_1) + p_L u(w_2) - c(e_L)
   $$
`

Si el esfuerzo fuera observable (**First Best**), no necesitaríamos `$RI$`. El Principal simplemente igualaría las utilidades marginales asegurando por completo al Agente (como `$w_1 = w_2 = w^*$` tal que `$u(w^*) = \bar{u} + c(e_H)$`, respectivamente). Con acción oculta (**Second Best**), si pagara `$w_1 = w_2$`, la `$RI$` se reduciría a `$-c(e_H) \ge -c(e_L)$`, lo cual es imposible. Por tanto, en el *second best* el Principal debe romper el seguro completo pagando **`$w_2 > w_1$`**, imponiendo riesgo al Agente como costo inevitable de agencia (Grossman y Hart, 1983).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/riesgo-moral-contrato-light.svg" alt="Intercambio entre seguro e incentivos en riesgo moral: contrato First-Best frente a Second-Best bajo IR e IC." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/riesgo-moral-contrato-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Intercambio entre seguro e incentivos en riesgo moral: contrato First-Best frente a Second-Best bajo IR e IC.</figcaption>
</figure>

## Teorema de Fudenberg-Tirole (1991): reducción de restricciones

Cuando existen más de dos niveles de esfuerzo (por ejemplo, tres esfuerzos posibles `$e_1 < e_2 < e_3$` y `$n$` resultados), el Principal enfrentaría en principio un sistema enorme con una `$RP$` y múltiples restricciones de incentivos.

El **Teorema de Fudenberg y Tirole (1991)** demuestra que si la distribución de resultados satisface la **Propiedad de Cociente de Verosimilitud Monótono (MLRP)** —es decir, un mejor resultado hace más probable que el esfuerzo haya sido alto— y la **Condición de Convexidad de la Distribución (CDFC)**, entonces el problema se simplifica drásticamente (Fudenberg y Tirole, 1991):

1. Basta considerar la **Restricción de Participación `$(RP)$`** activa con igualdad y la **Restricción de Incentivos local adyacente `$(RI)$`** activa con igualdad (reduciendo por ejemplo cuatro restricciones de incentivos a dos restricciones activas o a una sola condición de primer orden en el caso continuo).
2. Matemáticamente, el multiplicador `$\mu$` de la restricción `$RI$` es estrictamente positivo `$(\mu > 0)$`, y los salarios óptimos cumplen la condición de Euler de agencia:
   `
   $$
   \frac{1}{u'(w_s)} = \lambda + \mu \left[ 1 - \frac{p_L(x_s)}{p_H(x_s)} \right]
   $$
`
   Como el cociente `$p_L / p_H$` decrece cuando mejora el resultado `$x_s$` (por MLRP), el lado derecho crece con `$x_s$`, probando que el salario óptimo `$w_s$` es **estrictamente creciente con el desempeño**.

> **Intuición económica:** El Principal no paga más cuando hay buena cosecha porque quiera premiar la suerte, sino porque la buena cosecha es una **señal estadística** (MLRP) de que es más probable que el agente haya trabajado duro.

> **Siguiente paso:** En la [Práctica 05](/cursos/microeconomia-ii/microeconomia-ii-26-practica-05-riesgo-informacion "Recorderis: Práctica 05: Taller de Riesgo e Información Asimétrica") (Taller Final) integraremos las Unidades 5 y 6 resolviendo problemas completos de loterías, seguros (caso Samara), CAPM, Spence y contratos Principal-Agente.

## Mini-glosario

**Equilibrio:** Contrato óptimo de segundo mejor `$(w_1 < w_2)$` donde se cumplen con igualdad las restricciones de participación e incentivos.

**Riesgo moral:** Problema de agencia posterior a la firma del contrato cuando el Principal solo observa el resultado aleatorio y no el esfuerzo.

## Referencias

Fudenberg, D. y Tirole, J. (1991). *Game Theory*. MIT Press.

Grossman, S. J. y Hart, O. D. (1983). An Analysis of the Principal-Agent Problem. *Econometrica*, 51(1), 7–45.
