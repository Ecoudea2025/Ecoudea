---
title: "Clase 01: Objeto de la Microeconomía, Modelos y Equilibrio"
course: "microeconomia-i"
order: 1
classType: "clase"
description: "Evolución histórica del valor, construcción de modelos, optimización, equilibrio, mercado de apartamentos y eficiencia de Pareto."
math: true
unit: "Unidad 1: Introducción a la Microeconomía"
conceptos: ["Equilibrio", "Eficiencia de Pareto", "Precio de reserva", "Utilidad marginal"]
bibliography: "../../referencias.bib"
bloom: "recordar, entender, analizar"
prerequisites: "microeconomia-i-presentacion"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con la ruta general del curso presentada en la [Presentación del Curso](/cursos/microeconomia-i/microeconomia-i-presentacion), iniciamos la **Unidad 1** preguntándonos cómo la economía pasó de describir la riqueza agregada de las naciones a modelar con precisión matemática las decisiones individuales de hogares y empresas.

La microeconomía examina cómo los individuos, los hogares y las empresas asignan recursos escasos entre usos alternativos y cómo sus decisiones interactúan en los mercados para determinar precios y cantidades (Nicholson & Snyder, 2018). A diferencia de los agregados macroeconómicos, el análisis microeconómico desciende hasta la unidad mínima de decisión para explicar los incentivos, los costos de oportunidad y las propiedades de bienestar de cada arreglo institucional.

## Definición de Variables y Supuestos

- $Q_S, Q_d \ge 0$: cantidades ofrecida y demandada en el mercado.
- $p > 0$: precio de mercado (por ejemplo, alquiler mensual de un apartamento).
- $r_i \ge 0$: precio de reserva del agente $i$, máxima disposición a pagar por adquirir una unidad.
- $UT(q), UMg(q)$: utilidad total y utilidad marginal asociadas al consumo de $q$ unidades.
- Supuesto de **racionalidad y *ceteris paribus***: cada agente optimiza manteniendo constantes los factores exógenos fuera del análisis.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Del Valor Clásico a la Revolución Marginalista

En *La riqueza de las naciones*, Adam Smith distinguió entre el **valor de uso** y el **valor de cambio**, planteando la célebre **paradoja del agua y el diamante**: aunque el agua es indispensable para la vida, su precio de mercado es bajo, mientras que el diamante posee escasa utilidad vital pero alcanza un precio elevado (Smith, 1776). Posteriormente, David Ricardo profundizó en la teoría del valor-trabajo y en la renta diferencial de la tierra para explicar los precios relativos de largo plazo (Ricardo, 1817).

Entre 1850 y 1880, la **revolución marginalista** (Jevons, Menger y Walras) resolvió la paradoja desplazando el foco desde la **utilidad total** hacia la **utilidad marginal**: el precio refleja la valoración de la *última unidad* consumida. Como el agua es abundante en el margen, su utilidad marginal es baja; como el diamante es escaso, su utilidad marginal es alta. En 1890, Alfred Marshall consolidó la síntesis neoclásica al integrar utilidad marginal (demanda) y costos de producción (oferta) como las dos hojas de una tijera (Marshall, 1890).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/paradoja-agua-diamante-light.svg" alt="Panel doble comparando la utilidad total (alta para el agua) frente a la utilidad marginal en el margen de consumo (alta para el diamante)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/paradoja-agua-diamante-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: resolución marginalista de la paradoja agua-diamante mediante utilidad total y utilidad marginal.</figcaption>
</figure>

### Paso 2: Modelos Económicos, Análisis Positivo y Normativo

Un modelo económico simplifica la realidad aislando mecanismos causales entre **variables exógenas** (dadas fuera del modelo) y **variables endógenas** (explicadas por el modelo) bajo el supuesto *ceteris paribus* ("manteniendo todo lo demás constante"). Toda teoría microeconómica descansa sobre dos pilares (Varian, 2014):

1. **Principio de optimización:** los agentes eligen la mejor alternativa factible dentro de sus restricciones.
2. **Principio de equilibrio:** los precios se ajustan hasta hacer mutuamente compatibles las decisiones individuales, sin excesos de oferta ni de demanda.

| Plano o concepto | Definición analítica | Ejemplo en el mercado de vivienda |
| :--- | :--- | :--- |
| **Economía positiva** | Describe y predice relaciones verificables ("qué es") | Un techo de alquiler de 400 genera escasez de 25 apartamentos |
| **Economía normativa** | Emite juicios de valor sobre deseabilidad ("qué debe ser") | Se debe subsidiar a los inquilinos de menores ingresos |
| **Variable exógena** | Dato determinado fuera del modelo | Oferta fija de corto plazo $Q_S = 50$ |
| **Variable endógena** | Incógnita resuelta dentro del modelo | Precio de equilibrio competitivo $p^* = 600$ |

> **Error común:** Confundir una variable exógena con una constante universal. Una variable exógena permanece fija durante un ejercicio específico de estática comparativa, pero cambia al evaluar un nuevo escenario; su rasgo definitorio es que el modelo no explica su origen.

> **Advertencia metodológica:** Nunca mezcles afirmaciones normativas dentro de la derivación de un equilibrio positivo. Primero se calcula con rigor qué ocurre ante una política (análisis positivo) y solo después se evalúa su conveniencia social según criterios de eficiencia o equidad (análisis normativo).

### Paso 3: El Modelo del Mercado de Apartamentos y Eficiencia de Pareto

Hal Varian ilustra optimización, equilibrio y regímenes de mercado con el alquiler de apartamentos cercanos a un campus universitario (Varian, 2014). Supóngase una oferta fija de corto plazo $Q_S = 50$ apartamentos y una demanda agregada lineal $p = 1000 - 8Q$, obtenida al ordenar los precios de reserva $r_i$ de mayor a menor.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/apartamentos-equilibrio-light.svg" alt="Mercado de apartamentos con demanda lineal p = 1000 - 8Q, oferta fija S = 50, equilibrio en (50, 600) y escasez de 25 con techo en 400." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/apartamentos-equilibrio-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio competitivo en el mercado de apartamentos y escasez causada por un control de alquileres.</figcaption>
</figure>

#### Ejemplo resuelto 1: Equilibrio competitivo frente a control de alquileres

1. **Equilibrio competitivo:** Igualamos demanda y oferta fija $Q^* = 50$:
   $$
   p^* = 1000 - 8(50) = 600
   $$
   Exactamente los 50 estudiantes con $r_i \ge 600$ obtienen apartamento.
2. **Control de alquileres ($p_{\max} = 400$):** Despejando la cantidad demandada en $400 = 1000 - 8Q_d$:
   $$
   8Q_d = 600 \implies Q_d = 75
   $$
   La escasez es $Q_d - Q_S = 75 - 50 = 25$ apartamentos, asignados por filas o sorteos.

> **Intuición económica:** Al precio competitivo $p^* = 600$, no queda ningún apartamento vacío ni ningún estudiante dispuesto a pagar más que el alquiler vigente sin vivienda; el precio actúa como señal descentralizada de escasez.

#### Ejemplo resuelto 2: Monopolista ordinario frente a discriminador perfecto

Considere un mercado con demanda $p = 1000 - 10Q$ y capacidad instalada fija $S = 70$ apartamentos.
- **Monopolista ordinario (precio único):** maximiza $IT(Q) = (1000 - 10Q)Q = 1000Q - 10Q^2$. Igualando $IMg = 1000 - 20Q = 0$ resulta $Q_m = 50 < 70$ y $p_m = 500$. Deja $20$ apartamentos vacíos para sostener un precio alto, generando una pérdida irrecuperable de eficiencia (PIE).
- **Monopolista discriminador perfecto:** cobra a cada estudiante exactamente su precio de reserva $r_i$. Como vender la unidad $51$ hasta la $70$ aporta ingreso positivo sin reducir el precio de las primeras $50$, alquila los $Q = 70$ apartamentos.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/monopolio-ordinario-vs-discriminador-light.svg" alt="Comparación entre monopolista ordinario (restringe a Q=50 generando PIE) y discriminador perfecto (asigna los 70 apartamentos capturando todo el excedente)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/monopolio-ordinario-vs-discriminador-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: asignación de apartamentos bajo monopolio ordinario frente a discriminación perfecta de precios.</figcaption>
</figure>

Una asignación es **eficiente en el sentido de Pareto** si resulta imposible mejorar el bienestar de un individuo sin empeorar el de otro (Nicholson & Snyder, 2018). El equilibrio competitivo y la discriminación perfecta asignan los apartamentos a quienes más los valoran (eficiencia paretiana), mientras que el monopolio ordinario y el control de alquileres generan ineficiencia paretiana porque quedan intercambios mutuamente beneficiosos sin realizar.

> **Intuición económica:** Bajo un control de alquileres, si un estudiante con valoración $r = 450$ gana el sorteo y otro con valoración $r = 850$ queda afuera, un subarriendo pactado en $650$ mejoraría el bienestar de ambos en $200$; la existencia de esa mejora paretiana prueba la ineficiencia de la regulación.

## Mini-glosario

- **Equilibrio:** Situación en la que los planes de todos los agentes son mutuamente compatibles y nadie tiene incentivos para modificar su elección dados los precios vigentes.
- **Utilidad:** Medida ordinal del bienestar o satisfacción que obtiene un individuo al consumir una cesta de bienes y servicios.
- **Eficiencia de Pareto:** Criterio según el cual una asignación es óptima cuando no es posible mejorar a un agente sin perjudicar a otro.
- **Precio de reserva:** Máxima cantidad monetaria que un consumidor está dispuesto a pagar por una unidad adicional de un bien.

> **Siguiente paso:** En la [Clase 02: Herramientas Matemáticas para la Optimización Microeconómica](/cursos/microeconomia-i/microeconomia-i-clase-02) desarrollaremos el cálculo de optimización libre y restringida con multiplicadores de Lagrange, el Teorema de la Envolvente y las funciones homogéneas y homotéticas.
