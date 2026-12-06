---
title: "Clase 01: Objeto de la Microeconomía, Modelos y Equilibrio"
course: "microeconomia-i"
order: 1
classType: "clase"
description: "Introducción a la microeconomía: evolución histórica de Smith a Marshall, construcción de modelos, optimización, equilibrio y el mercado de apartamentos."
unit: "Unidad 1: Introducción a la Microeconomía"
math: true
conceptos: ["Equilibrio", "Exogeneidad", "Endogeneidad", "Eficiencia de Pareto", "Precio de reserva"]
---

La microeconomía examina cómo los individuos, los hogares y las empresas toman decisiones de asignación de recursos escasos y cómo esas decisiones interactúan en los mercados para determinar precios y cantidades (Nicholson y Snyder, 2018). A diferencia de los agregados macroeconómicos, el análisis microeconómico desciende hasta la unidad mínima de decisión para explicar los incentivos, los costos de oportunidad y las propiedades de eficiencia de cada arreglo institucional.

## Evolución histórica: del valor clásico a la síntesis marshalliana

El pensamiento microeconómico moderno surge de un largo debate sobre el origen del valor y la formación de los precios. En *La riqueza de las naciones*, Adam Smith (1723-1790) distinguió entre el valor de uso y el valor de cambio, planteando la célebre paradoja del agua y el diamante: aunque el agua es indispensable para la vida, su precio de mercado es bajo, mientras que el diamante posee escasa utilidad vital pero alcanza un precio elevado (Smith, 1776). Posteriormente, David Ricardo (1772-1823) profundizó en la teoría del valor-trabajo y en la renta diferencial de la tierra para explicar los precios relativos a largo plazo (Ricardo, 1817).

Entre 1850 y 1880 tuvo lugar la revolución marginalista, encabezada de manera independiente por William Stanley Jevons, Carl Menger y Léon Walras. Estos autores resolvieron la paradoja del agua y el diamante al desplazar el foco desde la utilidad total hacia la utilidad marginal: el precio de mercado refleja el valor de la última unidad consumida, no el valor total del bien. Como el agua es abundante en el margen, su utilidad marginal es baja; como el diamante es escaso, su utilidad marginal es alta.

En 1890, Alfred Marshall (1842-1924) consolidó la síntesis neoclásica al integrar la utilidad marginal (lado de la demanda) con los costos de producción (lado de la oferta) mediante la analogía de las dos hojas de una tijera: ninguna hoja corta por sí sola, sino ambas de forma simultánea (Marshall, 1890). Durante el siglo XX, esta síntesis se amplió hacia la competencia imperfecta, la teoría de juegos y la economía de la información, permitiendo estudiar monopolios, oligopolios y fallas de mercado (Nicholson y Snyder, 2018).

## Modelos económicos, variables y criterios de análisis

Un modelo económico es una representación simplificada de la realidad diseñada para aislar los mecanismos causales esenciales de un fenómeno. Construir un modelo exige especificar sus supuestos de comportamiento y clasificar sus variables en dos grupos: las variables exógenas, cuyo valor viene determinado fuera del modelo y se toma como dado, y las variables endógenas, cuyo valor es explicado simultáneamente por las ecuaciones del modelo (Varian, 2014).

Para evaluar el efecto de un cambio en una variable exógena sobre las variables endógenas se emplea el supuesto *ceteris paribus* ("manteniendo todo lo demás constante"). Este principio permite aislar el impacto de un parámetro específico —por ejemplo, un cambio en el ingreso o en un impuesto— sin confundirlo con perturbaciones simultáneas de otros factores. Asimismo, la microeconomía distingue dos planos de análisis: la economía positiva, que describe y predice relaciones de causa y efecto verificables empíricamente, y la economía normativa, que emite juicios de valor sobre qué resultados son deseables para la sociedad.

La arquitectura de casi todo modelo microeconómico descansa sobre dos pilares analíticos (Varian, 2014):

1. **Principio de optimización:** los agentes eligen la mejor alternativa factible dentro de su conjunto de posibilidades de acuerdo con sus preferencias o su objetivo de beneficio.
2. **Principio de equilibrio:** los precios se ajustan hasta que las decisiones individuales resultan mutuamente compatibles y no existen incentivos para que nadie modifique su conducta, ni excesos persistentes de oferta o demanda.

> **Error común:** Confundir una variable exógena con una constante universal. Una variable exógena es constante dentro de un ejercicio particular de estática comparativa, pero cambia cuando se evalúa un nuevo escenario; su rasgo definitorio es que el modelo no intenta explicar su origen.

## El modelo del mercado de apartamentos

Para ilustrar cómo operan la optimización, el equilibrio y los distintos regímenes de mercado, Hal Varian propone estudiar el mercado de alquiler de apartamentos universitarios en una ciudad dividida en un círculo interior (cercano al campus, de oferta fija en el corto plazo) y un círculo exterior (más lejano) (Varian, 2014). Supóngase que en el círculo interior existen exactamente `$Q_S = 50$` apartamentos disponibles y cada estudiante demanda a lo sumo un apartamento.

Cada estudiante posee un precio de reserva `$r_i$`, definido como la máxima cantidad de dinero que está dispuesto a pagar por vivir en el círculo interior en lugar de desplazarse al círculo exterior. Ordenando a los estudiantes de mayor a menor precio de reserva se obtiene una función de demanda agregada escalonada, que en una aproximación continua lineal adopta la forma `$p = 1000 - 8Q$` (Varian, 2014).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-01-apartamentos-equilibrio-light.svg" alt="Modelo del mercado de apartamentos con equilibrio competitivo y control de alquileres" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-01-apartamentos-equilibrio-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: modelo del mercado de apartamentos con equilibrio competitivo y control de alquileres.</figcaption>
</figure>

En un mercado competitivo, el precio de equilibrio `$p^*$` iguala la cantidad demandada con la cantidad ofrecida:

$$
\begin{align*}
1000 - 8Q^* &= 600 \quad \text{cuando } Q^* = 50 \\
p^* &= 1000 - 8(50) = 600
\end{align*}
$$

> **Intuición económica:** Al precio de equilibrio `$p^* = 600$`, exactamente los 50 estudiantes con mayor valoración por la cercanía al campus obtienen un apartamento, mientras que quienes valoran el apartamento por debajo de 600 prefieren vivir en el círculo exterior. No queda ningún apartamento vacío ni ningún estudiante dispuesto a pagar más que el precio vigente sin alojamiento.

¿Qué ocurre bajo arreglos institucionales alternativos? Si un monopolista ordinario controla los 50 apartamentos y cobra un precio uniforme, buscará maximizar el ingreso `$p(Q) \cdot Q$` restringiendo la cantidad ofrecida cuando el ingreso marginal iguale cero (siendo `$1000 - 16Q = 0 \implies Q_m = 62{,}5$` si tuviera suficiente capacidad, o evaluando en la restricción de capacidad según la pendiente de demanda). Si, por el contrario, un monopolista discriminador cobra a cada estudiante exactamente su precio de reserva, se apropia de todo el excedente, pero asigna los mismos 50 apartamentos que el mercado competitivo. Por su parte, un control de alquileres que fije un techo `$p_{\max} = 400$` eleva la cantidad demandada a `$Q_d = (1000 - 400)/8 = 75$`, generando una escasez de `$75 - 50 = 25$` apartamentos y asignando unidades mediante filas o sorteos en lugar de precios.

## Eficiencia de Pareto y significado de los precios

Para comparar asignaciones sin realizar comparaciones interpersonales arbitrarias de utilidad, la microeconomía utiliza el criterio de eficiencia de Pareto (Nicholson y Snyder, 2018; Varian, 2014). Una asignación es eficiente en el sentido de Pareto (u óptimo de Pareto) si no existe otra asignación factible que mejore el bienestar de al menos un individuo sin empeorar el de ningún otro. En contraste, si es posible reorganizar los recursos de modo que alguien gane sin que nadie pierda, existe una mejora paretiana y la asignación inicial es ineficiente.

En el mercado de apartamentos competitivo, el equilibrio `$(Q^* = 50, p^* = 600)$` es eficiente en el sentido de Pareto: todos los estudiantes dentro del círculo interior valoran el apartamento en al menos 600, y todos los de afuera lo valoran en menos de 600. No existe ningún intercambio mutuamente beneficioso entre un inquilino actual y un estudiante externo. Bajo el control de alquileres, en cambio, un estudiante con valoración 450 podría obtener un apartamento por sorteo mientras uno con valoración 850 queda afuera; si ambos pudieran negociar libremente, un subarriendo entre 450 y 850 beneficiaría a ambos, demostrando que la asignación regulada es ineficiente en el sentido de Pareto.

Los precios de equilibrio cumplen así una doble función informativa y asignativa: sintetizan la escasez relativa de los bienes y transmiten incentivos descentralizados para que los recursos fluyan hacia quienes más los valoran, siempre que los derechos de propiedad estén claramente definidos y sean exigibles (Varian, 2014).

## Mini-glosario

- **Equilibrio:** Situación en la que los planes de todos los agentes económicos son mutuamente compatibles y nadie tiene incentivos para alterar su decisión dados los precios vigentes.
- **Exogeneidad:** Propiedad de una variable cuyo valor se determina fuera del modelo y se toma como dato conocido en el análisis.
- **Endogeneidad:** Propiedad de una variable cuyo valor es determinado internamente por la solución simultánea de las ecuaciones del modelo.
- **Eficiencia de Pareto:** Criterio normativo según el cual una asignación es óptima cuando resulta imposible mejorar el bienestar de un agente sin reducir el de otro.
- **Precio de reserva:** Máxima cantidad monetaria que un consumidor está dispuesto a pagar por adquirir una unidad de un bien o servicio.

> **Siguiente clase:** En la Clase 2 desarrollaremos las herramientas matemáticas indispensables para el curso: optimización con y sin restricciones, multiplicadores de Lagrange, Teorema de la Envolvente y funciones homogéneas y homotéticas.
