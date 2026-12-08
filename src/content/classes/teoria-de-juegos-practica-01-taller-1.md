---
title: "Práctica 01: Taller 1 Resuelto (Forma Estratégica y Nash)"
course: "teoria-de-juegos"
order: 9
classType: "practica"
description: "Solución clara y paso a paso de los 19 problemas del Primer Taller: árboles a matrices, EIEED, Nash puras y mixtas, comunes, suma cero y lecturas."
math: true
unit: "Unidad 2: Forma Estratégica y Aplicaciones"
bloom: [aplicar, analizar, evaluar]
conceptos: ["EIEED", "Equilibrio de Nash", "Suma cero", "Tragedia de los comunes"]
---

> **Repaso previo (Recorderis):** Este taller evalúa [Clase 01 (Dilemas)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-01-introduccion-dilemas), [Clase 02 (Forma Extensiva)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-02-forma-extensiva-sin-dolor), [Clase 03 (Forma Estratégica)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-03-forma-estrategica-estrategia), [Clase 04 (EIEED)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-04-dominancia-eieeed-racionalizabilidad), [Clase 05 (Equilibrio de Nash)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas) y [Clase 06 (Suma Cero)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-06-suma-cero-von-neumann).

## Cómo Usar Esta Práctica sin Sufrir

Este taller reúne los 19 puntos del Primer Taller oficial de la facultad, reescritos en español claro y resueltos paso a paso. Antes de mirar cada solución, pregúntate siempre qué haría una persona racional si estuviera sentada en esa silla, y solo después traduce la jugada a símbolos.

## Problemas 1 a 5: Árboles, Matrices y EIEED

**Problema 1 (Firma entrante y monopolista):** una firma entrante ($E$) decide entre entrar o no entrar a un mercado donde el monopolista ($M$) gana \$2 millones. Si $E$ no entra, queda ($0, 2$). Si entra, $M$ elige entre conceder ($(1, 1)$) o pelear ($(-1, -1)$).
* **Solución:** en forma estratégica ($2 \times 2$), $E$ tiene $S_E = \{\text{Entrar}, \text{No entrar}\}$ y $M$ tiene $S_M = \{\text{Conceder}, \text{Pelear}\}$. Subrayando mejores respuestas hallamos **dos Equilibrios de Nash en puras**: ($\text{Entrar}, \text{Conceder}$) y ($\text{No entrar}, \text{Pelear}$). En la Unidad 3 veremos por qué el segundo depende de una amenaza no creíble.

**Problema 2 (Árbol de Figura 1 a forma estratégica):** el Jugador 1 elige $A$ o $B$; el Jugador 2 responde sin observar $A$ o $B$.
* **Solución:** como el Jugador 2 tiene un único conjunto de información con dos nodos conectados, la forma extensiva equivale a una matriz $2 \times 2$ simultánea. Tras construir la tabla de pagos terminales y verificar mejores respuestas cruzadas, identificamos el Equilibrio de Nash donde ningún jugador mejora desviándose.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-arbol-fig1-light.svg" alt="Árbol en forma extensiva de la Figura 1 del Taller 1" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-arbol-fig1-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

**Problema 3 (Batalla de los Sexos: Baloncesto y Compras):** con pagos ($2, 1$) en Baloncesto y ($1, 2$) en Compras (y ($0, 0$) en desacuerdo):
* **Solución:** los dos equilibrios en puras son ($B, B$) y ($C, C$). En estrategias mixtas, Él juega $B$ con $p^* = 2/3$ para volver indiferente a Ella, y Ella juega $B$ con $q^* = 1/3$ para volver indiferente a Él, obteniendo un pago esperado de $2/3$ cada uno.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-batalla-mixtas-light.svg" alt="Equilibrios en estrategias puras y mixtas en la Batalla de los Sexos" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-batalla-mixtas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

**Problema 4 (Tablas 2 y 3 por EIEED y Nash):**
* **Solución:** aplicamos eliminación iterativa de estrategias estrictamente dominadas (EIEED). En la Tabla 2, primero descartamos la columna dominada del Jugador 2, lo que permite descartar la fila inferior del Jugador 1 y deja una única celda sobreviviente que es automáticamente el único Equilibrio de Nash. En la Tabla 3 procedemos igual comparando fila por fila y columna por columna hasta aislar las estrategias racionalizables y verificar los cruces de mejor respuesta.

**Problema 5 (Teoría de Juegos vs. Macroeconomía):**
* **Solución:** mientras la macroeconomía tradicional suele modelar agentes representativos tomadores de precios o reglas agregadas fijas, la Teoría de Juegos introduce interacción estratégica directa entre pocos decisores (bancos centrales, sindicatos, gobiernos, oligopolios), explicando fenómenos como la inconsistencia temporal, las guerras comerciales y las corridas bancarias.

## Problemas 6 a 12: Pastel, Cabras y Racionalizabilidad

**Problemas 6 a 8 (Preguntas conceptuales sobre Nash y EIEED):**
* **Solución:** primero, todo juego finito tiene al menos un Equilibrio de Nash (en puras o en mixtas) por el Teorema de Nash, pero no siempre es único. Segundo, una estrategia que sobrevive a la EIEED no necesariamente forma parte de un Equilibrio de Nash en puras, pero **ninguna estrategia estrictamente dominada puede jugarse jamás con probabilidad positiva en un Equilibrio de Nash**.

**Problema 9 (Dividir el pastel ($x, y$) ):** dos jugadores piden simultáneamente $x, y \ge 0$. Si $x + y \le 100$, cada uno recibe lo que pidió; si $x + y > 100$, ambos reciben $0$.
* **Solución:** cualquier pareja ($x, y$) con $x + y = 100$ es un Equilibrio de Nash en puras: si alguien pide más se pasa de $100$ y cobra $0$, y si pide menos deja plata sobre la mesa. Además, ($100, 100$) (o pedir por encima de $100$ ) muestra por qué existen equilibrios degenerados cuando todos exigen demasiado.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-pastel-frontera-light.svg" alt="Frontera de eficiencia y equilibrios al dividir el pastel" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-pastel-frontera-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

**Problema 10 (Figuras 2 a 4):** convertimos cada árbol en su tabla estratégica contando los conjuntos de información de cada jugador y revisando los pagos en cada perfil de guiones completos.

**Problema 11 (Cabras en el potrero común):** $n$ campesinos eligen cuántas cabras $g_i$ pastar con valor por cabra $v(G)$ decreciente y costo $c$ por cabra.
* **Solución:** cada campesino maximiza $g_i v(g_i + G_{-i}) - c g_i$. La condición de primer orden $v(G^*) + g_i v'(G^*) = c$ sumada sobre $n$ muestra que en Equilibrio de Nash se meten $G^*$ cabras, estrictamente por encima del óptimo social $G^{**}$ donde $v(G^{**}) + G^{**} v'(G^{**}) = c$, porque cada quien ignora el daño marginal $g_j v'(G)$ que impone a los demás.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica1-cabras-comunes-light.svg" alt="Sobreexplotación en equilibrio de Nash frente al óptimo social en comunes" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica1-cabras-comunes-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

**Problema 12 (Tabla 4 racionalizables):** verificamos qué estrategias son mejores respuestas a alguna creencia racionalizable sobre el rival, confirmando la equivalencia con la EIEED en dos jugadores.

## Problemas 13 a 19: Reparto de 10 Dólares, Suma Cero, Penaltis y Lecturas

**Problema 13 (Tabla 6 reparto de \$10):** al igual que en el problema del pastel, todo reparto exacto que sume $10$ sin dejar sobras ni pasarse constituye un equilibrio estable.

**Problemas 14 a 17 (Matrices de suma cero y el tiro penal):**
* **Solución:** en cada matriz calculamos $v_1 = \max \min$ por filas y $v_2 = \min \max$ por columnas. Si $v_1 = v_2$, existe punto de silla en puras. Si $v_1 < v_2$ (como en el tiro penal entre pateador y arquero con `11` pasos de distancia), resolvemos las probabilidades mixtas igualando los pagos esperados de patear a la izquierda o a la derecha (y al centro si aplica), garantizando el valor único del juego $v^*$ del Teorema Minimax de Von Neumann.

**Problemas 18 y 19 (Resúmenes de Myerson 1999 y Rubinstein 1999):**
* **Solución:** Myerson (1999) destaca cómo el Equilibrio de Nash unificó el análisis de instituciones y mercados imperfectos más allá de la competencia perfecta. Rubinstein (1999) subraya que los modelos de juegos son fábulas formales diseñadas para clarificar intuiciones estratégicas y no recetas mecánicas ciegas.

## Mini-glosario

* **Punto de silla:** resultado en suma cero donde el máximo de la columna coincide con el mínimo de la fila.
* **Estrategia racionalizable:** estrategia que puede justificarse como mejor respuesta bajo alguna creencia coherente sobre el comportamiento racional de los rivales.
* **Óptimo social:** asignación que maximiza la suma total de excedentes o utilidades de todos los participantes, internalizando las externalidades mutuas.

## Referencias

* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Myerson, R. B. (1999). Nash equilibrium and the history of economic theory. *Journal of Economic Literature*, 37(3), 1067-1082.
