---
title: "Clase 07: Simulador Robinson y Viernes (FPP y Especialización)"
course: "microeconomia-ii"
order: 7
classType: "clase"
description: "Clase-simulador que reemplaza la hoja de Excel de Robinson y Viernes: FPP conjunta, ventaja comparativa y efecto de Pp/Pc."
math: true
interactive: true
unit: "Unidad 1: Equilibrio General"
bloom: [entender, aplicar, analizar]
conceptos: ["Ventaja comparativa", "Especialización", "Costo de oportunidad"]
---

## Del modelo teórico en Excel al simulador interactivo

> **Conexión previa:** En la [Clase 06](/cursos/microeconomia-ii/microeconomia-ii-06-clase-06-produccion-comercio "Recorderis: Clase 06: Equilibrio General con Producción y Comercio") analizamos una FPP curva con rendimientos marginales decrecientes. Ahora estudiamos el modelo clásico de dos agentes con tecnologías lineales —Robinson y Viernes— que traduce directamente la hoja de cálculo oficial del curso a un simulador interactivo conectado con la teoría.

Supongamos que Robinson y Viernes disponen cada uno de una jornada fija de trabajo `$\text{cte} = 80$` horas para recolectar cocos `$(C)$` y pescar `$(P)$`. Sus productividades por hora difieren:

- **Robinson:** Produce `$2$` cocos por hora o `$1$` pescado por hora. Si dedica una fracción `$\alpha \in [0, 1]$` de su tiempo a cocos y `$1-\alpha$` a pescado, sus producciones son `$C_R = 80(2\alpha)$` y `$P_R = 80(1-\alpha)$`.
- **Viernes:** Produce `$1$` coco por hora o `$2$` pescados por hora. Si dedica una fracción `$\beta \in [0, 1]$` de su tiempo a cocos y `$1-\beta$` a pescado, sus producciones son `$C_V = 80\beta$` y `$P_V = 80 \cdot 2(1-\beta)$`.

Sumando ambos agentes obtenemos las ecuaciones paramétricas de la producción agregada de la isla:

$$
\begin{aligned}
C(\alpha, \beta) &= 80(2\alpha + \beta) \\
P(\alpha, \beta) &= 80\left[(1-\alpha) + 2(1-\beta)\right]
\end{aligned}
$$

## Ventaja comparativa y construcción de la FPP conjunta

Para construir la frontera eficiente de la isla debemos calcular primero el **costo de oportunidad** de cada individuo, que corresponde a la pendiente `$(TMT)$` de su propia FPP lineal:

1. **Robinson:** Si traslada una hora de pescado a cocos, deja de obtener `$1$` pescado y gana `$2$` cocos. Por tanto, `$1$` coco le cuesta `$0.50$` pescados `$(TMT_R = 0.50)$`.
2. **Viernes:** Si traslada una hora de pescado a cocos, deja de obtener `$2$` pescados y gana `$1$` coco. Por tanto, `$1$` coco le cuesta `$2.00$` pescados `$(TMT_V = 2.00)$`.

Como `$0.50 < 2.00$`, **Robinson tiene ventaja comparativa en cocos** y **Viernes tiene ventaja comparativa en pescado**. Para alcanzar la FPP eficiente, siempre que queramos producir cocos debemos empezar asignando primero a Robinson (como `$\alpha$` sube de `$0$` a `$1$` con `$\beta = 0$`, respectivamente). Solo cuando Robinson está completamente especializado en cocos (como `$\alpha = 1$`, produciendo `$160$` cocos mientras Viernes produce `$160$` pescados) empezamos a trasladar a Viernes hacia cocos (como `$\beta$` sube de `$0$` a `$1$`, respectivamente). Esto genera una FPP conjunta quebrada en el vértice eficiente `$(C, P) = (160, 160)$` con dos tramos lineales:

$$
\begin{aligned}
P(C) = \begin{cases} 240 - 0.5 C, & 0 \le C \le 160 \quad (\text{tramo de Robinson}) \\ 480 - 2.0 C, & 160 \le C \le 240 \quad (\text{tramo de Viernes}) \end{cases}
\end{aligned}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/fpp-conjunta-robinson-light.svg" alt="FPP conjunta quebrada de Robinson y Viernes con vértice de especialización según ventaja comparativa." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/fpp-conjunta-robinson-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: FPP conjunta quebrada de Robinson y Viernes con vértice de especialización según ventaja comparativa.</figcaption>
</figure>

## Simulador interactivo: manipula `$\alpha$`, `$\beta$` y el precio `$P_p / P_c$`

> **Espacio para gráfica 1:** Mueve los controles de `$\alpha$`, `$\beta$`, las horas disponibles y la razón de precios `$P_p / P_c$` para replicar los escenarios de la hoja de Excel del curso y verificar cuándo la economía cae en un punto interior ineficiente.

<micro2-sim model="robinson-viernes"></micro2-sim>

## Interpretación económica de la razón de precios `$P_p / P_c$`

En el simulador puedes probar tres precios relativos clave que corresponden a las columnas del modelo de clase:

1. **Cuando `$P_p / P_c = 1.00$`:** Como el valor relativo del pescado `$(1.00)$` está estrictamente entre los costos de oportunidad de ambos `$(0.50 < 1.00 < 2.00)$`, el ingreso total de la isla se maximiza exactamente en el vértice de especialización completa `$(160, 160)$`, donde `$\alpha = 1$` y `$\beta = 0$`.
2. **Cuando `$P_p / P_c = 2.00$` (o mayor):** El pescado es suficientemente caro en el mercado como para que a Robinson ya no le convenga recoger cocos `$(P_c / P_p \le 0.50)$`. Ambos se especializan en pescado `$(\alpha = 0, \beta = 0)$`, produciendo `$(0, 240)$`.
3. **Cuando `$P_p / P_c = 0.50$` (o menor):** El coco es tan valioso que hasta Viernes abandona la pesca `$(\alpha = 1, \beta = 1)$`, llevando a la isla a la esquina `$(240, 0)$`.

> **Error común:** Pensar que cualquier combinación `$(\alpha, \beta)$` pertenece a la FPP conjunta. Si fijas `$\alpha = 0.2$` y `$\beta = 0.8$` en el simulador, verás inmediatamente que el punto naranja cae muy por debajo de la línea verde: la economía está produciendo de forma técnicamente ineficiente porque puso a pescar al más hábil en cocos y a recoger cocos al más hábil en pesca.

> **Siguiente paso:** Con toda la teoría y los simuladores de Unidad 1 listos, pasa a la [Práctica 01](/cursos/microeconomia-ii/microeconomia-ii-08-practica-01-equilibrio-general "Recorderis: Práctica 01: Taller de Equilibrio General y Parcial 1") (Taller 1), donde reescribimos y resolvemos paso a paso los ejercicios de la Guía de Equilibrio General y el Primer Parcial.

## Mini-glosario

**Equilibrio:** Asignación productiva donde los precios relativos guían a cada agente a especializarse según su menor costo de oportunidad.

**Frontera de posibilidades de producción:** Conjunto de cestas máximas de bienes alcanzables cuando los factores se asignan de forma eficiente.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
