---
title: "Clase 04: Adam Smith, Trabajo Comandado y Teoría de los Componentes"
course: "economia-clasica"
order: 31
classType: "clase"
description: "Los dos problemas del valor en Adam Smith: trabajo comandado como patrón, teoría de los componentes y la circularidad lógica en el beneficio."
bloom: "entender, aplicar, analizar, evaluar"
prerequisites: "economia-clasica-3"
math: true
unit: "Módulo II: Formalización Matricial y Dinámica Clásica"
---

# Adam Smith, Trabajo Comandado y Teoría de los Componentes

## Motivación y Puente Conceptual

> **Conexión previa:** En la **Clase 3** formalizamos los precios de equilibrio y distinguimos el precio relativo del precio monetario. Ahora examinamos cómo **Adam Smith**, fundador de la economía política moderna, intentó responder por primera vez a los dos grandes interrogantes sobre el valor de cambio de las mercancías (Smith, 1958; Bolaños, 2012).

Para Smith, la riqueza de una nación es real y está constituida por el flujo anual de bienes producidos gracias a la división del trabajo y la extensión de los mercados. En una sociedad mercantil donde cada individuo produce apenas una fracción mínima de lo que consume, el poder económico se mide por la capacidad de adquirir el producto del trabajo ajeno en los mercados. Sin embargo, al intentar construir una ciencia cuantitativa de los precios naturales, Smith se enfrenta a dos problemas inseparables:

1. **El problema de la medida del valor:** ¿Cuál es la mejor unidad de cuenta, invariable en el tiempo y ante cambios distributivos, para expresar los precios reales?
2. **El problema de la determinación del precio:** ¿Cuál es la causa última que fija la cuantía del precio natural de cada mercancía?

## El Trabajo Comandado como Unidad Invariable de Medida

Smith descarta el oro y la plata como patrones confiables porque su valor fluctúa con la fertilidad o esterilidad de las minas. Un precio expresado en dinero es apenas un **precio nominal** (mal medido), incapaz de revelar si la riqueza real aumentó o disminuyó entre dos períodos (smith1988). En su lugar, propone como patrón perfecto el **trabajo comandado** `(labour commanded)`: la cantidad de trabajo ajeno que una mercancía permite comprar o disponer en el mercado.

Sea `$p_a$` el precio nominal del bien `$a$` y `$w$` el salario nominal por unidad de trabajo. El **precio real** `$p_{al}$` en unidades de trabajo comandado es:

$$
\begin{align*}
p_{al} = \frac{p_a}{w} \\tag{ec31-1}
\end{align*}
$$

Si en el período `$t$` se tiene `$p_{a(t)} = 10$` unidades de oro con salario `$w_t = 5$`, y en `$t+1$` se observa `$p_{a(t+1)} = 40$` con `$w_{t+1} = 10$`, el precio nominal se cuadruplicó, pero el precio real apenas se duplicó: `$p_{al(t)} = 10/5 = 2$` frente a `$p_{al(t+1)} = 40/10 = 4$` unidades de trabajo comandado (Bolaños, 2012).

> **Error común:** Smith incurre en una ambigüedad crítica al justificar por qué el valor del trabajo sería invariable. En un pasaje lo define como el sacrificio subjetivo constante del obrero `(desutilidad del esfuerzo)`, y en otro lo identifica con una cantidad casi constante de trigo de subsistencia. Como demostrará Ricardo, ambas nociones fallan porque el salario real cambia cuando varían los precios de los alimentos.

## La Teoría de los Componentes y el Paso a la Sociedad Civilizada

Para explicar la causa del precio natural, Smith descarta primero la utilidad subjetiva mediante la **paradoja del valor** (el agua tiene altísimo valor de uso y bajo valor de cambio; el diamante, al revés). Descartada la utilidad, busca la causa en los ingresos generados durante la producción: salarios, beneficios y rentas de la tierra a sus tasas naturales. A esta formulación se le conoce como **teoría de los componentes** o teoría aditiva del valor (Smith, 1988; Sraffa, 1966).

### Definición Formal de la Teoría de los Componentes

En términos nominales, el valor de la producción total del bien `$i$` suma las remuneraciones naturales de trabajo `$L_i$`, capital `$K_i$` y tierra `$T_i$`:

$$
\begin{align*}
P_i = W_i + M_i + Z_i = w L_i + r K_i + z T_i \\tag{ec31-2}
\end{align*}
$$

Al dividir toda la ecuación entre el salario nominal `$w$` para expresar las magnitudes en **trabajo comandado** —donde la tasa real de salario en patrón trabajo es por definición `$w_{ll} = w/w = 1$`, obtenemos el precio real smithiano:

$$
\begin{align*}
P_{il} = L_i + r K_{il} + z_l T_i \\tag{ec31-3}
\end{align*}
$$

### Caso 1: La Sociedad Ruda y Primitiva `($r = 0, z_l = 0$)`

En una sociedad precapitalista sin acumulación de capital ni propiedad privada de la tierra, todo el producto pertenece al trabajador. La ecuación `(3)` se colapsa a:

$$
\begin{align*}
P_{il} = L_i \\tag{ec31-4}
\end{align*}
$$

Aquí se cumple de forma exacta la **teoría del valor-trabajo**: el trabajo que comanda una mercancía `($P_{il}$)` coincide exactamente con el trabajo incorporado en producirla `($L_i$)`. Si cazar un castor cuesta el doble de horas que cazar un ciervo, un castor se intercambia por dos ciervos.

### Caso 2: La Sociedad Civilizada `($r > 0, z_l = 0$)`

Cuando aparece la propiedad privada del capital, los obreros deben compartir el producto con los capitalistas. Si el capital consiste únicamente en salarios adelantados `($K_{il} = w_{ll} L_i = L_i$)`, la ecuación (3) se transforma en:

$$
\begin{align*}
P_{il} = L_i + r L_i = L_i(1 + r) \\tag{ec31-5}
\end{align*}
$$

En la sociedad civilizada, el trabajo comandado por una mercancía supera al trabajo incorporado `($P_{il} > L_i$)` porque el precio debe incorporar la tasa natural de ganancia `$r$`. Smith precisa que el beneficio no es un salario de inspección o dirección, sino un ingreso estrictamente proporcional al valor del capital avanzado (smith1988).

> **Intuición económica:** Para Smith, la teoría del valor-trabajo muere apenas surge el capitalismo. En la sociedad civilizada, una mercancía siempre compra más trabajo vivo del que costó producirla, y esa brecha es precisamente la ganancia del capitalista.

### Reducción a Cantidades de Trabajo Fechadas

¿Qué ocurre cuando en la sociedad civilizada también existen medios de producción materiales (alambre, acero, herramientas)? Smith sostiene que el precio de cualquier insumo se descompone a su vez en salarios, beneficios y rentas. Si abstraemos la renta `($z_l = 0$)`, el precio real de un bien como los alfileres se despliega como una serie convergente de **cantidades de trabajo fechadas**:

$$
\begin{align*}
P_{al} = L_{a1}(1 + r) + L_{a2}(1 + r)^2 + L_{a3}(1 + r)^3 + \dots \\tag{ec31-6}
\end{align*}
$$

donde `$L_{a1}$` es el trabajo directo en la fábrica de alfileres, `$L_{a2}$` el trabajo indirecto para fabricar el alambre, `$L_{a3}$` el trabajo para fundir el acero, y así sucesivamente (Bolaños, 2012). Si `$r = 0$`, la serie se reduce a `$P_{al} = \sum_{k=1}^{\infty} L_{ak}$`. Si `$r > 0$`, toda variación en la tasa de ganancia `$r$` altera el precio natural de todas las mercancías.

## Crítica Lógica: El Círculo Vicioso de la Teoría de los Componentes

Aunque Smith pretende explicar los precios naturales a partir de las tasas naturales de salario, beneficio y renta determinadas previamente en la sociedad, su construcción colapsa en una **causalidad circular** que deja indeterminada la tasa de ganancia (Deleplace, 2007; Bolaños, 2012).

Observemos la contradicción algebraica comparando la ecuación `(5)` con la definición de la tasa de ganancia:

$$
\begin{align*}
\text{Desde los componentes:} \quad P_{il} &= L_i(1 + r) \implies r \text{ determina } P_{il} \\tag{ec31-7} \\
\text{Desde el excedente:} \quad r &= \frac{P_{il} - L_i}{L_i} \implies P_{il} \text{ determina } r \\tag{ec31-8}
\end{align*}
$$

Para calcular el precio natural `$P_{il}$` mediante (7) necesitamos conocer primero la tasa de ganancia `$r$`. Pero en una economía de mercado, la ganancia es el residuo en valor que queda tras restar los salarios pagados del precio del producto, por lo que calcular `$r$` mediante (8) exige conocer previamente `$P_{il}$`. La misma indeterminación afecta a la renta de la tierra `$z_l$`, la cual Smith presenta unas veces como causa exógena del precio y otras como ingreso monopólico dependiente del precio agrícola.

| Visión de Smith | Mecanismo Propuesto | Falla Lógica Identificada |
| :--- | :--- | :--- |
| **Unidad de medida** | Trabajo comandado `($p_a / w$)` | El valor del salario varía cuando cambian los precios de las subsistencias |
| **Determinación de `$P_{il}$`** | Adición independiente de `$w, r, z$` | Circularidad entre `$P_{il}$` y `$r$`; no hay determinación independiente de `$r$` |
| **Efecto de cambios en `$w$` o `$r$`** | Un alza salarial sube uniformemente todos los precios | Ignora las distintas composiciones de capital entre sectores (crítica de Ricardo) |

> **Advertencia metodológica:** Esta circularidad no invalida el genio analítico de Smith, quien planteó correctamente la primacía de la distribución sobre los precios. Sin embargo, mostró que la teoría de los precios y la de la distribución no pueden resolverse secuencialmente sumando ingresos aislados; exigen un tratamiento simultáneo en la esfera de la producción.

## Mini-glosario

- **Trabajo comandado (`labour commanded`):** Cantidad de trabajo asalariado ajeno que el poseedor de una mercancía puede adquirir en el mercado.
- **Precio real (Smith):** Precio nominal dividido entre el salario nominal `($p_{al} = p_a / w$)`.
- **Teoría de los componentes:** Tesis smithiana según la cual el precio natural resulta de sumar los ingresos naturales (salarios, beneficios y rentas) generados en la producción.
- **Sociedad ruda y primitiva:** Modelo abstracto sin capital ni propiedad de la tierra donde rige estrictamente la teoría del valor-trabajo `($P_{il} = L_i$)`.
- **Trabajo fechado:** Descomposición recursiva del precio de un bien en las cantidades de trabajo directo e indirecto aplicadas en períodos sucesivos hacia atrás, ponderadas por `$(1+r)^t$`.

> **Siguiente paso:** En la **Clase 5** estudiaremos cómo **David Ricardo** rompe el círculo vicioso de Smith trasladando el análisis desde el intercambio hacia la esfera de la producción, primero con el **modelo trigo-trigo** y luego con la **teoría del valor-trabajo** y su versión modificada.
