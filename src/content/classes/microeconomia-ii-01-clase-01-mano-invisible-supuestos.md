---
title: "Clase 01: La Mano Invisible, Supuestos e Instituciones"
course: "microeconomia-ii"
order: 1
classType: "clase"
description: "Motivación clásica de Adam Smith, supuestos formales del equilibrio general walrasiano y economía institucional de Coase y North."
math: true
unit: "Unidad 1: Equilibrio General"
bloom: [entender, analizar]
conceptos: ["Mano invisible", "Equilibrio general", "Costos de transacción"]
---

## Motivación clásica: qué dijo y qué no dijo Adam Smith

> **Conexión previa:** En Microeconomía I estudiaste el equilibrio parcial en un mercado aislado bajo competencia perfecta. En la Presentación vimos que Microeconomía II estudia cómo se coordinan todos los mercados de forma simultánea y qué sucede cuando fallan sus supuestos.

El estudio moderno del equilibrio general nace con una pregunta planteada en el siglo XVIII: si cada persona persigue su propio interés en el mercado, ¿por qué el resultado agregado no es el caos, sino un orden funcional donde se producen los bienes que la sociedad demanda? En *La riqueza de las naciones*, Adam Smith utilizó la metáfora de la **mano invisible** para describir cómo un comerciante, al buscar su propia ganancia, termina promoviendo un fin que no formaba parte de su intención (Smith, 1776).

Sin embargo, una lectura rigurosa exige desmitificar esta idea. En la versión vulgar se afirma que el egoísmo sin límites siempre produce bienestar colectivo. Adam Smith jamás sostuvo eso. En su obra previa, *Teoría de los sentimientos morales*, Smith dejó claro que los seres humanos poseen simpatía, sentido de justicia y normas éticas que restringen el comportamiento oportunista. Sin un marco legal que proteja la propiedad, haga cumplir los contratos y sancione el fraude, el interés propio degenera en colusión, monopolio o violencia.

> **Intuición económica:** Los precios relativos actúan como un sistema de señales comprimidas. Si el café se vuelve escaso, su precio sube; ese único número informa a los consumidores que deben moderar su consumo y a los productores que conviene sembrar más, sin necesidad de que una autoridad central conozca las preferencias de millones de hogares.

## Equilibrio parcial frente a equilibrio general

Para entender el salto metodológico de esta unidad, conviene contrastar dos formas de analizar un cambio económico, por ejemplo un impuesto a la gasolina.

1. **Enfoque de equilibrio parcial:** Analiza únicamente el mercado de la gasolina manteniendo fijos los precios de los automóviles, del transporte público y de los alimentos (*ceteris paribus*). Es útil cuando el sector estudiado es pequeño respecto al resto de la economía y sus efectos indirectos son despreciables.
2. **Enfoque de equilibrio general:** Modela todos los mercados de bienes y factores simultáneamente. Un alza en la gasolina encarece el transporte de alimentos, reduce la demanda de vehículos grandes, eleva la demanda de transporte público y modifica el ingreso real de los hogares, lo cual vuelve a repercutir sobre la demanda inicial de gasolina.

Formalmente, en una economía con `$L$` bienes, el equilibrio general exige encontrar un vector de precios `$\mathbf{P}^* = (P_1^*, P_2^*, \dots, P_L^*)$` tal que la demanda agregada iguale a la oferta agregada en los `$L$` mercados al mismo tiempo.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/flujo-circular-biosfera-light.svg" alt="Flujo circular de hogares, empresas, bienes y factores dentro de la biosfera con insumos naturales y residuos." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/flujo-circular-biosfera-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Flujo circular de hogares, empresas, bienes y factores dentro de la biosfera con insumos naturales y residuos.</figcaption>
</figure>

## Los cinco supuestos críticos del equilibrio competitivo

Toda demostración de eficiencia de los mercados descansa sobre un conjunto estricto de supuestos. Recordarlos es indispensable porque cada unidad posterior del curso nace precisamente al relajar uno de ellos.

| Supuesto clásico | Significado formal | Qué ocurre cuando se rompe | Unidad donde se estudia |
| :--- | :--- | :--- | :--- |
| Atomicidad y precio-aceptación | Ningún agente tiene peso para alterar `$P_j$` | Poder de mercado, monopolio y oligopolio | Teoría de Juegos / Micro I |
| Información perfecta y simétrica | Todos conocen calidades, estados y acciones | Selección adversa y riesgo moral | Unidad 5 y Unidad 6 |
| Ausencia de externalidades | La utilidad depende solo del consumo propio | Contaminación, congestión y sobreexplotación | Unidad 3 |
| Bienes privados puros | Consumo rival y excluible | Problema del polizón y subprovisión | Unidad 4 |
| Contratos completos y cero fricción | Negociar y vigilar acuerdos no cuesta nada | Costos de transacción e incompletitud contractual | Instituciones (Coase y North) |

> **Advertencia metodológica:** En el equilibrio walrasiano tradicional existe una figura ficticia llamada el **subastador walrasiano**. Este subastador anuncia precios, recoge las intenciones de compra y venta de todos los agentes, y no permite ninguna transacción hasta encontrar el vector de precios donde todos los mercados se vacían. En la vida real, las transacciones ocurren fuera del equilibrio y existen costos reales para buscar contrapartes, redactar contratos y hacerlos cumplir.

## Costos de transacción, contratos incompletos e instituciones

Ronald Coase introdujo en 1937 una pregunta fundamental: si el mercado coordina todo sin costo alguno, ¿por qué existen las empresas como islas de planificación jerárquica? Su respuesta dio origen a la teoría de los **costos de transacción**: utilizar el mecanismo de precios no es gratis. Buscar proveedores, negociar precios cada mañana, redactar cláusulas para contingencias futuras y litigar ante incumplimientos consume tiempo y recursos reales.

Cuando redactar un contrato que prevea todos los estados posibles de la naturaleza resulta demasiado costoso o imposible, aparecen los **contratos incompletos**. En un contrato de trabajo, por ejemplo, no se puede especificar cada movimiento que hará el empleado minuto a minuto. Esa brecha obliga a diseñar reglas de autoridad, incentivos y mecanismos de monitoreo.

Douglass North amplió esta perspectiva en 1990 definiendo las **instituciones** como las reglas del juego en una sociedad, es decir, las restricciones ideadas por los humanos que dan forma a la interacción económica (North, 1990). Se dividen en reglas formales (constituciones, leyes, derechos de propiedad) y restricciones informales (costumbres, códigos de conducta, confianza). Cuando las instituciones protegen los derechos de propiedad con bajos costos de transacción, los mercados se acercan al ideal competitivo; cuando las instituciones son extractivas o inciertas, la economía se estanca sin importar cuán buenas sean las curvas de oferta y demanda sobre el papel.

> **Error común:** Pensar que las instituciones son un tema meramente sociológico ajeno a la microeconomía matemática. En realidad, las instituciones determinan quién posee los derechos iniciales sobre los recursos, cuánto cuesta intercambiarlos y qué contratos son exigibles ante un juez, modificando directamente la frontera de asignaciones alcanzables.

## Ejemplo integrador: el mercado de vivienda en arriendo

Considera dos ciudades idénticas en población e ingresos que buscan coordinar contratos de arrendamiento. En la Ciudad A existe un registro catastral transparente, contratos estándar de fácil ejecución y tribunales rápidos en caso de impago. Los propietarios ofrecen sus viviendas con confianza y los precios de arriendo reflejan únicamente la escasez de suelo y la calidad de los inmuebles.

En la Ciudad B los desalojos por incumplimiento tardan tres años en los tribunales y no existe historial de crédito verificable. Aunque el modelo walrasiano predice un precio único donde oferta y demanda se cruzan, en la Ciudad B los propietarios exigen depósitos enormes, fiadores con finca raíz o prefieren dejar apartamentos vacíos. El mercado no falla porque la gente sea irracional, sino porque los **costos de transacción** y la debilidad institucional impiden celebrar contratos completos.

> **Siguiente paso:** En la [Clase 02](/cursos/microeconomia-ii/microeconomia-ii-02-clase-02-topologia-preferencias "Recorderis: Clase 02: Topología de Preferencias, Deseabilidad y Convexidad") formalizaremos la topología de las preferencias y los conjuntos de producción, construyendo las herramientas matemáticas necesarias para pasar de la intuición institucional a la Caja de Edgeworth.

## Mini-glosario

**Equilibrio:** Situación en la que los planes óptimos de todos los consumidores y productores son mutuamente compatibles a los precios vigentes.

**Costos de transacción:** Recursos en tiempo, dinero e información necesarios para buscar contrapartes, negociar acuerdos, redactar contratos y hacerlos cumplir.

**Subastador walrasiano:** Mecanismo teórico que ajusta los precios de forma centralizada hasta vaciar todos los mercados antes de que ocurra cualquier intercambio.

## Referencias

North, D. C. (1990). *Institutions, Institutional Change and Economic Performance*. Cambridge University Press.

Smith, A. (1776). *Una investigación sobre la naturaleza y causas de la riqueza de las naciones*. W. Strahan and T. Cadell.

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.
