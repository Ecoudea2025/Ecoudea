---
title: "Clase 23: Dinero, Modelo Cash-in-Advance (CIA), Política Monetaria e Inflación"
course: "macroeconomia-i"
order: 23
classType: "clase"
unit: "Unidad 5: Dinero, Política Monetaria e Inflación"
description: "Definición y funciones del dinero, modelo cash-in-advance con crédito para transacciones (Xd), homogeneidad de grado 1 en precios sin ilusión monetaria, Banco Central independiente vs. financiamiento monetario del déficit e inflación/estanflación."
math: true
interactive: true
conceptos: ["Cash-in-Advance", "Ilusión monetaria", "Dominancia fiscal", "Estanflación"]
---

## Motivación y Puente Conceptual

Hasta la **Clase 22** analizamos una economía puramente real donde todos los precios eran relativos y no existía el dinero. Sin embargo, para explicar el nivel general de precios `$(P)$`, la inflación, las tasas de interés nominales y el papel del Banco Central, debemos introducir los activos monetarios.

Siguiendo el Capítulo 12 de Williamson y los Capítulos 15 y 16 de De Gregorio, estudiaremos el **modelo *Cash-in-Advance* (CIA)** con crédito transaccional, demostraremos la **ausencia de ilusión monetaria** (`$M^d$` homogénea de grado 1 en `$P$`), y analizaremos la interacción entre política monetaria y restricción fiscal del gobierno.

---

## 1. Definición, Funciones y Respaldo del Dinero

El dinero se define funcionalmente como *"cualquier cosa o elemento comúnmente aceptado en un momento y lugar para el intercambio"*. Cumple tres funciones esenciales:

1. **Medio de cambio:** Evita el problema de la doble coincidencia de necesidades del trueque.
2. **Unidad de medida (o de cuenta):** Expresa los precios y contratos en una unidad común.
3. **Depósito de valor:** Permite transferir poder adquisitivo hacia el futuro (aunque dominado en retorno por los bonos).

---

## 2. El Modelo *Cash-in-Advance* (CIA) con Crédito para Transacciones

El modelo *cash-in-advance* formaliza la **demanda de dinero por motivo transaccional**: los hogares necesitan liquidez anticipada (o crédito costoso) para adquirir bienes. En su forma básica, los saldos reales deben cubrir el consumo: `$\frac{M}{P} \ge c \iff M \ge P c$`.

En nuestra variante completa distinguimos dos activos financieros:

- **Dinero `$(M)$`:** Tiene tasa de rendimiento nominal igual a **cero**.
- **Bonos `$(B)$`:** Rinden una tasa de interés nominal **`$R$`**.

Además, el hogar puede pagar sus compras usando **crédito para transacciones (`$X^d$`**, por ejemplo tarjetas de crédito), cuyo costo por peso utilizado es **`$q > 0$`**.

### Restricción CIA y Restricción de Recursos de la Economía

1. **Restricción *Cash-in-Advance* (R. CIA):** El gasto total en bienes más la compra de bonos nuevos `$(B^d)$` se financia con el dinero heredado `$(\bar{M})$`, los bonos vencidos con intereses `$(\bar{B}(1+R))$` y el crédito transaccional `$(P X^d)$`:

$$
P(C + I + G) + B^d = \bar{B}(1+R) + \bar{M} + P X^d
$$

2. **Restricción de Recursos de la Economía (R. R. E.):** Incluye además los saldos monetarios demandados al final del período `$(M^d)$` y el costo real de usar crédito `$(P X^d q)$`:

$$
P(C + I + G) + B^d + M^d + P X^d q = \bar{M} + (1+R)\bar{B} + P Y
$$

### Derivación de la Demanda de Dinero `$(M^d)$`

Sustituyendo la **R. CIA** dentro de la **R. R. E.** y cancelando los términos `$\bar{M} + (1+R)\bar{B}$` a ambos lados:

$$
\begin{align*}
\cancel{\bar{M} + (1+R)\bar{B}} + P X^d + M^d + P X^d q &= \cancel{\bar{M} + (1+R)\bar{B}} + P Y \\
(1 + q) P X^d + M^d &= P Y \\
M^d &= P \left[ Y - (1 + q) X^d \right]
\end{align*}
$$

De esta ecuación se deducen las propiedades fundamentales de la demanda de dinero:

- **Ausencia de ilusión monetaria:** `$M^d$` es **homogénea de grado `$1$` en `$P$`** (si los precios se duplican, la demanda nominal de dinero se duplica), mientras que los saldos reales `$\frac{M^d}{P} = Y - (1+q)X^d$` son **homogéneos de grado `$0$` en `$P$`**.
- **Efecto negativo del crédito `$(X^d)$` y su costo `$(q)$`:** Cuanto mayor sea `$X^d$` o `$q$`, menor es `$M^d$`.

---

## 3. Equilibrio en el Mercado de Crédito Transaccional `$(X^d)$` y Tasa `$R$`

El individuo decide cuánto crédito `$X^d$` usar comparando su costo `$(q)$` frente al costo de oportunidad de mantener dinero en lugar de bonos `$(R)$`:

- **Si `$R > q$`:** Conviene mantener bonos y usar crédito para transacciones (`$X^d > 0$`, `$M^d = 0 \implies X^d = \frac{Y}{1+q}$`).
- **Si `$R = q$`:** Indiferencia entre dinero y crédito `$(X^d > 0, M^d > 0)$`.
- **Si `$R < q$`:** El crédito es muy caro; todo se paga en efectivo `$(X^d = 0 \implies M^d = P Y)$`.

Por el lado de la oferta, la producción de servicios crediticios `$X^s(q)$` es creciente en el precio `$q$` `$(\frac{\partial X^s}{\partial q} > 0)$`. En equilibrio, `$q^* = R$` cuando ambos medios de pago coexisten. Si sube la tasa de interés de los bonos `$(\Delta R > 0)$`, aumenta la demanda de crédito `$(\Delta X^d)$` y **cae la demanda de dinero `$(\nabla M^d)$`**.

Así llegamos a la función canónica de demanda de saldos monetarios nominales:

$$
M^d = P \left[ Y - (1 + R) X^d(R) \right] = P \cdot L(Y, R), \qquad \frac{\partial M^d}{\partial P} > 0, \quad \frac{\partial M^d}{\partial Y} > 0, \quad \frac{\partial M^d}{\partial R} < 0
$$

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/demanda-dinero-cia-light.svg" alt="Demanda de dinero Md(P, y, R) desde el origen en el plano (M, P), girando a la izquierda al subir R y a la derecha al subir el ingreso y." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/demanda-dinero-cia-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: demanda nominal de dinero $M^d(P, y, R)$ y sus rotaciones ante cambios en la tasa nominal $R$ y el producto real $y$.</figcaption>
</figure>

---

## 4. Oferta Monetaria, Independencia del Banco Central e Inflación

La oferta monetaria `$(M^s)$` es controlada por el Banco Central, pero su dinámica cambia radicalmente según su grado de autonomía institucional frente al gobierno:

1. **Banco Central Independiente:** Tiene autonomía técnica, legal y administrativa. Sigue una regla de política monetaria con una **variable objetivo** (meta de inflación) y una **variable herramienta** (tasa de interés de intervención). En este régimen, el gobierno no puede financiarse con emisión:

$$
B_{t+1} - B_t = \underbrace{(G_t - T_t)}_{\text{Déficit primario}} + \underbrace{R B_t}_{\text{Servicio de deuda}}
$$

2. **Banco Central No Independiente (Dominancia Fiscal):** Si el Banco Central financia al fisco emitiendo dinero (`$M_t - M_{t-1} > 0$`, señoreaje), la restricción presupuestaria consolidada del gobierno es:

$$
P G_t + (1 + R) B_t = P T_t + B_{t+1} + (M_t - M_{t-1}) \implies B_{t+1} = P G_t - P T_t + (1 + R) B_t - (M_t - M_{t-1})
$$

### Equilibrio Monetario `$(M^s = M^d)$` y Regímenes de Precios

Con oferta monetaria vertical `$M^s$` y demanda `$M^d(Y, R)$` en el plano `$(M, P)$`:

- **Inflación (`$\Delta M > 0$` con `$\Delta Y = 0$`):** El desplazamiento a la derecha de `$M^s$` eleva el nivel de precios de `$P_0^*$` a `$P_1^*$`, manteniendo inalteradas las variables reales (**neutralidad del dinero**).
- **Deflación (`$\nabla M < 0$` con `$\nabla Y = 0$`):** Una contracción monetaria reduce el nivel de precios.
- **Estanflación (*Stagflation*):** Combinación de expansión monetaria `$(\Delta M > 0)$` con caída del producto real (`$\nabla Y < 0$`, por ejemplo tras un choque negativo de oferta o de PTF), lo cual genera simultáneamente recesión y aumento acelerado de los precios `$(\Delta P > 0)$`.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/equilibrio-monetario-light.svg" alt="Equilibrio monetario Ms = Md en el plano (M, P), mostrando cómo una expansión monetaria de M0 a M1 eleva proporcionalmente el nivel de precios de P0* a P1*." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/equilibrio-monetario-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio en el mercado monetario ($M^s = M^d$) y neutralidad monetaria ante una expansión $\Delta M > 0$.</figcaption>
</figure>

### Simulador Interactivo: Dinero CIA, Inflación y Estanflación

Explora cómo reacciona el nivel de precios `$P^*$`, el crédito transaccional `$X^d$` y los saldos reales `$M/P$` ante una expansión monetaria, un alza en la tasa nominal `$R$` o un episodio de estanflación:

<eco-plot model="modelo-cia-monetario"></eco-plot>
