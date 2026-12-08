---
title: "Práctica 03: Taller de Externalidades Ambientales"
course: "microeconomia-ii"
order: 16
classType: "practica"
description: "Taller reescrito a partir de la Guía de Estudio de Externalidades: equilibrio privado, Coase, impuesto pigouviano, normas y Tobón-Vasco."
math: true
unit: "Unidad 3: Externalidades"
bloom: [aplicar, analizar, evaluar]
conceptos: ["Externalidad", "Impuesto pigouviano", "Teorema de Coase"]
---

## Orientación del taller y conexión con las clases

Este taller reescribe y ordena con claridad los problemas de la Guía de Estudio de Externalidades Ambientales, conectando cada ejercicio con las Clases 11, 12 y 13 y con el simulador de mitigación. Te recomendamos graficar primero el beneficio marginal y ambos costos marginales (privado y social) antes de resolver los sistemas algebraicos y contrastar tus resultados con la sección de soluciones.

> **Consejo de parcial:** En problemas de externalidades, escribe siempre por separado la función de beneficio neto privado y la función de bienestar social. El impuesto pigouviano óptimo `$t^*$` es igual al daño marginal externo `$CMgE$` **evaluado en el óptimo social `$Q^*$`** (no necesariamente en `$Q_m$` cuando el daño es cuadrático).

> **Errores frecuentes:** Evaluar el impuesto pigouviano en la cantidad de mercado `$Q_m$` cuando el daño externo es no lineal `$(D(Q) = c Q^2)$`, olvidar restar el impuesto en los beneficios de la empresa o confundir la distribución de rentas entre norma e impuesto.

> **Laboratorio interactivo:** Experimenta en vivo con impuestos pigouvianos, normas y tecnología de mitigación en el [Simulador Tobón-Vasco](/cursos/microeconomia-ii/microeconomia-ii-15-clase-13-simulador-tobon-vasco-mitigacion "Abrir simulador de mitigación") y en el [Laboratorio de Gráficas](/laboratorio "Abrir modelo de externalidades y PIE").

## Ejercicios propuestos (Guía reescrita)

### Ejercicio 1 (Conexión: [Clase 11](/cursos/microeconomia-ii/microeconomia-ii-13-clase-11-externalidades-coase "Recorderis: Clase 11: Externalidades, Óptimo Social y Teorema de Coase") — Daño marginal externo creciente)
Una industria química enfrenta una demanda inversa `$P(Q) = 120 - Q$`, costo total privado `$CT_P(Q) = 20Q$` y genera un daño hídrico cuadrático `$D(Q) = 0.5 Q^2$`. Calcula: (a) el equilibrio de mercado libre `$Q_m$`, (b) el óptimo social `$Q^*$`, (c) el impuesto pigouviano exacto `$t^*$` y (d) la pérdida irrecuperable `$PIE$` sin regulación.

### Ejercicio 2 (Conexión: [Clase 11](/cursos/microeconomia-ii/microeconomia-ii-13-clase-11-externalidades-coase "Recorderis: Clase 11: Externalidades, Óptimo Social y Teorema de Coase") — Teorema de Coase: acería y piscifactoría)
Una acería tiene beneficios totales `$\Pi_A(x) = 40x - x^2$` al producir `$x$` toneladas, mientras que una piscifactoría río abajo sufre un daño total `$D(x) = x^2$`. Suponiendo costos de transacción nulos, encuentra el nivel eficiente `$x^*$` y calcula cuánto dinero máximo está dispuesta a pagar o exigir cada parte cuando: (a) la acería tiene derecho a contaminar y (b) la piscifactoría tiene derecho al agua limpia.

### Ejercicio 3 (Conexión: [Clase 12](/cursos/microeconomia-ii/microeconomia-ii-14-clase-12-normas-impuestos-colombia "Recorderis: Clase 12: Normas, Impuestos Pigouvianos y Casos Colombia") — Normas frente a impuestos con dos empresas)
Dos fábricas contaminan un valle con costos marginales de reducción distintos: `$CMgR_1(r_1) = 2 r_1$` y `$CMgR_2(r_2) = 6 r_2$`, donde `$r_i$` son toneladas reducidas. El regulador necesita reducir en total `$R = 40$` toneladas. Compara el costo total agregado bajo: (a) una norma uniforme que exige `$r_1 = r_2 = 20$`, y (b) un impuesto o permiso negociable por tonelada emitida.

### Ejercicio 4 (Conexión: [Clase 12](/cursos/microeconomia-ii/microeconomia-ii-14-clase-12-normas-impuestos-colombia "Recorderis: Clase 12: Normas, Impuestos Pigouvianos y Casos Colombia") — Regulación ambiental en Colombia)
Explica por qué el Pico y Placa en Medellín (norma de comando y control) puede perder efectividad en el mediano plazo frente a un cargo por congestión o un impuesto al carbono, y analiza qué ocurre con la equidad distributiva en ambos casos.

### Ejercicio 5 (Conexión: [Clase 13](/cursos/microeconomia-ii/microeconomia-ii-15-clase-13-simulador-tobon-vasco-mitigacion "Recorderis: Clase 13: Modelo Tobón-Vasco y Simulador de Externalidades") — Modelo Tobón y Vasco)
Una firma cuenta con tecnología limpia barata `$C_D(q) = 0.5 q^2$` hasta `$\bar{q} = 10$` y tecnología costosa `$C_C(q) = 1.5 q^2$` para `$q > 10$`. Determina el salto vertical en el costo marginal en `$q = 10$` y explica qué sucede si el regulador fija una tasa ambiental `$t = 18$`.

### Ejercicio 6 (Conexión: [Clase 11](/cursos/microeconomia-ii/microeconomia-ii-13-clase-11-externalidades-coase "Recorderis: Clase 11: Externalidades, Óptimo Social y Teorema de Coase") — Externalidad positiva)
La vacunación contra un virus tiene demanda privada `$BMgP(Q) = 80 - Q$`, costo marginal constante `$CMg = 30$` y genera un beneficio externo marginal `$BMgE = 20$` por cada dosis adicional (menor contagio a terceros). Halla la cantidad de mercado `$Q_m$`, el óptimo social `$Q^*$` y el subsidio pigouviano óptimo `$s^*$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/practica3-deposito-reembolsable-light.svg" alt="Sistema de depósito reembolsable que eleva la tasa de reciclaje desde r0 hasta el óptimo social r*." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/practica3-deposito-reembolsable-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Sistema de depósito reembolsable que eleva la tasa de reciclaje desde r0 hasta el óptimo social r*.</figcaption>
</figure>

## Soluciones paso a paso

### Solución 1
1. **Equilibrio privado:** `$BMg(Q_m) = CMgP(Q_m) \implies 120 - Q_m = 20 \implies Q_m = 100$`, `$P_m = 20$`.
2. **Óptimo social:** El daño marginal externo es `$CMgE(Q) = D'(Q) = Q$`. Por tanto `$CMgS(Q) = 20 + Q$`. Igualando `$BMg = CMgS$`:
   `
   $$
   120 - Q^* = 20 + Q^* \implies 2Q^* = 100 \implies Q^* = 50, \qquad P^* = 70
   $$
`
3. **Impuesto pigouviano óptimo:** Debe igualar al `$CMgE$` evaluado en `$Q^* = 50$`, luego `$t^* = Q^* = 50$` por unidad. Nota que si alguien evaluara en `$Q_m = 100$`, pondría un impuesto erróneo de `$100$`.
4. **Pérdida Irrecuperable `$(PIE)$`:** Entre `$Q^* = 50$` y `$Q_m = 100$`, la base es `$50$` y la altura vertical es `$CMgS(100) - CMgP(100) = 120 - 20 = 100$`:
   `
   $$
   PIE = \frac{1}{2}(100 - 50)(100) = 2500
   $$
`

### Solución 2
El beneficio neto social es `$W(x) = 40x - x^2 - x^2 = 40x - 2x^2$`. Derivando: `$W'(x) = 40 - 4x = 0 \implies x^* = 10$`. Sin acuerdo, el óptimo privado de la acería es `$40 - 2x = 0 \implies x_m = 20$`.
- **(a) Derecho a contaminar (parte en `$x_m = 20$`, respectivamente):** En `$x = 20$`, `$\Pi_A(20) = 400$` y `$D(20) = 400$`. En `$x^* = 10$`, `$\Pi_A(10) = 300$` y `$D(10) = 100$`. La acería pierde `$100$` de beneficio al bajar de `$20$` a `$10$`, mientras la piscifactoría se ahorra `$300$` de daño. Por tanto, cualquier pago `$P \in [100, 300]$` de la piscifactoría a la acería logra el acuerdo en `$x^* = 10$`.
- **(b) Derecho al agua limpia (parte en `$x = 0$`, respectivamente):** En `$x = 0$`, ambos tienen `$0$`. Al subir a `$x^* = 10$`, la acería gana `$300$` y la piscifactoría sufre `$100$` de daño. Cualquier pago `$P \in [100, 300]$` de la acería a la piscifactoría alcanza también `$x^* = 10$`.

### Solución 3
- **(a) Norma uniforme `$(r_1 = r_2 = 20)$`:**
  `$CT_1(20) = \int_0^{20} 2r\,dr = 20^2 = 400$`.
  `$CT_2(20) = \int_0^{20} 6r\,dr = 3(20^2) = 1200$`.
  Costo total agregado bajo la norma: `$400 + 1200 = 1600$`.
- **(b) Impuesto o permisos negociables:** La eficiencia iguala los costos marginales `$2r_1 = 6r_2 \implies r_1 = 3 r_2$`. Con `$r_1 + r_2 = 40$`, obtenemos `$4 r_2 = 40 \implies r_2^* = 10$` y `$r_1^* = 30$`, con impuesto `$\tau^* = 2(30) = 60$`.
  Los costos totales son `$CT_1(30) = 30^2 = 900$` y `$CT_2(10) = 3(10^2) = 300$`, sumando `$1200$` (un ahorro social de `$400$`, respectivamente).

### Solución 4
El Pico y Placa es una cuota física (C&C) que prohíbe circular ciertos días sin cobrar por la congestión ni recaudar ingresos. Los hogares de ingresos altos evitan la restricción comprando un segundo vehículo más antiguo y contaminante, reduciendo la efectividad ambiental. Un cargo por congestión o impuesto al carbono internaliza el costo social por kilómetro o tonelada de `$\text{CO}_2\text{e}$`, incentiva el cambio hacia transporte público y genera recaudo fiscal `$(t^* Q^*)$` que puede destinarse a subsidiar movilidad limpia para hogares de bajos ingresos.

### Solución 5
Derivando ambas tecnologías: `$CMg_D(q) = q$` para `$q \le 10$` y `$CMg_C(q) = 3q$` para `$q > 10$`. En `$q = 10$`, `$CMg_D(10) = 10$` mientras que `$CMg_C(10) = 30$`. El salto vertical es `$\Delta CMg = 30 - 10 = 20$`. Como la tasa ambiental `$t = 18$` cae estrictamente dentro del intervalo abierto `$(10, 30)$`, a la firma le resulta rentable reducir hasta `$q = 10$` usando la tecnología barata (donde `$t = 18 > 10$`, respectivamente), pero no le conviene activar la tecnología costosa (donde tendría que pagar `$30 > 18$`, respectivamente), quedando anclada en `$\bar{q} = 10$`.

### Solución 6
1. **Mercado libre:** `$BMgP = CMg \implies 80 - Q_m = 30 \implies Q_m = 50$`.
2. **Óptimo social:** El Beneficio Marginal Social es `$BMgS = BMgP + BMgE = (80 - Q) + 20 = 100 - Q$`. Igualando `$BMgS = CMg$`:
   `
   $$
   100 - Q^* = 30 \implies Q^* = 70
   $$
`
3. **Subsidio pigouviano óptimo:** `$s^* = BMgE(Q^*) = 20$` por dosis, que reduce el precio pagado por el usuario a `$30 - 20 = 10$`, elevando la demanda hasta `$80 - 10 = 70$`.

> **Siguiente paso:** En la [Clase 14](/cursos/microeconomia-ii/microeconomia-ii-17-clase-14-diferenciacion-bienes-samuelson-lindahl "Recorderis: Clase 14: Diferenciación Conceptual II (Bienes y Samuelson)") iniciamos la Unidad 4 (Bienes Públicos y Economía de Redes) con nuestra segunda clase de diferenciación conceptual: tipología de bienes y contraste entre bienes privados y regla de Samuelson.

## Mini-glosario

**Externalidad:** Efecto directo sobre terceros no reflejado en los precios de mercado.

**Equilibrio:** Asignación privada o regulada donde los agentes optimizan frente a las reglas o impuestos vigentes.

## Referencias

Coase, R. H. (1960). The Problem of Social Cost. *Journal of Law and Economics*, 3, 1–44.

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.
