---
title: "Clase 22: Estática Comparativa en el Modelo Intertemporal Real — Choques de Gasto, Capital, PTF e Incertidumbre"
course: "macroeconomia-i"
order: 22
classType: "clase"
unit: "Unidad 4: Modelo Intertemporal Real y Equilibrio General"
description: "Análisis de estática comparativa paso a paso en el equilibrio general intertemporal real ante choques de gasto público, destrucción de capital, PTF corriente (RBC), expectativas futuras con incertidumbre y tasa de depreciación."
math: true
interactive: true
conceptos: ["Estática comparativa", "Ciclos económicos reales (RBC)", "Efecto desplazamiento", "Tasa de sacrificio"]
---

## Motivación y Puente Conceptual

En la clase anterior construimos la arquitectura completa del **modelo intertemporal real** a partir de las decisiones óptimas de hogares, firmas y gobierno. Ahora utilizaremos ese sistema acoplado —el mercado de trabajo `$(N_1, w_1)$` y el mercado de bienes `$(Y_1, r)$`— para realizar **estática comparativa**.

El objetivo es responder con rigor algebraico y gráfico qué ocurre simultáneamente con las seis variables endógenas clave `$(Y^*, r^*, N^*, w^*, C^*, I^*)$` cuando la economía recibe cuatro choques fundamentales:

1. Un aumento transitorio del gasto público `$(\Delta G_1 > 0)$`.
2. Una destrucción o caída del stock inicial de capital `$(\nabla K_1 < 0)$`.
3. Un choque positivo transitorio de la Productividad Total de los Factores `$(\Delta z_1 > 0)$`.
4. Un cambio en las expectativas e incertidumbre sobre la PTF futura `$(E[\Delta z_2] > 0)$`.

Adicionalmente, analizaremos el impacto de variaciones en la tasa de depreciación `$(\delta)$` y aclararemos el contraste con la **tasa de sacrificio** en contextos de desinflación y rigideces nominales.

---

## Simulador Interactivo: Estática Comparativa en Vivo

Usa los botones de escenario o desliza los parámetros para observar en tiempo real cómo se desplazan las curvas en ambos mercados y cómo cambian las seis variables endógenas respecto al equilibrio base (trazos punteados):

<eco-plot model="modelo-intertemporal-real"></eco-plot>

---

## Regla de Oro para Resolver la Estática Comparativa

Ante cualquier choque exógeno, sigue siempre esta secuencia ordenada para no perder el rastro de ningún efecto cruzado:

1. **Impacto inicial a `$r$` constante:** Identifica si el choque desplaza `$N^d$`, `$N^s(r)$` y/o la función de producción (lo que mueve **`$Y^s$`**), o si altera `$C_1$`, `$I_1$` o `$G_1$` (lo que mueve **`$Y^d$`**).
2. **Nuevo equilibrio en el mercado de bienes `$(Y_1, r)$`:** Encuentra el nuevo cruce entre `$Y^d$` y `$Y^s$` para determinar los signos de **`$\Delta Y^*$` y `$\Delta r^*$`.
3. **Retroalimentación hacia el mercado laboral `$(N_1, w_1)$`:** Traslada el cambio en la tasa de interés `$\Delta r^*$` hacia la oferta laboral `$N^s(r^*)$` (efecto de sustitución intertemporal del ocio) y lee los signos finales de `$\Delta N^*$` y `$\Delta w^*$`.
4. **Descomposición del gasto `$(C^*, I^*)$` y coherencia:** Verifica qué ocurre con el consumo y la inversión privados usando `$\Delta r^*$`, el cambio en la riqueza y la identidad `$Y^* = C^* + I^* + G_1$`.

---

## Choque 1: Aumento Transitorio del Gasto Público `$(\Delta G_1 > 0)$`

Supongamos que el gobierno incrementa su gasto presente de `$G_1$` a `$G_1' > G_1$`, manteniendo inalterado el gasto futuro `$G_2$`.

### Paso 1: Desplazamientos iniciales

- **Efecto sobre `$Y^d$`:** Por la restricción presupuestaria intertemporal del gobierno, `$\Delta G_1$` exige un aumento equivalente en el valor presente de los impuestos `$(\Delta T_1 + \frac{\Delta T_2}{1+r} = \Delta G_1)$`. Si `$PMC \in (0, 1)$`, el desplazamiento horizontal total de la demanda agregada `$(\Delta)$` satisface:

$$
\Delta = \Delta G_1 - PMC \cdot \Delta G_1 + PMC \cdot \Delta \implies (1 - PMC)\Delta = (1 - PMC)\Delta G_1 \implies \Delta = \Delta G_1
$$

El **multiplicador de demanda** es exactamente `$m_d = \frac{\Delta}{\Delta G_1} = 1$`: la curva `$Y^d$` se desplaza hacia la derecha en exactamente `$\Delta G_1$`.

- **Efecto sobre `$N^s$` y `$Y^s$`:** Al subir el valor presente de los impuestos, cae la riqueza intertemporal del hogar. Como el ocio es un bien normal, el hogar reduce su ocio presente y aumenta su oferta laboral para todo `$w_1$` y `$r_1$` dado: `$N^s(r_1)$` se desplaza a la derecha y, en consecuencia, `$Y^s$` también se desplaza hacia la derecha.

### Paso 2: Nuevo equilibrio en bienes y retroalimentación laboral

Como el choque es **transitorio**, el impacto sobre la riqueza de toda la vida es pequeño en comparación con el aumento directo en el gasto corriente. Por tanto, el desplazamiento a la derecha de `$Y^d$` es mayor que el desplazamiento a la derecha de `$Y^s$`.

- En el mercado de bienes `$(Y_1, r)$`: **`$Y^*$` sube** y **`$r^*$` sube** `$(r_1^* \to r_2^*)$`. Sin embargo, como `$Y^s$` tiene pendiente positiva, el equilibrio final aumenta menos que el desplazamiento horizontal `$\Delta G_1$`: el **multiplicador total del gasto público es menor que `$1$`** `$(0 < \frac{\Delta Y^*}{\Delta G_1} < 1)$`.
- En el mercado laboral `$(N_1, w_1)$`: Al subir la tasa de interés a `$r_2^*$`, la sustitución intertemporal del ocio empuja `$N^s$` aún más a la derecha `$(N_2^s(r_1) \to N_2^s(r_2))$`. Así, **`$N^*$` sube** y **`$w^*$` cae** inequívocamente.
- **Crowding out (efecto desplazamiento):** El alza de `$r^*$` encarece el consumo presente y el costo de uso del capital, reduciendo tanto **`$C^*$` `$(-)$`** como **`$I^*$` `$(-)$`**.

> **Intuición económica:** El gasto público transitorio no es un "almuerzo gratis": expande el PIB, pero a costa de desplazar (*crowding out*) consumo privado e inversión futura, reducir el salario real y exigir más horas trabajadas con menor ocio.

---

## Choque 2: Caída del Stock Inicial de Capital `$(\nabla K_1 < 0)$`

Supongamos que un desastre natural o una guerra destruye parte del capital inicial `$(K_1' < K_1)$`, manteniendo constantes `$z_1, z_2, G_1, G_2$`.

### Paso 1: Desplazamientos iniciales

- **Efecto sobre `$N^d$` y `$Y^s$`:** Con menos capital por trabajador, cae el producto marginal del trabajo `$(PMgN)$`. La demanda de trabajo `$N^d$` se desplaza hacia la **izquierda**, y la función de producción `$z_1 K_1^\alpha N_1^{1-\alpha}$` cae. Por lo tanto, `$Y^s$` se desplaza hacia la **izquierda**.
- **Efecto sobre `$I_1$` y `$Y^d$`:** Como `$K_2 = (1-\delta)K_1 + I_1$`, una reducción de `$K_1$` deja menos capital sobreviviente para el período `$2$`, elevando `$PMgK_2$` para cualquier `$I_1$` dado. Las firmas desean invertir más para reponer el capital destruido, por lo que `$I^d$` sube y **`$Y^d$` se desplaza hacia la derecha**.

### Paso 2: Nuevo equilibrio general

- En el mercado de bienes `$(Y_1, r)$`: Como `$Y^s$` va a la izquierda y `$Y^d$` va a la derecha, **`$r^*$` sube inequívocamente** `$(+)$`. En cambio, el efecto sobre **`$Y^*$` es ambiguo `$(+/-)$`**: depende de si domina la contracción productiva `$(Y^s)$` o el auge de reconstrucción `$(Y^d)$`.
- En el consumo e inversión: Al subir `$r^*$`, **`$C^*$` cae `$(-)$`**. Respecto a la inversión, aunque el alza de `$r^*$` la frena parcialmente, **`$I^*$` sube `$(+)$`** en el equilibrio neto porque el retorno marginal de reponer el capital escaso domina.
- En el mercado laboral `$(N_1, w_1)$`: `$N^d$` se contrae a la izquierda y `$N^s(r^*)$` se expande a la derecha por el alza de `$r^*$`. En consecuencia, **`$w^*$` cae `$(-)$`** con certeza, mientras que el efecto sobre `$N^*$` depende de la fuerza relativa de ambos desplazamientos (en el caso estándar donde la caída de `$N^d$` supera al efecto sustitución intertemporal en `$N^s$`, **`$N^*$` cae `$(-)$`**).

---

## Choque 3: Choque Positivo Transitorio de la PTF `$(\Delta z_1 > 0)$` — Modelo RBC

Este es el choque central de la teoría de los **Ciclos Económicos Reales (RBC)**. Un avance tecnológico transitorio, una mejora regulatoria o una caída en el precio de la energía eleva `$z_1$` hoy `$(z_1' > z_1)$`, sin cambiar `$z_2$`.

### Paso 1: Cambio en remuneraciones y asignaciones factoriales

- **Remuneración factorial y demanda laboral:** Al aumentar `$z_1$`, el producto marginal del trabajo `$PMgN = (1-\alpha) z_1 K_1^\alpha N_1^{-\alpha}$` aumenta para todo `$N_1$`. Esto desplaza la demanda de trabajo `$N^d$` hacia la **derecha**.
- **Función de producción y oferta agregada:** La función `$Y_1 = z_1 K_1^\alpha N_1^{1-\alpha}$` rota hacia arriba: se produce más con los mismos factores. Por ende, para cada tasa `$r$`, el empleo y el producto de equilibrio laboral aumentan, desplazando **`$Y^s$` hacia la derecha**.
- **Demanda agregada `$(Y^d)$`:** Como el choque es transitorio (`$z_2$` no cambia) y el ingreso corriente `$Y_1$` se determina endógenamente dentro del equilibrio, la curva `$Y^d$` **permanece fija** en el plano `$(Y_1, r)$`.

### Paso 2: Nuevo equilibrio y hechos estilizados del ciclo económico

- En el mercado de bienes `$(Y_1, r)$`: El desplazamiento a la derecha de `$Y^s$` sobre una `$Y^d$` fija hace que **`$Y^*$` suba `$(+)$`** y **`$r^*$` caiga `$(-)$`**.
- En consumo e inversión: La caída de la tasa de interés real `$r^*$` (sumada al mayor ingreso corriente) estimula tanto el consumo como la inversión: **`$C^*$` sube `$(+)$`** y **`$I^*$` sube `$(+)$`**.
- En el mercado laboral `$(N_1, w_1)$`: La caída de `$r^*$` desplaza ligeramente `$N^s$` hacia la izquierda (el hogar quiere algo más de ocio presente al bajar el retorno del ahorro). Sin embargo, el empuje directo de `$N^d$` a la derecha domina empíricamente, por lo que **`$w^*$` sube `$(+)$`** con certeza y **`$N^*$` sube `$(+)$`**.

> **Intuición económica (Conexión RBC):** Un choque positivo transitorio de PTF predice exactamente los comovimientos empíricos del ciclo económico: cuando el PIB `$(Y)$` sube, el consumo `$(C)$`, la inversión `$(I)$`, el empleo `$(N)$`, el salario real `$(w)$` y la productividad media del trabajo `$(Y/N)$` son todos **procíclicos**, mientras que la tasa de interés real actúa como mecanismo equilibrador contracíclico.

---

## Choque 4: Expectativas e Incertidumbre sobre la PTF Futura `$(E[\Delta z_2] > 0)$`

¿Qué ocurre si hoy no cambia nada en la tecnología presente (`$z_1$` y `$K_1$` fijos), pero los agentes reciben noticias de que la productividad futura aumentará `$(E[\Delta z_2] > 0)$`?

### Paso 1: Incorporación formal de incertidumbre y expectativas

Supongamos que `$z_2$` es una variable aleatoria con dos escenarios posibles: un escenario de alta innovación `$z_2^A$` con probabilidad `$p \in (0, 1)$`, y un escenario base `$z_2^B < z_2^A$` con probabilidad `$1 - p$`:

$$
\mathbb{E}[z_2] = p \cdot z_2^A + (1 - p) \cdot z_2^B
$$

La firma decide su inversión `$I_1$` hoy maximizando el valor presente esperado de los beneficios, igualando el costo marginal al **beneficio marginal esperado**:

$$
\mathbb{E}[PMgK_2(K_2, z_2, N_2)] - \delta = r
$$

Si una noticia favorable eleva la probabilidad `$p$` de innovación (o el valor `$z_2^A$`), aumenta `$\mathbb{E}[z_2]$` y, por ende, sube el producto marginal esperado del capital futuro `$\mathbb{E}[PMgK_2]$`.

### Paso 2: Efectos en el equilibrio presente

- **Desplazamiento de `$Y^d$`:** Al subir `$\mathbb{E}[PMgK_2]$`, las firmas demandan más bienes de inversión hoy (`$I^d$` sube) para llegar al período `$2$` con mayor capacidad productiva. Asimismo, los hogares anticipan mayor ingreso futuro `$Y_2$` y tienden a consumir más hoy. Ambos canales desplazan **`$Y^d$` hacia la derecha**, mientras que **`$Y^s$` permanece fija** porque `$z_1$` y `$K_1$` no cambiaron hoy.
- **Mercado de bienes `$(Y_1, r)$`:** **`$Y^*$` sube `$(+)$`** y **`$r^*$` sube `$(+)$`**.
- **Inversión y consumo:** Aunque el alza de `$r^*$` modera parte del impulso inversor, **`$I^*$` sube `$(+)$`** en equilibrio porque el choque opera directamente a través de la inversión. En cambio, el efecto sobre **`$C^*$` es ambiguo `$(+/-)$`**: la mayor riqueza futura esperada impulsa `$C_1$`, pero el alza de `$r^*$` incentiva ahorrar más hoy.
- **Mercado laboral `$(N_1, w_1)$`:** `$N^d$` no se mueve (porque `$z_1$` y `$K_1$` están fijos), pero el alza de `$r^*$` desplaza `$N^s$` a la derecha por sustitución intertemporal del ocio. Por tanto, **`$N^*$` sube `$(+)$`** y **`$w^*$` cae `$(-)$`**.

> **Intuición económica:** Las simples expectativas o "noticias" sobre productividad futura (*news shocks*) generan fluctuaciones económicas **hoy**, incluso antes de que la nueva tecnología esté disponible. Si la incertidumbre sobre `$z_2$` aumenta (mayor dispersión manteniendo la media, o aversión al riesgo en las firmas), el premio por riesgo frena la inversión y atenúa el desplazamiento de `$Y^d$`.

---

## Análisis Adicional: ¿Qué Ocurre si Cambia la Tasa de Depreciación `$(\delta)$`?

Cuando la tasa de depreciación del capital `$\delta$` aumenta `$(\Delta \delta > 0)$`, la regla óptima de inversión `$PMgK_2(K_2, z_2, N_2) - \delta = r$` muestra que actúan **dos fuerzas opuestas** sobre la demanda de inversión `$I_1$`:

1. **Efecto costo de uso (negativo sobre `$I_1$`):** Para un nivel dado de `$K_2$`, un mayor `$\delta$` reduce el producto marginal neto del capital `$(PMgK_2 - \delta)$`, desincentivando la acumulación de capital futuro deseado (`$K_2^*$` cae).
2. **Efecto reposición de capital (positivo sobre `$I_1$`):** Como `$K_2 = (1-\delta)K_1 + I_1$`, un mayor `$\delta$` destruye más capital inicial durante el período presente, por lo que para sostener un mismo `$K_2$` la firma tendría que invertir más.

Por ello, el desplazamiento neto de `$I^d$` y `$Y^d$` tras un cambio en `$\delta$` depende de qué efecto domine (si la sensibilidad de `$PMgK_2$` respecto a `$K_2$` es alta o baja).

---

## Tabla Maestra de Estática Comparativa (Resumen de Signos)

Esta tabla consolida la dirección de cambio de equilibrio de todas las variables endógenas frente a cada choque estudiado:

| Choque Exógeno | `$Y^*$` (Producto) | `$r^*$` (Tasa Real) | `$N^*$` (Empleo) | `$w^*$` (Salario Real) | `$C^*$` (Consumo) | `$I^*$` (Inversión) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. `$\Delta G_1 > 0$` (Gasto transitorio)** | `$+$` | `$+$` | `$+$` | `$-$` | `$-$` | `$-$` |
| **2. `$\nabla K_1 < 0$` (Pérdida de capital)** | `$+/-$` | `$+$` | `$-$` *(típico)* | `$-$` | `$-$` | `$+$` |
| **3. `$\Delta z_1 > 0$` (Choque PTF hoy)** | `$+$` | `$-$` | `$+$` *(típico)* | `$+$` | `$+$` | `$+$` |
| **4. `$E[\Delta z_2] > 0$` (PTF futura esperada)** | `$+$` | `$+$` | `$+$` | `$-$` | `$+/-$` | `$+$` |

---

## Nota Aclaratoria: Tasa de Sacrificio y Puente con Rigideces Nominales

En el cierre de la discusión macroeconómica, conviene distinguir entre el mundo clásico/RBC de precios flexibles (donde opera el modelo de esta clase) y el mundo con **rigideces nominales** (De Gregorio, Capítulos 18 y 19):

- **En el modelo real (RBC):** Todos los precios y salarios se ajustan instantáneamente para vaciar los mercados `$(N^d = N^s)$`. No hay desempleo involuntario y el dinero es neutral en el equilibrio real.
- **Tasa de sacrificio (*Sacrifice Ratio*):** Cuando se introducen rigideces nominales de precios o salarios, reducir la inflación tiene costos reales temporales. La **tasa de sacrificio** mide cuántos puntos porcentuales de producto (o empleo) se pierden de manera acumulada por cada punto porcentual que se reduce la inflación durante un proceso desinflacionario. En sentido amplio, refleja el *trade-off* intertemporal entre estabilidad de precios hoy y nivel de actividad económica en la transición.
