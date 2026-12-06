---
title: "Práctica 01: Taller Integral de Teoría del Consumidor"
course: "microeconomia-i"
order: 13
classType: "practica"
description: "Taller resuelto de Teoría del Consumidor: tarifas por tramos, cupones, utilidad, descomposición de Slutsky, WARP, intertemporal y excedentes."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Plan A", "Plan B", "Conclusión"]
---

Esta práctica reúne problemas representativos del curso oficial de Principios de Microeconomía para ejercitar el planteamiento de restricciones no lineales, la resolución del PMU y PMG, la descomposición de Slutsky, los tests de preferencias reveladas y el cálculo de medidas monetarias de bienestar (Cano, 2006; Varian, 2014).

## Ejercicio 1: Tarifas telefónicas por bloques y restricción quebrada

Un estudiante universitario dispone de un ingreso semanal `$W = 100$` para gastar en minutos de telefonía , `$x$`, y un bien compuesto , `$y$`, cuyo precio es `$p_y = 1$`. La operadora ofrece dos planes:
- **Plan A:** Cargo fijo de `$20$` que incluye gratis los primeros `$30$` minutos, y cada minuto adicional cuesta `$p_x = 1$`.
- **Plan B:** Sin cargo fijo, con tarifa plana `$p_x = 1{,}5$` por minuto desde el minuto cero.

**Se pide:** Escriba la ecuación presupuestaria de ambos planes, determine el punto de cruce y analice qué plan domina según el volumen de consumo.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-28-practica-tarifas-tramos-light.svg" alt="Restricción presupuestaria comparada para planes telefónicos por tramos" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-28-practica-tarifas-tramos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: restricción presupuestaria comparada para planes telefónicos por tramos.</figcaption>
</figure>

**Solución paso a paso:**
1. En el **Plan A**, al pagar el cargo fijo de `$20$`, el ingreso remanente para el bien compuesto es `$100 - 20 = 80$`. Durante los primeros `$30$` minutos no hay cobro marginal , `$y = 80$`. Para `$x > 30$`, cada minuto extra cuesta `$1$`:
   $$
   \begin{align*}
   y_A(x) &= \begin{cases}
   80, & \text{si } 0 \le x \le 30 \\
   110 - x, & \text{si } 30 < x \le 110
   \end{cases}
   \end{align*}
   $$

2. En el **Plan B**, la recta presupuestaria es lineal: `$y_B(x) = 100 - 1{,}5 x$` para `$0 \le x \le 66{,}67$`.
3. Igualamos `$y_A(x) = y_B(x)$` en el segundo tramo , `$x > 30$`:
   $$
   \begin{align*}
   110 - x &= 100 - 1{,}5 x \implies 0{,}5 x = -10 \quad (\text{imposible? Revisemos: } 1{,}5 x - x = 100 - 110)
   \end{align*}
   $$
   Verificando en `$x = 30$`: `$y_A(30) = 80$` y `$y_B(30) = 100 - 45 = 55$`. El Plan A ya supera al Plan B en `$x = 30$`! El cruce real ocurre en el tramo horizontal , `$y_A = 80$`:
   $$
   \begin{align*}
   80 &= 100 - 1{,}5 x \implies 1{,}5 x = 20 \implies x^* = \frac{40}{3} \approx 13{,}33 \text{ minutos}
   \end{align*}
   $$
   Si el estudiante consume menos de `$13{,}33$` minutos, le conviene el Plan B; si consume más de `$13{,}33$` minutos, el Plan A expande estrictamente su conjunto presupuestario.

## Ejercicio 2: Dualidad, Cobb-Douglas y Descomposición de Slutsky

Un consumidor tiene preferencias representadas por `$U(x_1, x_2) = x_1^{1/2} x_2^{1/2}$`, ingreso `$W = 120$` y precios iniciales `$p_1 = 4$`, `$p_2 = 1$`. Suponga que `$p_1$` cae a `$p_1' = 1$` manteniendo constantes `$p_2$` y `$W$`.

**Se pide:** Halle las cestas inicial `$A$` y final `$C$`, calcule la cesta intermedia de Slutsky `$B_S$` y la de Hicks `$B_H$`, y separe el efecto sustitución del efecto ingreso por ambos métodos.

**Solución paso a paso:**
1. **Demandas marshallianas:** Como `$\alpha = \beta = 1/2$`, `$x_1^* = \frac{W}{2 p_1}$` y `$x_2^* = \frac{W}{2 p_2}$`.
   - En `$A$` , `$p_1 = 4, p_2 = 1, W = 120$`: `$x_1^A = 120 / 8 = 15$`, `$x_2^A = 120 / 2 = 60$`. Utilidad inicial `$U_0 = \sqrt{15 \cdot 60} = \sqrt{900} = 30$`.
   - En `$C$` , `$p_1' = 1, p_2 = 1, W = 120$`: `$x_1^C = 120 / 2 = 60$`, `$x_2^C = 60$`. Efecto total: `$\Delta x_1 = 60 - 15 = +45$`.
2. **Descomposición de Slutsky:** Calculamos el ingreso compensado que hace asequible `$A = (15, 60)$` a los nuevos precios `$(1, 1)$`:
   $$
   \begin{align*}
   W' &= p_1' x_1^A + p_2 x_2^A = 1(15) + 1(60) = 75
   \end{align*}
   $$
   Evaluando la demanda marshalliana en `$(1, 1, 75)$`: `$x_1^{B_S} = 75 / 2 = 37{,}5$`. Por tanto:
   - `$ES_S = 37{,}5 - 15 = +22{,}5$`
   - `$EI_S = 60 - 37{,}5 = +22{,}5$`
3. **Descomposición de Hicks:** Resolvemos el PMG para `$U_0 = 30$` con `$(p_1', p_2) = (1, 1)$`. Por tangencia `$x_2/x_1 = p_1'/p_2 = 1 \implies x_2 = x_1$`. Sustituyendo en `$x_1^{1/2} x_2^{1/2} = 30$`:
   $$
   \begin{align*}
   x_1^{B_H} &= 30, \qquad x_2^{B_H} = 30, \qquad e(p', U_0) = 1(30) + 1(30) = 60
   \end{align*}
   $$
   Por tanto:
   - `$ES_H = 30 - 15 = +15$`
   - `$EI_H = 60 - 30 = +30$`
   Ambos efectos son positivos porque el bien 1 es normal, y `$ES_S + EI_S = ES_H + EI_H = 45$`.

## Ejercicio 3: Test de Preferencias Reveladas (WARP)

Un consumidor adquiere la cesta `$x^A = (10, 20)$` cuando los precios son `$p^A = (2, 4)$` y la cesta `$x^B = (25, 10)$` cuando los precios son `$p^B = (4, 2)$`.

**Se pide:** Verifique si el comportamiento satisface WARP y determine qué cesta es revelada preferida.

**Solución paso a paso:**
Calculamos la matriz de gastos `$p^i \cdot x^j$`:
- Gasto en el periodo A: `$p^A \cdot x^A = 2(10) + 4(20) = 100$`. Costo de `$x^B$` a precios `$p^A$`: `$p^A \cdot x^B = 2(25) + 4(10) = 90$`. Como `$100 \ge 90$`, `$x^A$` se revela directamente preferida a `$x^B$` , `$x^A R^D x^B$`.
- Gasto en el periodo B: `$p^B \cdot x^B = 4(25) + 2(10) = 120$`. Costo de `$x^A$` a precios `$p^B$`: `$p^B \cdot x^A = 4(10) + 2(20) = 80$`. Como `$120 \ge 80$`, `$x^B$` también se revela directamente preferida a `$x^A$` , `$x^B R^D x^A$`.
- **Conclusión:** El consumidor viola WARP porque cada cesta elegida era estrictamente más barata en el otro periodo de observación; sus elecciones no son consistentes con la maximización de preferencias estables.

## Ejercicio 4: Elección intertemporal y medidas de bienestar

Un agente recibe ingresos `$(m_1, m_2) = (100, 110)$` y enfrenta una tasa de interés `$r = 0{,}10$`. Sus preferencias intertemporales son `$U(c_1, c_2) = c_1 c_2$`.

**Se pide:** Determine el consumo óptimo `$(c_1^*, c_2^*)$`, identifique si es prestamista o prestatario, y calcule `$VC$`, `$\Delta EC$` y `$VE$` si el consumidor tiene preferencias cuasilineales `$U(x_1, x_2) = 10 x_1 - 0{,}5 x_1^2 + x_2$` y el precio `$p_1$` cae de `$4$` a `$2$` con `$p_2 = 1$` y `$W = 100$`.

**Solución paso a paso:**
1. **Intertemporal:** El valor presente de la riqueza es `$VP = 100 + \frac{110}{1{,}10} = 200$`. Con `$U = c_1 c_2$`, la condición de tangencia es `$c_2 / c_1 = 1 + r = 1{,}10 \implies c_2 = 1{,}10 c_1$`. Sustituyendo en `$c_1 + \frac{c_2}{1{,}10} = 200$`:
   $$
   \begin{align*}
   2 c_1 &= 200 \implies c_1^* = 100, \qquad c_2^* = 110
   \end{align*}
   $$
   Como `$c_1^* = m_1 = 100$`, el agente no ahorra ni se endeuda en el equilibrio inicial.
2. **Bienestar cuasilineal:** Con `$U = 10 x_1 - 0{,}5 x_1^2 + x_2$` y `$p_2 = 1$`, la condición `$TMS = p_1$` da `$10 - x_1 = p_1 \implies x_1^*(p_1) = 10 - p_1$`.
   - Para `$p_1^0 = 4$`: `$x_1^0 = 6$`. Para `$p_1^1 = 2$`: `$x_1^1 = 8$`.
   - El área del trapecio bajo la demanda entre `$p_1 = 2$` y `$p_1 = 4$` es:
   $$
   \begin{align*}
   \Delta EC &= \frac{(6 + 8) \cdot (4 - 2)}{2} = 14
   \end{align*}
   $$
   Dado que las preferencias son cuasilineales y ambos óptimos son interiores, el efecto ingreso es nulo y se verifica `$VC = \Delta EC = VE = 14$`.

> **Siguiente clase:** En la Clase 13 iniciaremos la Unidad 3 (Teoría del Productor) analizando la tecnología de la empresa, el conjunto de producción y las curvas de producto total, medio y marginal a corto plazo.
