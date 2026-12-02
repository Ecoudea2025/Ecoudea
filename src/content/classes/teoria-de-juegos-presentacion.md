---
title: "Presentación: Panorama Completo del Curso y la Revolución de Nash"
course: "teoria-de-juegos"
order: 1
classType: "presentacion"
description: "Mapa completo de las cuatro unidades del curso de Teoría de Juegos (1503704, UdeA), su conexión histórica desde Cournot y von Neumann hasta Nash, y la guía para leer la notación formal sin perder la intuición."
math: true
unit: "Unidad 1: Estructura Teórica"
conceptos: ["Interacción estratégica", "Equilibrio de Nash", "Forma extensiva", "Forma estratégica"]
---

## ¿Por qué estudiar Teoría de Juegos en Economía?

En la microeconomía clásica —cuyo punto culminante es el **Equilibrio General de Arrow-Debreu**— cada agente toma decisiones mirando únicamente un vector de precios que nadie controla individualmente. Si eres consumidor o firma precio-aceptante, optimizas tu propia función objetivo suponiendo que tus acciones no alteran el entorno ni provocan reacciones de los demás.

El problema es que gran parte de la economía real no funciona así. Cuando dos aerolíneas fijan tarifas, cuando un sindicato negocia salarios con una empresa, cuando una firma decide si entra a un mercado dominado por un monopolista o cuando varios campesinos comparten un campo comunal de pastoreo, **tu mejor decisión depende directamente de lo que decida el otro, y lo que decida el otro depende de lo que crea que harás tú**.

Como documenta **Roger Myerson (1999)** en su ensayo sobre el cincuentenario del equilibrio de Nash, esta transición redefinió la economía misma: pasamos de estudiarla solo como la asignación de bienes materiales en mercados competitivos a entenderla como el **análisis de los incentivos en cualquier institución social**. Para lograrlo, necesitábamos una gramática matemática nueva —y ahí es donde suele aparecer la famosa *"notación rara"* del curso. Antes de escribir la primera letra griega, veamos el mapa completo de adónde vamos.

---

## El Panorama Completo del Curso (4 Unidades)

Todo el curso oficial (**Código 1503704**, Departamento de Economía, Universidad de Antioquia) se organiza alrededor de dos ejes fundamentales: **el tiempo** (¿deciden a la vez o uno después del otro?) y **la información** (¿conocen las reglas y pagos de todos, o hay atributos privados ocultos?).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/panorama-curso-light.svg" alt="Mapa de cuatro cuadrantes que cruza la dimensión temporal (estático frente a dinámico) con la estructura de información (completa frente a incompleta) para ubicar las cuatro unidades del curso." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/panorama-curso-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: arquitectura global del curso de Teoría de Juegos según la dimensión temporal y el régimen de información.</figcaption>
</figure>

| Unidad | Semanas | Pregunta Central | Herramientas y Conceptos Clave |
| :--- | :--- | :--- | :--- |
| **1. Estructura Teórica** | 2 | ¿Cómo traducimos una historia estratégica en un objeto matemático preciso? | Dilemas clásicos, árbol en forma extensiva `$(K, Z, R, P, H_i)$`, estrategia completa `$s_i: H_i \to A_i$`, forma estratégica `$G(\Gamma)$`, memoria perfecta y Teorema de Kuhn. |
| **2. Análisis de la Forma Estratégica** | 4 | ¿Qué harán agentes racionales que eligen simultáneamente? | Dominancia estricta, E.I.E.E.D., Equilibrio de Nash (puras y mixtas), existencia (Nash 1951; Debreu-Fan-Glicksberg), Suma Cero (Maximin/Minimax), racionalizabilidad, Cournot, Bertrand y bienes públicos. |
| **3. Refinamientos del Equilibrio** | 5 | ¿Cómo descartar equilibrios absurdos basados en amenazas vacías en juegos dinámicos? | Amenazas no creíbles, Inducción hacia atrás, Equilibrio Perfecto en Subjuegos (ENPS), Stackelberg, negociación de Rubinstein, equilibrio perfecto y `$\varepsilon$`-perfecto. |
| **4. Información Incompleta** | 5 | ¿Cómo decido cuando desconozco el tipo, los costos o la habilidad del rival? | Naturaleza `$(N=0)$`, Juegos Bayesianos, Equilibrio de Bayes-Nash (BNE), señalización en el mercado laboral, subastas y selección adversa. |

---

## De Cournot y von Neumann a John Nash: La Historia Detrás de las Fórmulas

Para no memorizar definiciones en el vacío, conviene entender qué problema histórico resolvió cada concepto que verás en clase (Myerson, 1999):

1. **Augustin Cournot (1838)** resolvió el primer equilibrio no cooperativo en su modelo de duopolio, pero lo trató como un truco específico para cantidades de empresas, no como una metodología general.
2. **Émile Borel (1921) y John von Neumann (1928)** descubrieron la idea brillante de **estrategia**: un plan completo que especifica qué hacer en cada contingencia posible antes de que empiece el juego. Con ello demostraron que todo juego dinámico puede comprimirse en una matriz (**forma normal**) y probaron el **Teorema Minimax** para juegos de dos personas y suma cero. Sin embargo, von Neumann impuso dos restricciones muy fuertes: pagos transferibles y suma cero (lo que uno gana, el otro lo pierde).
3. **John F. Nash Jr. (1950, 1951)** rompió ambas ataduras en apenas unas páginas de su tesis doctoral en Princeton. Definió el **Equilibrio de Nash** para juegos generales (de suma no cero, con `$n$` jugadores y sin utilidad transferible) como un perfil donde **ningún jugador tiene incentivos unilaterales para desviarse**, y demostró su existencia en estrategias mixtas usando el teorema del punto fijo de Kakutani.
4. **Reinhard Selten (1965, 1975) y John Harsanyi (1967–1968)** completaron la arquitectura moderna: Selten mostró que la forma normal puede generar equilibrios dinámicamente irracionales (amenazas no creíbles) e introdujo la **perfección en subjuegos**, mientras que Harsanyi transformó la falta de información en un movimiento inicial de la **Naturaleza** para fundar los **juegos bayesianos**.

> **Cómo usar este curso:** En cada clase primero construiremos la **intuición del dilema humano o económico**, luego traduciremos cada símbolo de la **notación formal** a castellano claro, resolveremos el álgebra paso a paso con apoyo visual y finalmente conectaremos el resultado con aplicaciones reales.

---

## Bibliografía Base del Curso

* **Fudenberg, D. y Tirole, J. (1991).** *Game Theory*. The MIT Press.
* **Gibbons, R. (1992).** *Game Theory for Applied Economists*. Princeton University Press.
* **Myerson, R. B. (1999).** "Nash Equilibrium and the History of Economic Theory". *Journal of Economic Literature*, 37(3), 1067–1082.
* **Vega-Redondo, F. (2003).** *Economics and the Theory of Games*. Cambridge University Press.
