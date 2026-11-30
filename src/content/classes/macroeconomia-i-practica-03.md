---
title: "Práctica 03: Crecimiento Económico (Solow-Swan), Dinero e Inflación (Parcial 3)"
course: "macroeconomia-i"
order: 26
classType: "practica"
unit: "Práctica y Ejercicios"
description: "Ejercicios analíticos estilo Wilman Gómez para el Parcial 3: - Modelo de crecimiento de Solow-Swan y Regla de Oro - Progreso técnico exógeno en estado estacionario - Funciones del dinero y evaluación de activos - Neutralidad del dinero y dicotomía clásica - Ecuación cuantitativa e hiperinflación"
math: true
---

## Lista de ejercicios

1. **Preguntas analíticas de selección múltiple sobre el modelo de Solow-Swan:**
   Seleccione la única opción correcta y justifique brevemente su mecanismo económico:
   - **a.** Según el modelo neoclásico de Solow sin progreso técnico endógeno:
     - i. El modo de producción capitalista genera intrínsecamente fuerzas que conducen a su colapso.
     - ii. Las economías con menor dotación inicial de capital por trabajador convergerán al mismo nivel de estado estacionario que las economías ricas siempre que compartan idénticos parámetros estructurales.
     - iii. Los países desarrollados sufrirán inexorablemente una contracción permanente en sus estándares de vida.
     - iv. Los países en desarrollo no podrán cerrar la brecha de ingresos a menos que eliminen la acumulación de capital.
   - **b.** Considere la ecuación de tasa de crecimiento del producto per cápita en la transición:
     `
     $$
     \gamma_y = \gamma_A + \alpha \gamma_k = \gamma_A + \alpha \left[ s A k_t^{\alpha - 1} - (n + \delta) \right]
     $$
`
     De esta relación se deduce formalmente que:
     - i. Países con mayor ritmo de crecimiento demográfico `$(n)$` exhiben dinámicas de crecimiento per cápita más aceleradas.
     - ii. Economías que renuncian al cambio técnico alcanzan una senda sostenida de mayor acumulación.
     - iii. Una mayor propensión marginal a ahorrar `$(s)$` incrementa la tasa de crecimiento transitoria del producto por trabajador mientras se converge al nuevo estado estacionario.
     - iv. El exponente negativo del capital per cápita induce aceleración sostenida en etapas avanzadas.
   - **c.** En el estado estacionario del modelo de Solow, un país puede contar con un elevado acervo de capital pero experimentar un nivel de consumo y bienestar per cápita subóptimo si:
     - i. La tasa de crecimiento poblacional `$(n)$` supera a la tasa de ahorro bruta `$(s)$`.
     - ii. La tasa de depreciación del capital excede a la tasa de reproducción demográfica.
     - iii. La tasa de ahorro supera el umbral fijado por la **Regla de Oro `$(s > \alpha)$`**, de modo que la inversión de reposición drena recursos del consumo (**ineficiencia dinámica**).
     - iv. La economía asigna recursos a la inversión mediante mercados descentralizados.

2. **Demostración formal de crecimiento en estado estacionario:**
   Considere una función de producción agregada neoclásica `$Y_t = A_t K_t^\alpha L_t^{1-\alpha}$` `$(\alpha \in (0, 1))$`, donde la tecnología y la fuerza laboral crecen a tasas exógenas y constantes `$\frac{\dot{A}_t}{A_t} = x$` y `$\frac{\dot{L}_t}{L_t} = n$`.
   - **a.** Demuestre matemáticamente que en el estado estacionario (senda de crecimiento balanceado) la tasa de crecimiento del producto por habitante `$(y = Y/L)$` está determinada única y exclusivamente por el ritmo del progreso técnico `$(x)$`.
   - **b.** Demuestre que la tasa de expansión de largo plazo del producto agregado `$(Y)$` equivale a la suma de la tasa de progreso técnico y el crecimiento poblacional `$(x + n)$`.

3. **Naturaleza y funciones del dinero: Evaluación de activos:**
   - **a.** Enuncie y desarrolle las tres funciones canónicas que definen al dinero en la economía clásica: medio general de cambio, unidad de cuenta y depósito de valor.
   - **b.** Evalúe con rigor teórico si los siguientes activos e instrumentos satisfacen la definición estricta de dinero:
     - i. Tarjetas de crédito bancarias.
     - ii. Letras de cambio y pagarés comerciales.
     - iii. Criptoactivos no respaldados (por ejemplo, Bitcoin).
     - iv. Pasta básica de cocaína en economías informales o enclaves ilícitos.

4. **Neutralidad del dinero, dicotomía clásica y demanda de saldos reales:**
   - **a.** Explique en qué consiste la **Neutralidad del Dinero** en el largo plazo, precise la **Dicotomía Clásica** entre variables nominales y reales, y justifique por qué sí existen efectos del mundo real sobre el nominal pero no en sentido contrario cuando los precios son flexibles.
   - **b.** Deduzca y explique económicamente por qué la tasa de interés ejerce un efecto negativo sobre la demanda agregada de saldos monetarios reales (`$\frac{\partial (M^d/P)}{\partial r} < 0$` o `$\frac{\partial M^d}{\partial R} < 0$`).

5. **Ecuación cuantitativa del dinero e hiperinflación:**
   Partiendo de la ecuación cuantitativa `$M \cdot V = P \cdot Y$` con velocidad de circulación constante `$(\dot{V}/V = 0)$`:
   - **a.** Derive la relación dinámica entre tasa de inflación `$(\pi)$`, crecimiento monetario `$(\frac{\Delta M}{M})$` y crecimiento del PIB real `$(\frac{\Delta Y}{Y})$`, y enuncie la **regla monetaria de Friedman** para mantener la estabilidad de precios.
   - **b.** Con base en dicha regla, explique analíticamente **por qué existen países muy pobres que experimentan hiperinflaciones** cuando sus gobiernos financian déficits fiscales crónicos con emisión primaria.

---

## Solucionario y Guía Analítica Paso a Paso

### Solución Ejercicio 1: Selección múltiple sobre Solow-Swan

- **a. Opción correcta: `ii`.** El modelo neoclásico predice **convergencia condicional**: economías con idénticos parámetros estructurales `$(s, n, \delta, A)$` convergen al mismo estado estacionario `$(k^*, y^*)$` sin importar su dotación inicial `$k_0$`. Como los países pobres tienen menor `$k_0$`, su producto marginal del capital es mayor y crecen más rápido durante la transición.
- **b. Opción correcta: `iii`.** Un aumento de la tasa de ahorro `$s$` eleva `$s A k_t^{\alpha-1} - (n+\delta)$`, acelerando temporalmente la tasa de crecimiento `$\gamma_y$` durante la transición hacia un nuevo estado estacionario más alto (aunque en el largo plazo `$\gamma_y$` vuelve a depender solo de `$\gamma_A$`).
- **c. Opción correcta: `iii`.** El consumo por trabajador en estado estacionario se maximiza cuando `$PMgK = n + \delta$` (Regla de Oro), lo que en Cobb-Douglas equivale a `$s_{\text{oro}} = \alpha$`. Si `$s > \alpha$`, la economía acumula capital en exceso: producir y reponer la depreciación de ese capital extra absorbe más recursos de los que genera, reduciendo el consumo per cápita (**ineficiencia dinámica**).

### Solución Ejercicio 2: Demostración formal en estado estacionario

- **a. Crecimiento del producto por habitante `$(y = Y/L)$`:**
  Dividiendo la función de producción por `$L_t$`, definimos `$k_t \equiv K_t / L_t$`:
  `
  $$
  y_t = \frac{Y_t}{L_t} = A_t \left(\frac{K_t}{L_t}\right)^\alpha = A_t k_t^\alpha
  $$
`
  Tomando logaritmos naturales y derivando respecto al tiempo `$t$`:
  `
$$
\ln y_t = \ln A_t + \alpha \ln k_t \implies \frac{\dot{y}_t}{y_t} = \frac{\dot{A}_t}{A_t} + \alpha \frac{\dot{k}_t}{k_t}
$$
`
  En la senda de crecimiento balanceado (estado estacionario), `$y_t$` y `$k_t$` crecen a la misma tasa constante `$(\gamma_y = \gamma_k = \gamma)$` para mantener constante la relación capital/producto `$(K/Y)$`. Sustituyendo `$\frac{\dot{A}_t}{A_t} = x$` y `$\gamma_y = \gamma_k$` (con `$\alpha \in (0, 1)$`):
  `
$$
\gamma = x + \alpha \gamma \implies (1 - \alpha)\gamma = x \implies \gamma_y = \frac{x}{1-\alpha}
$$
`
  *(Nota: si el progreso técnico es aumentador de trabajo `$Y_t = K_t^\alpha (A_t L_t)^{1-\alpha}$`, se obtiene directamente `$\gamma_y = x$`.)* En ambos casos, **el crecimiento per cápita de largo plazo depende única y exclusivamente de la tasa de progreso técnico `$x$`** (si `$x = 0$`, `$\gamma_y = 0$`).
- **b. Crecimiento del producto agregado `$(Y_t)$`:**
  Como `$Y_t = y_t L_t$`, tomando logaritmos y derivando respecto a `$t$`:
  `
  $$
  \frac{\dot{Y}_t}{Y_t} = \frac{\dot{y}_t}{y_t} + \frac{\dot{L}_t}{L_t} = \gamma_y + n
  $$
`
  En la especificación aumentadora de trabajo donde `$\gamma_y = x$`, el producto agregado crece exactamente a la tasa **`$x + n$`** (progreso técnico más crecimiento poblacional).

### Solución Ejercicio 3: Naturaleza y funciones del dinero

- **a. Tres funciones canónicas:** (1) **Medio general de cambio** (aceita los intercambios eliminando la doble coincidencia de necesidades del trueque); (2) **Unidad de cuenta** (patrón común en el que se expresan todos los precios y contratos); (3) **Depósito de valor** (vehículo para transferir poder adquisitivo del presente al futuro).
- **b. Evaluación de activos:**
  - **i. Tarjetas de crédito:** **No son dinero.** Son un instrumento de acceso a crédito de corto plazo que difiere el pago; la deuda contraída debe cancelarse posteriormente transfiriendo dinero bancario real.
  - **ii. Letras de cambio y pagarés:** **No son dinero.** Son promesas de pago sujetas a vencimiento, riesgo de contraparte y baja liquidez (no tienen aceptación general e inmediata).
  - **iii. Criptoactivos no respaldados (Bitcoin):** **Dinero deficiente o incompleto.** Aunque sirven limitadamente como medio de cambio en nichos digitales, su altísima volatilidad les impide funcionar como unidad de cuenta estable o depósito de valor confiable.
  - **iv. Pasta básica de cocaína en enclaves ilícitos:** **Dinero informal *de facto*.** Dentro de economías subterráneas aisladas cumple las tres funciones: es aceptada universalmente en el territorio como medio de cambio, fija precios locales (unidad de cuenta) y permite almacenar valor intertemporalmente.

### Solución Ejercicio 4: Neutralidad, Dicotomía Clásica y demanda de dinero

- **a. Neutralidad y Dicotomía Clásica:** La **Dicotomía Clásica** establece que, bajo precios y salarios plenamente flexibles, las variables reales `$(Y, N, w, r, C, I)$` se determinan exclusivamente en el sector real (tecnología, preferencias y dotaciones), mientras las variables nominales `$(P, \pi, i, W)$` se determinan en el sector monetario. Un choque real (por ejemplo, `$\Delta z_1 > 0$`) aumenta `$Y$` y altera `$M^d$`, repercutiendo sobre `$P$` (**del mundo real al nominal**); en cambio, un aumento en `$M^s$` solo eleva `$P$` y `$W$` proporcionalmente sin alterar el salario real `$W/P$` ni el producto (**neutralidad del dinero**).
- **b. Efecto negativo de la tasa de interés sobre `$M^d/P$`:** La tasa de interés representa el **costo de oportunidad** de mantener saldos líquidos que rinden cero interés nominal frente a bonos que rinden `$R$` (o `$i = r + \pi^e$`). Al subir la tasa de interés, mantener efectivo se encarece: los agentes economizan sus saldos monetarios, sustituyen efectivo por bonos o crédito transaccional `$(\Delta X^d)$` y reducen su demanda de dinero real `$(\frac{\partial (M^d/P)}{\partial r} < 0)$`.

### Solución Ejercicio 5: Ecuación cuantitativa e hiperinflación

- **a. Regla monetaria de Friedman:** Tomando logaritmos y diferencias en `$M \cdot V = P \cdot Y$` (con `$\frac{\Delta V}{V} = 0$`):
  `
  $$
  \frac{\Delta M}{M} + \cancel{\frac{\Delta V}{V}} = \frac{\Delta P}{P} + \frac{\Delta Y}{Y} \implies \pi = \frac{\Delta M}{M} - \frac{\Delta Y}{Y}
  $$
`
  Para mantener la estabilidad de precios (`$\pi \approx 0$` o inflación baja controlada), la regla precisa que el Banco Central debe expandir la oferta monetaria a una tasa igual al crecimiento del PIB real `$(\frac{\Delta M}{M} = \frac{\Delta Y}{Y})$`.
- **b. Hiperinflación en países muy pobres:** Los países muy pobres suelen tener **bajo o nulo crecimiento del PIB real** (`$\frac{\Delta Y}{Y} \approx 0$` o negativo) y mercados de deuda poco profundos. Cuando el gobierno enfrenta déficits fiscales crónicos sin poder financiarse con bonos y obliga al Banco Central a emitir dinero `$(\frac{\Delta M}{M} \gg 0)$`, toda la expansión monetaria excede por completo al crecimiento real `$(\frac{\Delta M}{M} - \frac{\Delta Y}{Y} \gg 0)$`, disparando la inflación. A medida que la inflación acelera, cae la demanda de saldos reales (huyendo del impuesto inflación, sube `$V$`), obligando al gobierno a emitir aún más rápido para recaudar el mismo señoreaje y desatando una **espiral hiperinflacionaria**.
