---
title: "Práctica 01: Taller Integral de Teoría del Consumidor"
course: "microeconomia-i"
order: 13
classType: "practica"
description: "Taller resuelto de Teoría del Consumidor: tarifas por tramos, subsidios vs transferencias, Slutsky y Hicks, WARP, intertemporal y V/F/I."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Tarifas por tramos", "Slutsky y Hicks", "WARP", "Elección intertemporal"]
bibliography: "../../referencias.bib"
bloom: "aplicar, analizar, evaluar"
prerequisites: "microeconomia-i-clase-12"
exam_patterns: "tarifas-por-tramos, lagrangiano-cpo, slutsky-hicks, warp-sarp, vfi-consumidor"
---

## Problemas Propuestos

Resuelve cada bloque avanzando desde el análisis de restricciones quebradas hasta la dualidad, la descomposición de Slutsky, las preferencias reveladas y el bienestar (Cano, 2006; Varian, 2014).

### Bloque 1: Restricciones Quebradas y Elección Óptima

> **Consejo de parcial:** En restricciones por tramos o con cargo fijo, calcula siempre primero el ingreso disponible después del cargo fijo y verifica en qué segmento ocurre el cruce o la tangencia antes de despejar.

1. **(Ejemplo modelo — Tarifas telefónicas por tramos):** Un estudiante dispone de un ingreso semanal $W = 100$ para gastar en minutos de telefonía ($x$) y un bien compuesto ($y$, con $p_y = 1$). El Plan A cobra un cargo fijo de $20$ que incluye gratis los primeros $30$ minutos y $p_x = 1$ por minuto adicional. El Plan B no tiene cargo fijo y cobra $p_x = 1.5$ por minuto desde el minuto cero. Escriba ambas ecuaciones presupuestarias y determine qué plan conviene según el nivel de consumo.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/practica-tarifas-tramos-light.svg" alt="Comparación de restricción presupuestaria entre Plan A con cargo fijo 20 y 30 minutos incluidos frente a Plan B lineal con pendiente -1.5." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/practica-tarifas-tramos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: restricción presupuestaria comparada para planes telefónicos por tramos.</figcaption>
</figure>

2. **(Ejercicio guiado — Preferencias culposas de JuanMa):** JuanMa tiene preferencias $U(x_1, x_2) = 4\sqrt{x_1} + x_2$ con $p_1 = 2$ y $p_2 = 1$. Determine su cesta óptima si su ingreso es $W = 10$, y luego si su ingreso cae a $W = 1.5$.
   *Pista: Calcula primero el óptimo interior $x_1^*$ igualando $TMS = p_1/p_2$, y verifica si $p_1 x_1^* \le W$.*

### Bloque 2: Dualidad, Slutsky, Hicks y Subsidios

> **Consejo de parcial:** Para comparar un subsidio específico frente a una transferencia monetaria equivalente, calcula primero el costo fiscal del subsidio ($s \cdot x_1^{\text{sub}}$) y evalúa la utilidad con esa misma suma entregada en efectivo.

3. **(Ejemplo modelo — Descomposición de Slutsky y Hicks):** Un consumidor con $U(x_1, x_2) = x_1^{1/2} x_2^{1/2}$, ingreso $W = 120$ y precios $p_1 = 4, p_2 = 1$ enfrenta una caída del precio a $p_1' = 1$. Halle las cestas $A, C, B_S, B_H$ y descomponga el efecto total en $ES$ y $EI$ por ambos métodos.

4. **(Problema independiente — Nico y Chico: subsidio a la gasolina vs. transferencia):** Nico tiene $U(x_1, x_2) = x_1 x_2$, $W = 12$, $p_1 = 2$ (gasolina) y $p_2 = 1$ (otros bienes). El gobierno subsidia la gasolina con $s = 1$ por galón ($p_1' = 1$). Compare la utilidad alcanzada con el subsidio frente a una transferencia directa en efectivo de igual costo fiscal ($T = s \cdot x_1^{\text{sub}}$) manteniendo $p_1 = 2$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/practica-slutsky-gasolina-light.svg" alt="Comparación entre equilibrio con subsidio específico E_sub(6,6) y transferencia equivalente E_transf(4.5,9) alcanzando mayor utilidad." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/practica-slutsky-gasolina-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: superioridad en bienestar de la transferencia monetaria directa frente al subsidio específico.</figcaption>
</figure>

### Bloque 3: Preferencias Reveladas, Intertemporal y Verdadero/Falso

5. **(Problema independiente — Test de WARP):** Un consumidor elige $x^A = (10, 20)$ bajo $p^A = (2, 4)$ y elige $x^B = (25, 10)$ bajo $p^B = (4, 2)$. Verifique si satisface el Axioma Débil de Preferencias Reveladas (WARP).

6. **(Problema independiente — Intertemporal y bienestar cuasilineal):**
   a) Con dotación $(m_1, m_2) = (100, 110)$, $r = 0.10$ y $U = c_1 c_2$, halle $(c_1^*, c_2^*)$.
   b) Para $U = 10x_1 - 0.5x_1^2 + x_2$ con $p_2 = 1, W = 100$, calcule $VC$, $\Delta EC$ y $VE$ si $p_1$ cae de $4$ a $2$.

7. **(Verdadero, Falso o Incierto — Justificación analítica):** Indique si cada enunciado es verdadero o falso y justifique brevemente:
   a) Si un bien es inferior, necesariamente su curva de demanda tiene pendiente positiva (bien Giffen).
   b) Para preferencias cuasilineales en solución interior, el efecto ingreso sobre el bien no lineal es nulo y $VC = \Delta EC = VE$.

---

## Solucionario y Guía Analítica Paso a Paso

### Solución 1
1. **Plan A:** Tras pagar el cargo fijo de $20$, quedan $80$ para otros bienes durante los primeros $30$ minutos ($y_A = 80$ si $0 \le x \le 30$). Para $x > 30$, cada minuto cuesta $1$: $y_A(x) = 110 - x$ (hasta $x = 110$).
2. **Plan B:** $y_B(x) = 100 - 1.5x$ para $0 \le x \le 66.67$.
3. **Cruce:** En $x = 30$, $y_A(30) = 80 > 55 = y_B(30)$, por lo que el cruce ocurre sobre el tramo horizontal: $80 = 100 - 1.5x \implies x = \frac{40}{3} \approx 13.33$ minutos. Para consumos superiores a $13.33$ minutos domina el Plan A.

### Solución 2
La $TMS$ es $\frac{2}{\sqrt{x_1}}$. Igualando a $p_1/p_2 = 2$: $\frac{2}{\sqrt{x_1}} = 2 \implies x_1^* = 1$, cuyo costo es $p_1 x_1^* = 2$.
- **Con $W = 10$:** como $10 \ge 2$, la solución es **interior**: $(x_1^*, x_2^*) = (1, 8)$.
- **Con $W = 1.5$:** como $1.5 < 2$, el despeje daría $x_2 < 0$, luego el óptimo es la **esquina** $(x_1^*, x_2^*) = (0.75, 0)$.

> **Errores frecuentes:** Reportar valores negativos de $x_2^*$ en preferencias cuasilineales cuando el ingreso es inferior al costo del umbral $p_1 x_1^*$.

### Solución 3
Las demandas marshallianas son $x_1^* = \frac{W}{2p_1}$ y $x_2^* = \frac{W}{2p_2}$.
- **Inicial $A$:** $(15, 60)$, con $U_0 = \sqrt{15 \cdot 60} = 30$.
- **Final $C$:** $(60, 60)$, efecto total $\Delta x_1 = +45$.
- **Slutsky ($B_S$):** $W' = 1(15) + 1(60) = 75 \implies x_1^{B_S} = 37.5$. Así, $ES_S = +22.5$ y $EI_S = +22.5$.
- **Hicks ($B_H$):** Minimizar $x_1 + x_2$ sujeto a $\sqrt{x_1 x_2} = 30$ da $x_1^{B_H} = x_2^{B_H} = 30$ ($e = 60$). Así, $ES_H = +15$ y $EI_H = +30$.

### Solución 4
1. **Con subsidio ($p_1' = 1$):** elige $x_1^{\text{sub}} = \frac{12}{2(1)} = 6$ y $x_2^{\text{sub}} = 6$, con utilidad $U_{\text{sub}} = 36$. El costo fiscal del subsidio es $T = 1 \times 6 = 6$.
2. **Con transferencia directa ($W' = 12 + 6 = 18$, $p_1 = 2$):** elige $x_1^{\text{tr}} = \frac{18}{2(2)} = 4.5$ y $x_2^{\text{tr}} = \frac{18}{2(1)} = 9$, logrando $U_{\text{tr}} = 4.5 \times 9 = 40.5 > 36$. La transferencia directa domina en bienestar al subsidio específico porque no distorsiona precios relativos.

### Solución 5
- En A: $p^A \cdot x^A = 100$ y $p^A \cdot x^B = 2(25) + 4(10) = 90 \le 100$ ($x^A R^D x^B$).
- En B: $p^B \cdot x^B = 120$ y $p^B \cdot x^A = 4(10) + 2(20) = 80 \le 120$ ($x^B R^D x^A$).
- **Conclusión:** Viola WARP (elecciones inconsistentes).

### Solución 6
1. **Intertemporal:** $VP = 100 + \frac{110}{1.10} = 200$. Con $U = c_1 c_2$, $c_1^* = \frac{200}{2} = 100 = m_1$ y $c_2^* = 110$ (ni prestamista ni prestatario).
2. **Bienestar:** $TMS = 10 - x_1 = p_1 \implies x_1^*(p_1) = 10 - p_1$. Para $p_1^0 = 4$ ($x_1^0 = 6$) y $p_1^1 = 2$ ($x_1^1 = 8$), el trapecio da $\Delta EC = \frac{(6 + 8)(4 - 2)}{2} = 14$. Como el efecto ingreso es nulo, $VC = \Delta EC = VE = 14$.

### Solución 7
a) **Falsa.** Un bien inferior tiene $EI < 0$ al bajar el precio, pero solo es Giffen si $|EI| > |ES|$; la mayoría de bienes inferiores obedecen la Ley de la Demanda.
b) **Verdadera.** En solución interior de $v(x_1) + x_2$, la demanda de $x_1$ es independiente de $W$, luego las demandas marshalliana y hicksianas coinciden.

## Ejercicios Reto Adicionales

1. **Reto 1 (Toto y el racionamiento con cupones):** Un consumidor con $U(x_1, x_2) = x_1^{0.5} x_2^{0.5}$, $W = 40$, $p_1 = 2, p_2 = 1$ recibe un cupón no revendible de $\bar{x}_1 = 15$ unidades del bien $1$. Halle su cesta óptima.
   - **Solución:** Sin cupón (o si el cupón pudiera canjearse por efectivo $2 \times 15 = 30$), su riqueza equivalente sería $W_{\text{eq}} = 40 + 30 = 70$, y desearía $x_1 = \frac{0.5(70)}{2} = 17.5 > 15$. Como $17.5$ supera el umbral del cupón $\bar{x}_1 = 15$, la cesta $(17.5, 35)$ cae sobre el tramo lineal $x_1 > 15$ y es plenamente factible: el óptimo es $(17.5, 35)$.

2. **Reto 2 (Identidad de Roy y Shephard inverso):** Dada la utilidad indirecta $v(p_1, p_2, W) = \frac{W}{p_1 + 2p_2}$, halle las demandas marshallianas por la Identidad de Roy y la función de gasto $e(p_1, p_2, \bar{U})$.
   - **Solución:** Por Roy: $\frac{\partial v}{\partial W} = \frac{1}{p_1 + 2p_2}$ y $\frac{\partial v}{\partial p_1} = -\frac{W}{(p_1 + 2p_2)^2}$, luego $x_1^* = \frac{W}{p_1 + 2p_2}$ y $x_2^* = \frac{2W}{p_1 + 2p_2}$ (preferencias Leontief $x_2 = 2x_1$). Invirtiendo $v = \bar{U}$ resulta $e(p_1, p_2, \bar{U}) = (p_1 + 2p_2)\bar{U}$.
