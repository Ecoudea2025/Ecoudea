---
title: "Clase 10: Funciones de Bienestar Social y Justicia"
course: "microeconomia-ii"
order: 11
classType: "clase"
description: "Comparación formal y matemática entre funciones de bienestar social Benthamita, Rawlsiana, Bergson-Samuelson, Nozick, Varian y Nietzscheana."
math: true
unit: "Unidad 2: Elección Social y Bienestar"
bloom: [entender, aplicar, evaluar]
conceptos: ["Bienestar social", "Utilitarismo", "Criterio de Rawls"]
---

## De la eficiencia paretiana a los juicios distributivos

> **Conexión previa:** En la [Clase 09](/cursos/microeconomia-ii/microeconomia-ii-10-clase-09-votacion-votante-mediano "Recorderis: Clase 09: Mecanismos de Votación y Votante Mediano") vimos cómo la votación elige una política pública cuando las preferencias son unimodales. Sin embargo, el criterio de Pareto y la regla de mayoría no nos dicen cómo comparar dos puntos sobre la curva de contrato donde un agente gana y el otro pierde. Para eso necesitamos una Función de Bienestar Social `$(W)$`.

Una **Función de Bienestar Social (FBS)** de Bergson-Samuelson asigna un número real `$W(U_1, U_2, \dots, U_N)$` a cada vector de utilidades individuales. A diferencia de la Caja de Edgeworth donde solo importa el orden ordinal, agregar utilidades entre personas exige aceptar algún grado de **comparabilidad interpersonal cardinal** (Varian, 2015).

Para visualizar las diferencias filosóficas y matemáticas entre escuelas, consideremos una sociedad de dos individuos con utilidades `$(U_1, U_2)$` que se enfrentan a una **Frontera de Posibilidades de Utilidad (FPU)** dada por `$U_1^2 + U_2^2 = 100$` (o en versión lineal `$U_1 + 2 U_2 = 120$`, respectivamente). Cada escuela de justicia define una forma distinta para `$W(U_1, U_2)$`:

| Escuela / Criterio | Forma funcional `$W(U_1, U_2)$` | Curva de indiferencia social | Prioridad ética |
| :--- | :--- | :--- | :--- |
| Benthamita (Utilitarista) | `$W = U_1 + U_2$` | Rectas con pendiente `$-1$` | Suma total de utilidad sin importar desigualdad |
| Bergson-Samuelson general | `$W = \alpha_1 U_1 + \alpha_2 U_2$` o CES | Rectas ponderadas o curvas convexas | Ponderación explícita según aversión a desigualdad |
| Rawlsiana (Maximin) | `$W = \min\{U_1, U_2\}$` | Ángulos rectos (Leontief) sobre `$U_1 = U_2$` | Maximizar el bienestar del individuo peor situado |
| Nietzscheana (Maximax) | `$W = \max\{U_1, U_2\}$` | Ángulos invertidos hacia el máximo | Maximizar el potencial del individuo más favorecido |

## Deducción paso a paso: Bentham frente a Rawls sobre la FPU

Supongamos que la Frontera de Posibilidades de Utilidad viene dada por la curva cóncava `$U_1^2 + 4 U_2^2 = 100$`, con pendiente en valor absoluto `$|dU_2 / dU_1| = U_1 / (4 U_2)$`. Calculemos el óptimo social bajo tres criterios distintos:

1. **Óptimo Benthamita `$(W = U_1 + U_2)$`:**
   La pendiente de la curva de isobienestar es `$-1$`. Igualamos la pendiente de la FPU a `$1$`:

   $$
   \begin{aligned}
   \frac{U_1}{4 U_2} &= 1 \implies U_1 = 4 U_2 \\
   (4 U_2)^2 + 4 U_2^2 &= 100 \implies 20 U_2^2 = 100 \implies U_2^B = \sqrt{5} \approx 2.24 \\
   U_1^B &= 4\sqrt{5} \approx 8.94, \qquad W^B = 5\sqrt{5} \approx 11.18
   \end{aligned}
   $$

   Como producir utilidad para el individuo `$1$` es más barato en términos de recursos, el utilitarismo puro sacrifica al individuo `$2$` dejándolo con `$2.24$` mientras `$1$` recibe `$8.94$`.

2. **Óptimo Rawlsiano `$(W = \min\{U_1, U_2\})$`:**
   El vértice de las curvas en ángulo recto exige igualdad de utilidades `$(U_1 = U_2)$` sobre la FPU:

   $$
   \begin{aligned}
   U_1^2 + 4 U_1^2 &= 100 \implies 5 U_1^2 = 100 \implies U_1^R = U_2^R = \sqrt{20} \approx 4.47
   \end{aligned}
   $$

   El individuo más desfavorecido duplica su bienestar (como `$4.47$` frente a `$2.24$`, respectivamente), aunque la suma total cae de `$11.18$` a `$8.94$`.

3. **Función CES con aversión intermedia `$(W = (U_1^{1-\gamma} + U_2^{1-\gamma})^{1/(1-\gamma)})$`:**
   Cuando `$\gamma = 0$` recuperamos a Bentham; cuando `$\gamma \to \infty$` recuperamos a Rawls; para `$\gamma \in (0, \infty)$` obtenemos equilibrios intermedios estrictamente convexos.

> **Intuición económica:** El parámetro `$\gamma$` en una función CES mide la aversión social a la desigualdad. A medida que `$\gamma$` crece, la sociedad está dispuesta a sacrificar más suma total de utilidad con tal de elevar el piso del agente más vulnerable.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/frontera-bienestar-social-light.svg" alt="Frontera de Posibilidades de Utilidad (FPU) comparando el óptimo utilitarista de Bentham y el rawlsiano." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/frontera-bienestar-social-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Frontera de Posibilidades de Utilidad (FPU) comparando el óptimo utilitarista de Bentham y el rawlsiano.</figcaption>
</figure>

## Alternativas no welfaristas: Nozick y Varian

No toda teoría de justicia acepta que el bienestar dependa solo de las utilidades finales:

- **Robert Nozick (Justicia procedimental o libertaria):** Rechaza cualquier redistribución basada en resultados finales. Una asignación es justa si proviene de una adquisición inicial legítima y de transferencias voluntarias libres de coerción, sin importar cuán desigual sea la distribución resultante de `$(U_1, U_2)$`.
- **Hal Varian (Asignación libre de envidia y equitativa):** Propone un criterio ordinal que evita comparar utilidades interpersonales. Una asignación es **libre de envidia** si ningún agente prefiere estrictamente la cesta del otro a la suya propia (como `$\mathbf{x}^i \succsim_i \mathbf{x}^k$` para todo `$i, k$`, respectivamente), y es **equitativa** si es simultáneamente libre de envidia y eficiente en el sentido de Pareto. Si todos parten de dotaciones iguales y comercian en equilibrio walrasiano, el resultado es siempre equitativo.

> **Error común:** Creer que toda asignación eficiente en Pareto es libre de envidia, o viceversa. Darle todos los bienes de la economía al agente `$A$` y nada al agente `$B$` es eficiente en Pareto (no se puede mejorar a `$B$` sin quitarle a `$A$`, respectivamente), pero `$B$` envidia por completo a `$A$`. Por otro lado, repartir todo en partes exactamente iguales es libre de envidia, pero rara vez es eficiente en Pareto si las preferencias difieren.

> **Siguiente paso:** En la [Práctica 02](/cursos/microeconomia-ii/microeconomia-ii-12-practica-02-eleccion-social-bienestar "Recorderis: Práctica 02: Taller de Elección Social y Bienestar") (Taller 2) resolveremos ejercicios completos sobre votación, unimodalidad, corrupción y funciones de bienestar social para consolidar la Unidad 2.

## Mini-glosario

**Bienestar social:** Ordenamiento normativo que evalúa asignaciones alternativas ponderando las utilidades o derechos de los individuos.

**Utilidad:** Nivel de satisfacción individual que sirve como insumo en las funciones welfaristas de Bentham y Rawls.

**Equilibrio:** Asignación que maximiza la función de bienestar social sujeta a las restricciones tecnológicas de la FPU.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
