---
title: "Práctica 02: Sostenibilidad Fiscal, Equilibrio General y Dinero CIA (Parcial 2)"
course: "macroeconomia-i"
order: 25
classType: "practica"
unit: "Práctica y Ejercicios"
description: "Ejercicios analíticos estilo Wilman Gómez para el Parcial 2: - Sostenibilidad deuda/PIB y R.P.I. del gobierno - Equilibrio general competitivo y estática comparativa - Boom tecnológico permanente vs. transitorio - Modelo logarítmico completo - Cash-in-Advance, ilusión monetaria y dominancia fiscal"
math: true
---

## Lista de ejercicios

1. **Sostenibilidad de la deuda pública y condición No-Ponzi:**
   La ecuación de evolución de la deuda pública como proporción del PIB es:
   $$
   b_{t+1} - b_t = \frac{g_t - \tau_t}{1 + \gamma} + \left( \frac{r - \gamma}{1 + \gamma} \right) b_t
   $$
   donde `$b_t = B_t / Y_t$`, `$g_t = G_t / Y_t$`, `$\tau_t = T_t / Y_t$`, `$r$` es la tasa de interés real y `$\gamma$` la tasa de crecimiento del PIB real.
   - **a.** Demuestre analíticamente por qué si la deuda pública como proporción del PIB es sostenible `$(b_{t+1} - b_t \le 0)$`, también se cumple la restricción presupuestaria intertemporal del gobierno (`$(1+r)B_t = \sum_{s=0}^\infty \frac{T_{t+s}-G_{t+s}}{(1+r)^s}$`, condición No-Ponzi).
   - **b.** Explique por qué es crucial que la economía crezca a una tasa mayor a la tasa de interés `$(\gamma > r)$` para ayudar a la sostenibilidad fiscal, y analice qué ocurre ante un alza en `$r$` cuando `$r > \gamma$` frente a cuando `$r \le \gamma$`.

2. **Equilibrio general competitivo y mecánica de choques (Estilo completar y justificar):**
   - **a.** Defina analíticamente y explique el concepto de **Equilibrio General Competitivo** en una economía neoclásica intertemporal (incluyendo los supuestos de *First Best* y las condiciones de vaciado de mercados).
   - **b.** Analice y complete rigurosamente cada proposición:
     - *Proposición 1:* Los aumentos en la tasa de interés real hacen que la oferta de trabajo se desplace hacia `___` porque elevan el costo de oportunidad del ocio en el período `___`; simultáneamente reducen el consumo y la inversión, por lo que el multiplicador final del gasto público es positivo pero menor que `___` debido al efecto desplazamiento (*crowding out*).
     - *Proposición 2:* Un choque tecnológico positivo no anticipado hoy `$(\Delta z_1 > 0)$` desplaza a la derecha la demanda de trabajo `$(N^d)$` y eleva la función de producción, provocando un `___` en el salario real `$w^*$`, un `___` en el producto `$Y^*$` y una `___` en la tasa de interés real `$r^*$`.
     - *Proposición 3:* La expectativa hoy de un choque tecnológico positivo futuro `$(E[\Delta z_2] > 0)$` estimula la `___` presente, desplazando a la derecha la curva `$Y^d$`, lo que eleva `$r^*$`, provoca una `___` sobre el salario real `$w^*$` y aumenta tanto `$N^*$` como `$Y^*$`.

3. **Boom tecnológico permanente vs. choque tecnológico transitorio:**
   La economía atraviesa por un *boom* de productividad de carácter **permanente** (`$\Delta z_1 > 0$` y `$\Delta z_2 > 0$` simultáneamente).
   - **a.** Determine paso a paso qué curvas se desplazan en el mercado de trabajo `$(N, w)$` y en el mercado de bienes `$(Y, r)$` (preste especial atención al efecto sobre `$I_1$` y `$C_1$` en `$Y^d$`).
   - **b.** Explique por qué el efecto sobre el producto de equilibrio `$Y^*$` es mayor que ante un choque transitorio, y por qué el efecto sobre la tasa de interés real `$r^*$` se vuelve **ambiguo** (frente a la caída inequívoca del choque transitorio).

4. **Solución analítica de Equilibrio General con utilidad logarítmica:**
   Considere una economía intertemporal caracterizada por:
   $$
   \begin{align*}
   U &= \ln C_1 - \eta \ln N_1 + \beta \left( \ln C_2 - \eta \ln N_2 \right), \qquad \eta > 0 \\
   C_1 + \frac{C_2}{1 + r} &= w_1 N_1 + \Pi_1 - T_1 + \frac{w_2 N_2 + \Pi_2 - T_2}{1 + r} \\
   Y_t &= z_t K_t^\alpha N_t^{1-\alpha}, \quad t = 1, 2, \qquad K_2 = (1 - \delta)K_1 + I_1
   \end{align*}
   $$
   donde los beneficios `$\Pi_t$` se toman como dados por el consumidor.
   - **a.** Halle las condiciones marginales del consumidor (Euler y ofertas laborales `$N_1^s, N_2^s$`).
   - **b.** Halle las demandas óptimas de trabajo `$(N_1^d, N_2^d)$` e inversión `$(I_1^d)$` de la firma.
   - **c.** Explique cómo se integran en la curva de oferta agregada `$(Y^s)$` y demanda agregada `$(Y^d)$`.

5. **Modelo *Cash-in-Advance* (CIA), ilusión monetaria y dominancia fiscal:**
   - **a.** Evalúe la veracidad o falsedad de la siguiente afirmación: *"Según el modelo Cash-in-Advance, el dinero es neutral porque no hace parte de la función de utilidad y por tanto no tiene efectos sobre las variables reales"*.
   - **b.** Considere la demanda de saldos nominales `$M^d = P^\epsilon (Y - h R)$`. Calcule el grado de homogeneidad respecto a `$P$` y respecto a `$Y$`, explique para qué valores de `$\epsilon$` existe **ilusión monetaria**, y señale cómo debe ajustar `$M^s$` un Banco Central que busca mantener `$\bar{P}$` estable si cae el ingreso `$Y$`.
   - **c.** Si el gobierno controla al Banco Central `$(P G_t + (1+R)B_t = P T_t + B_{t+1} + M_t^s - M_{t-1}^s)$`, contraste el efecto sobre los precios de financiar un mayor gasto público con **emisión monetaria** frente a financiarlo con **emisión de deuda pública** bajo Equivalencia Ricardiana.

---

## Solucionario y Guía Analítica Paso a Paso

### Solución Ejercicio 1: Sostenibilidad fiscal y condición No-Ponzi

- **a. Equivalencia con la R.P.I.:** Si la razón deuda/PIB es sostenible `$(b_{t+1} \le b_t)$`, la deuda real `$B_t = b_t Y_t$` crece a lo sumo al ritmo del PIB real `$\gamma$`. Cuando `$\gamma < r$` (el caso exigente para sostenibilidad), el factor de descuento `$\frac{1+\gamma}{1+r} < 1$`, por lo que al llevar `$N \to \infty$` en el término residual `$\frac{B_{t+N+1}}{(1+r)^N} \le \frac{B_t (1+\gamma)^{N+1}}{(1+r)^N} \to 0$`. Así se satisface la condición de No-Ponzi y la deuda inicial más intereses debe respaldarse con el valor presente de los superávits primarios futuros.
- **b. Rol de `$\gamma > r$` y efecto de un alza en `$r$`:** Cuando `$\gamma > r$`, el denominador de la deuda sostenible `$\bar{b} = \frac{g_t - t_t}{\gamma - r}$` es positivo y el coeficiente `$\rho = \frac{1+r}{1+\gamma} < 1$`: el propio crecimiento económico diluye el peso de la deuda/PIB permitiendo incluso sostener déficits primarios moderados. En cambio, cuando `$r > \gamma$` `$(\rho > 1)$`, la carga de intereses supera al crecimiento del PIB y la deuda entra en una **trayectoria explosiva** salvo que se generen superávits primarios `$(\tau_t > g_t)$` suficientes; un alza en `$r$` agrava exponencialmente ese servicio de la deuda.

### Solución Ejercicio 2: Equilibrio General y completación analítica

- **a. Definición de Equilibrio General Competitivo:** Asignación óptima de consumo, inversión y trabajo `$\{C_t^*, I_t^*, N_t^*\}$` y precios competitivos `$\{r^*, w_t^*\}$` que, dada la política fiscal `$\{G_t, T_t\}$` y los supuestos de *First Best* (sin externalidades, poder de mercado ni impuestos distorsionantes), garantiza: (1) maximización de utilidad del hogar sujeto a su R.P.I., (2) maximización del valor presente de beneficios de la firma, (3) cumplimiento de la R.P.I. del gobierno y (4) vaciado simultáneo de trabajo `$(N^d = N^s)$`, bienes `$(Y^s = Y^d)$` y crédito.
- **b. Enunciados completos:**
  - *Proposición 1:* **derecha**; **presente `$(t=1)$`**; **1** (por *crowding out* de `$C$` e `$I$` vía mayor `$r^*$` y menor riqueza).
  - *Proposición 2:* **aumento** en `$w^*$`; **aumento** en `$Y^*$`; **caída** en `$r^*$`.
  - *Proposición 3:* **inversión** presente `$(I^d)$`; **caída** sobre `$w^*$`; incremento sobre **`$N^*$`** y **`$Y^*$`** (y sobre `$r^*$` e `$I^*$`).

### Solución Ejercicio 3: Boom tecnológico permanente vs. transitorio

- **a. Desplazamientos:** Al ser permanente (`$\Delta z_1 > 0$` y `$\Delta z_2 > 0$`):
  1. En `$(N, w)$` y `$Y^s$`: Igual que en el choque transitorio, `$\Delta z_1 > 0$` eleva `$PMgN_1$`, desplaza `$N^d$` a la derecha y sube la función de producción, desplazando **`$Y^s$` a la derecha**.
  2. En `$Y^d$`: A diferencia del choque transitorio (donde `$Y^d$` no se movía), aquí **`$\Delta z_2 > 0$` eleva `$PMgK_2$`** y el ingreso futuro `$Y_2$`, disparando tanto la inversión presente `$(I^d)$` como el consumo presente `$(C_1)$`. Por tanto, **`$Y^d$` también se desplaza a la derecha**.
- **b. Comparación:** Como ambas curvas (`$Y^s$` y `$Y^d$`) se desplazan a la derecha, **`$Y^*$` aumenta mucho más** que en el choque transitorio. Sin embargo, `$Y^s$` presiona `$r^*$` a la baja y `$Y^d$` lo presiona al alza, por lo que **el efecto neto sobre `$r^*$` es ambiguo** (depende de qué desplazamiento domine).

### Solución Ejercicio 4: Solución analítica logarítmica

- **a. Problema del consumidor:** Del Lagrangiano se obtienen:
  - **Ecuación de Euler:** `$\frac{1}{C_1} = \beta \frac{1+r}{C_2} \implies C_2 = \beta (1+r) C_1$`.
  - **Condiciones intratemporales:** `$\frac{\eta / N_1}{1 / C_1} = w_1 \implies N_1^s = \frac{\eta C_1}{w_1}$` (y análogamente `$N_2^s = \frac{\eta C_2}{w_2}$`). *(Nota: con utilidad `$-\eta \ln N_t$` creciente en desutilidad, se verifica `$w_t N_t = \eta C_t$` en el margen; nótese que si es `$\ln(h - N_t)$`, el trabajo es acotado por `$h$`.)* Sustituyendo `$C_2$` y los ingresos en la R.P.I. se obtiene `$C_1^*$` proporcional a la riqueza total.
- **b. Problema de la firma:**
  - `$N_1^d = \left(\frac{(1-\alpha)z_1}{w_1}\right)^{\frac{1}{\alpha}} K_1$` y `$N_2^d = \left(\frac{(1-\alpha)z_2}{w_2}\right)^{\frac{1}{\alpha}} K_2$`.
  - `$I_1^d = \left(\frac{\alpha z_2}{r+\delta}\right)^{\frac{1}{1-\alpha}} N_2 - (1-\delta)K_1$`.
- **c. Integración a `$Y^s$` y `$Y^d$`:** Igualando `$N_1^d = N_1^s(r)$` se halla `$N_1^*(r)$` y se sustituye en `$Y_1 = z_1 K_1^\alpha [N_1^*(r)]^{1-\alpha}$` para obtener `$Y^s(r)$`; sumando `$C_1(r) + I_1(r) + G_1$` se obtiene `$Y^d(r)$`.

### Solución Ejercicio 5: Modelo CIA, ilusión monetaria y dominancia fiscal

- **a. Veracidad/Falsedad:** **Falsa (o incompleta/matizable según el canal).** En el modelo CIA básico con precios flexibles y sin distorsiones crediticias, el dinero es neutral en el largo plazo (una variación en `$M$` solo cambia `$P$` proporcionalmente). Sin embargo, el motivo por el cual se demanda dinero en CIA **no** es porque entre en la utilidad, sino por la **restricción transaccional `$(M \ge Pc)$`**; además, si el dinero se usa como impuesto inflación o interactúa con restricciones de crédito `$(X^d)$` y rigideces, sí puede tener efectos reales.
- **b. Homogeneidad e ilusión monetaria:**
  - `$M^d(\lambda P, Y) = \lambda^\epsilon P^\epsilon (Y - hR) = \lambda^\epsilon M^d$` `$\implies$` **homogénea de grado `$\epsilon$` en `$P$`** (y grado `1` en `$(Y-hR)$`).
  - Hay **ilusión monetaria** cuando **`$\epsilon \neq 1$`** (típicamente `$0 < \epsilon < 1$`), porque los saldos reales `$\frac{M^d}{P} = P^{\epsilon - 1}(Y - hR)$` dependen del nivel de precios `$P$`. Solo cuando `$\epsilon = 1$` hay ausencia total de ilusión monetaria.
  - Si cae `$Y$` y el Banco Central fija `$\bar{P}$`, cae `$M^d$`: para mantener el equilibrio `$M^s = M^d$` sin que suban los precios, debe **contraer la oferta monetaria `$(\nabla M^s)$`**.
- **c. Emisión monetaria vs. deuda pública:** Financiar mayor `$G$` con **emisión monetaria `$(\Delta M^s > 0)$`** aumenta la oferta de dinero frente a un producto real de pleno empleo fijo, elevando directamente el nivel de precios **`$P$` (generando inflación)**. En cambio, financiar `$G$` con **deuda pública `$(\Delta B)$`** manteniendo `$M^s$` constante no altera la cantidad de dinero y, bajo **Equivalencia Ricardiana**, los hogares ahorran para pagar los impuestos futuros, sin generar presiones inflacionarias directas por vía monetaria.
