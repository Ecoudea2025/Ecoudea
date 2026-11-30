---
title: "Práctica 01: Consumo Intertemporal, Liquidez, Ciclo de Vida e Inversión (Parcial 1)"
course: "macroeconomia-i"
order: 24
classType: "practica"
unit: "Práctica y Ejercicios"
description: "Ejercicios analíticos estilo Wilman Gómez para el Parcial 1: - Trampa de liquidez e impaciencia - Preferencias Cobb-Douglas y CRRA - Teoría del ciclo de vida y reforma pensional - Destrucción de capital y costos de ajuste - q de Tobin con expectativas e incertidumbre"
math: true
---

## Lista de ejercicios

1. **Consumidor impaciente y trampa de liquidez (Análisis de bienestar):**
   Considere un consumidor que vive dos períodos `$(t = 1, 2)$`, con una fuerte preferencia por el consumo presente (alta impaciencia, `$\beta$` bajo o `$\alpha_1 > \alpha_2$`), de modo que en ausencia de fricciones desearía endeudarse hoy `$(C_1^* > Y_1)$`. Suponga que el consumidor enfrenta una **restricción cuantitativa de liquidez** (no puede acceder al mercado de crédito ni endeudarse).
   - **a.** Explique qué ocurre con su senda óptima de consumo intertemporal `$(C_1, C_2)$` y con su nivel de ahorro `$S_1$`.
   - **b.** Analice qué sucede con su nivel de utilidad alcanzada frente al óptimo sin restricciones (`$I_1$` vs. `$I_2$`) y justifique por qué un consumidor más propenso a consumir en el período 1 sufre una mayor pérdida de bienestar que un consumidor paciente.
   - **c.** ¿Cómo cambia su respuesta si en lugar de una prohibición absoluta de crédito existe una **prima de riesgo de impago** tal que la tasa de endeudamiento es `$r_1 = \frac{r_0}{p} > r_0$`? Distinga entre *First Best* y *Second Best*.

2. **Consumo Cobb-Douglas, utilidad CRRA e incertidumbre:**
   Se tiene la siguiente función de consumo óptimo proveniente de una función de utilidad Cobb-Douglas en `$N$` períodos:
   $$
   C_i^* = \alpha_i (1 + r)^{i-1} \left[ \sum_{j=1}^{N} \frac{Y_j (1 - \tau_j)}{(1 + r)^{j-1}} \right], \qquad i = 1, 2, \dots, N
   $$
   siendo `$\tau_i$` la tasa impositiva sobre el ingreso en cada período `$i$`, con `$\alpha_1 > \alpha_2 > \dots > \alpha_N$` y `$\sum_{i=1}^N \alpha_i = 1$`.
   - **a.** Explique el significado económico de la condición `$\alpha_1 > \alpha_2 > \dots > \alpha_N$`.
   - **b.** Calcule las propensiones marginales a consumir en el período `$1$` ante un choque de ingreso **transitorio** `$(\Delta Y_1 > 0)$` y ante un choque **permanente** (`$\Delta Y_j = \Delta Y$` para todo `$j$`), y explique por qué difieren.
   - **c.** Explique la importancia y utilidad de emplear la función **CRRA** `$(U(C_t) = \frac{C_t^{1-\theta}}{1-\theta})$` en el análisis del consumo macroeconómico frente a la función keynesiana simple.

3. **Teoría del Ciclo de Vida y Reforma Pensional (Análisis aplicado):**
   Con base en el modelo de `$N = 80$` períodos, suponga que la vida del individuo se divide en tres etapas:
   - `$i = 1, 2, \dots, 25$`: no produce, solo consume.
   - `$i = 26, 27, \dots, 60$`: etapa productiva (recibe ingresos laborales).
   - `$i = 61, 62, \dots, 80$`: etapa de jubilación (no produce, vive de sus activos/pensión), y muere al final del período `80`.
   - **a.** Si el individuo recibe un aumento permanente de ingresos únicamente durante su etapa productiva (`$\Delta Y_i = \Delta \bar{Y}$` para `$i = 26, \dots, 60$`), formule la expresión de la propensión marginal a consumir en el período `$i$` durante dicha etapa e interprete por qué no consume todo el incremento adicional cada año.
   - **b.** Explique la **importancia de la teoría del ciclo de vida para el diseño de políticas pensionales**. Ante una reforma pensional urgente, analice qué políticas deben seguirse (edad de jubilación, tasa de ahorro/cotización, transición demográfica) y sus implicaciones macroeconómicas sobre el ahorro agregado.

4. **Destrucción de capital, costos de ajuste y velocidad de transición `$(\epsilon)$`:**
   Suponga una economía que sufre un choque adverso (por ejemplo, un desastre natural) que destruye parte de su stock de capital instalado `$(\nabla K_t)$`. La firma enfrenta la siguiente función de costos de ajuste cuadráticos al invertir:
   $$
   C(I) = \varphi (K_{t+1} - K^*)^2 + (1 - \varphi)(K_{t+1} - K_t)^2, \qquad \varphi \in (0, 1)
   $$
   donde `$K^* = \left(\frac{\beta A}{\delta + r}\right)^{\frac{1}{1-\beta}}$` es el acervo de capital óptimo de largo plazo.
   - **a.** Derive `$I_t^* \equiv K_{t+1} - K_t$` minimizando `$C(I)$` y explique qué representa el parámetro `$\varphi$` (o `$\epsilon$`) como velocidad de ajuste.
   - **b.** Explique cómo opera el modelamiento de costos cuando un choque destruye capital `$(K_t \ll K^*)$` y analice **qué ocurre con la trayectoria de inversión en varios períodos cuando `$\epsilon$` es muy alto frente a cuando `$\epsilon$` es bajo** (¿por qué un `$\epsilon$` alto concentra el cierre de la brecha mientras uno bajo suaviza la inversión en el tiempo?).
   - **c.** Calcule `$\frac{\partial I^*}{\partial r}$`, verifique su signo e interprete económicamente el resultado.

5. **Teoría `$q$` de Tobin con expectativas e incertidumbre:**
   En un marco dinámico con incertidumbre, la `$q$` marginal de Tobin adopta la forma:
   $$
   q_t = \mathbb{E}_t \left[ \sum_{j=1}^{\infty} \frac{\alpha A_{t+j} K_{t+j}^{\alpha-1} - \delta}{(1 + r)^{j-1}} \right]
   $$
   - **a.** Explique la interpretación económica de `$q_t$` y por qué las expectativas futuras sobre la productividad `$(A_{t+j})$` alteran la inversión **hoy** incluso antes de que ocurra el cambio tecnológico.
   - **b.** Suponga que la productividad futura puede tomar solo dos valores: un escenario optimista `$\bar{A}$` con probabilidad `$\theta$` y un escenario pesimista `$\underline{A}$` con probabilidad `$1 - \theta$`. Escriba explícitamente `$\mathbb{E}_t[q_t]$` bajo esta estructura y analice qué ocurre con la inversión presente si aumenta la incertidumbre o cae `$\theta$`.

---

## Solucionario y Guía Analítica Paso a Paso

### Solución Ejercicio 1: Consumidor impaciente y trampa de liquidez

- **a. Senda de consumo y ahorro:** Al estar impedido de endeudarse `$(S_1 \ge 0)$`, el consumidor impaciente que desearía elegir `$C_1^* > Y_1$` choca contra la restricción en la esquina: no puede traer ingresos futuros al presente. Por lo tanto, queda obligado a consumir exactamente su dotación corriente en cada período (`$C_1 = Y_1$` y `$C_2 = Y_2$`) con ahorro nulo `$(S_1 = 0)$`.
- **b. Utilidad y pérdida de bienestar:** En el espacio `$(C_1, C_2)$`, la asignación `$(Y_1, Y_2)$` se ubica sobre una curva de indiferencia estrictamente inferior `$(I_1 < I_2)$` a la tangencia del óptimo libre `$(C_1^*, C_2^*)$`. A mayor propensión a consumir en el período `$1$` (mayor impaciencia), mayor es la distancia entre el consumo deseado `$C_1^*$` y la dotación `$Y_1$`, y más pronunciada es la pendiente de la curva de indiferencia en la esquina `$(RMS_{C_1, C_2} > 1 + r)$`: por ello, la pérdida de utilidad es mayor cuanto más impaciente sea el agente.
- **c. Prima de riesgo `$(r_1 = r_0/p)$`:** Cuando el crédito existe pero a una tasa mayor por riesgo de impago `$(p < 1 \implies r_1 > r_0)$`, la restricción presupuestaria rota en sentido horario alrededor de la dotación `$(Y_1, Y_2)$` para los prestatarios, contrayendo el conjunto factible. El consumidor logra acceder a algún crédito y alcanza un nivel de utilidad superior al de la autarquía `$(C_1 = Y_1)$`, pero estrictamente inferior al óptimo sin fricciones (*First Best*): esa nueva solución con tasa encarecida es un **Second Best**.

### Solución Ejercicio 2: Consumo Cobb-Douglas, CRRA e incertidumbre

- **a. Significado de `$\alpha_1 > \alpha_2 > \dots > \alpha_N$`:** Refleja la **impaciencia intertemporal** (o descuento subjetivo del futuro). El consumidor asigna una mayor ponderación marginal a consumir en los períodos más cercanos que en los más lejanos.
- **b. Propensiones marginales a consumir en `$i = 1$`:**
  - Choque transitorio (`$\Delta Y_1 > 0$`, resto cero):
    `
    $$
    PMC_{\text{trans}} = \frac{\partial C_1^*}{\partial Y_1} = \alpha_1 (1 - \tau_1)
    $$
`
  - Choque permanente (`$\Delta Y_j = \Delta Y$` para todo `$j$`):
    `
$$
PMC_{\text{perm}} = \frac{d C_1^*}{d Y} = \alpha_1 \sum_{j=1}^N \frac{1 - \tau_j}{(1+r)^{j-1}}
$$
`
  - **Comparación:** `$PMC_{\text{perm}} > PMC_{\text{trans}}$` porque ante un choque transitorio el hogar suaviza su consumo ahorrando la mayor parte del ingreso extra para períodos futuros; ante un choque permanente, toda la riqueza intertemporal se expande de forma duradera y permite elevar el consumo hoy en una proporción mucho mayor.
- **c. Utilidad de la función CRRA:** A diferencia de la función keynesiana miope `$(C = \bar{C} + c Y)$`, la CRRA `$(U(C_t) = \frac{C_t^{1-\theta}}{1-\theta})$` es estrictamente cóncava `$(U'' < 0)$` y posee **aversión relativa al riesgo constante `$(\theta)$`**. Esto permite modelar simultáneamente el deseo de **suavizamiento del consumo** frente a saltos bruscos y determinar analíticamente cuándo domina el efecto sustitución (`$\theta > 1$`, `$\frac{\partial C_1^*}{\partial r} < 0$`) o el efecto ingreso `$(\theta < 1)$` ante cambios en la tasa de interés.

### Solución Ejercicio 3: Ciclo de Vida y Reforma Pensional

- **a. `$PMC$` durante la etapa productiva:** Durante `$i \in [26, 60]$`, un aumento permanente `$\Delta \bar{Y}$` a lo largo de los 35 años productivos eleva la riqueza intertemporal en `$\Delta W = \Delta \bar{Y} \sum_{j=26}^{60} \frac{1-\tau_j}{(1+r)^{j-1}}$`, por lo que:
  `
  $$
  PMC_{\text{etapa 2}} = \alpha_i (1+r)^{i-1} \sum_{j=26}^{60} \frac{1 - \tau_j}{(1+r)^{j-1}}
  $$
`
  El individuo **no consume todo el aumento hoy** porque debe ahorrar una fracción sustancial durante su vida laboral (etapa II) para financiar su consumo constante durante la jubilación (etapa III, años 61 a 80), cuando su ingreso laboral cae a cero.
- **b. Importancia para las pensiones y reforma pensional:** La teoría del ciclo de vida demuestra que el ahorro privado y los sistemas pensionales existen para **transferir poder adquisitivo desde los años productivos hacia la vejez**. Ante el envejecimiento poblacional (mayor esperanza de vida) y déficits actuariales, una reforma pensional debe: (1) ajustar la **edad de jubilación** (acortando el tramo de desahorro y ampliando el de contribución), (2) elevar la **tasa de cotización/ahorro obligatorio** durante la etapa II para evitar caídas abruptas del consumo en la vejez, y (3) fortalecer mecanismos de capitalización que impulsen el ahorro agregado y la acumulación de capital de largo plazo.

### Solución Ejercicio 4: Destrucción de capital y costos de ajuste

- **a. Derivación de `$I_t^*$`:** Derivando `$C(I)$` respecto a `$K_{t+1}$` e igualando a cero:
  `
  $$
  \frac{\partial C}{\partial K_{t+1}} = 2\varphi(K_{t+1} - K^*) + 2(1-\varphi)(K_{t+1} - K_t) = 0
  $$
`
  Dividiendo por `2` y agrupando `$K_{t+1}$`:
  `
$$
K_{t+1} - K_t = \varphi (K^* - K_t) \implies I_t^* = \varphi (K^* - K_t)
$$
`
  Aquí `$\varphi$` (análogo a `$\epsilon \in (0, 1]$`) es la **velocidad de ajuste**: mide qué fracción de la brecha entre el capital deseado `$K^*$` y el actual `$K_t$` cierra la firma en cada período.
- **b. Choque destructor de capital y rol de `$\epsilon$` `$(\varphi)$`:** Cuando un choque destruye capital, `$K_t$` cae muy por debajo de `$K^*$`, generando una brecha positiva masiva `$(K^* - K_t \gg 0)$`. En la función de costos, el término `$\varphi(K_{t+1}-K^*)^2$` penaliza quedarse lejos del óptimo productivo, mientras que `$(1-\varphi)(K_{t+1}-K_t)^2$` penaliza instalar demasiado capital de golpe en un solo período.
  - Si `$\epsilon$` `$(\varphi)$` es **bajo**, los costos de instalación rápida pesan mucho: la firma dosifica la inversión suavemente en muchos períodos.
  - Si `$\epsilon$` `$(\varphi)$` es **muy alto** (cercano a `1`), la firma valora mucho más cerrar la brecha productiva que el costo de instalación, por lo que concentra el esfuerzo inversor en los primeros períodos; aun así, mientras exista cualquier fricción `$(\epsilon < 1)$` tras una destrucción severa de capital, el stock `$K_t$` converge asintóticamente a `$K^*$` a lo largo de varios períodos.
- **c. Derivada respecto a `$r$`:**
  `
  $$
  \frac{\partial I_t^*}{\partial r} = \varphi \left(\frac{1}{1-\beta}\right) \left(\frac{\beta A}{\delta + r}\right)^{\frac{\beta}{1-\beta}} \left[ -\frac{\beta A}{(\delta + r)^2} \right] < 0
  $$
`
  **Signo negativo:** Un aumento de la tasa de interés real eleva el costo de uso del capital `$(\delta + r)$`, reduce el stock de capital deseado `$K^*$` y contrae la inversión óptima en el período presente.

### Solución Ejercicio 5: Teoría `$q$` de Tobin con expectativas

- **a. Interpretación y papel de las expectativas:** `$q_t$` representa el valor presente descontado de los productos marginales netos futuros que generará una unidad adicional de capital instalada hoy, en relación con su costo de reposición `$(1)$`. Si las firmas esperan hoy que la productividad futura `$(A_{t+j})$` aumentará, sube inmediatamente el numerador esperado de `$q_t$`: cuando `$q_t > 1$`, resulta rentable expandir la inversión **hoy** para llegar al futuro con mayor capacidad instalada.
- **b. Escenarios binarios e incertidumbre:** Bajo el escenario optimista `$\bar{A}$` (probabilidad `$\theta$`) y adverso `$\underline{A}$` (probabilidad `$1 - \theta$`):
  `
  $$
  \mathbb{E}_t[q_t] = \sum_{j=1}^{\infty} \frac{\alpha \left[ \theta \bar{A} + (1-\theta)\underline{A} \right] K_{t+j}^{\alpha-1} - \delta}{(1+r)^{j-1}}
  $$
`
  Si aumenta el pesimismo (cae `$\theta$`) o sube la prima de riesgo/incertidumbre exigida en el denominador (`$r$` efectivo más alto), `$\mathbb{E}_t[q_t]$` disminuye, acercándose o cayendo por debajo de `1`, lo que frena inmediatamente el ritmo de inversión presente.
