---
title: "Práctica 02: Taller de Elección Social y Bienestar"
course: "microeconomia-ii"
order: 12
classType: "practica"
description: "Taller reescrito a partir de la Guía de Elección Social y parciales: Condorcet, Borda, Approval, Runoff, votante mediano y bienestar."
math: true
unit: "Unidad 2: Elección Social y Bienestar"
bloom: [aplicar, analizar, evaluar]
conceptos: ["Paradoja de Condorcet", "Votante mediano", "Bienestar social"]
---

## Orientación del taller y conexión con las clases

Este taller consolida la Unidad 2 integrando los ejercicios de la Guía de Elección Social con problemas aplicados inspirados en elecciones de Colombia y parciales recientes. Cada problema especifica su clase de referencia para estudiar de forma autónoma. Procura construir primero los duelos por pares o las condiciones marginales de bienestar por tu cuenta antes de contrastar tu procedimiento con las soluciones desarrolladas al final del taller.

> **Consejo de parcial:** En ejercicios de votación, construye primero la matriz de duelos por pares para detectar si existe un ganador de Condorcet. Luego verifica unimodalidad ordenando las alternativas sobre una línea y comprobando que ninguna curva individual tenga dos picos.

> **Errores frecuentes:** Confundir el ganador por pluralidad (solo cuenta primeros lugares) con el ganador de Condorcet (vence a todos en duelos uno a uno), y olvidar que la función Rawlsiana iguala las utilidades `$(U_1 = U_2)$` sobre la FPU sin usar pendientes.

> **Conexión con la teoría:** Repasa las demostraciones paso a paso de [Clase 08](/cursos/microeconomia-ii/microeconomia-ii-09-clase-08-eleccion-social-condorcet-arrow "Recorderis: Teorema de Arrow"), [Clase 09](/cursos/microeconomia-ii/microeconomia-ii-10-clase-09-votacion-votante-mediano "Recorderis: Votante Mediano") y [Clase 10](/cursos/microeconomia-ii/microeconomia-ii-11-clase-10-funciones-bienestar-social "Recorderis: Funciones de Bienestar Social") antes de revisar el solucionario.

## Ejercicios propuestos (Guía reescrita)

### Ejercicio 1 (Conexión: [Clase 08](/cursos/microeconomia-ii/microeconomia-ii-09-clase-08-eleccion-social-condorcet-arrow "Recorderis: Clase 08: Elección Social, Condorcet y Teorema de Arrow") — Paradoja de Condorcet)
Un comité de `$15$` profesores decide entre tres reformas curriculares: `$X$` (énfasis matemático), `$Y$` (énfasis aplicado) y `$Z$` (énfasis institucional). Seis votan `$X \succ Y \succ Z$`, cinco votan `$Y \succ Z \succ X$` y cuatro votan `$Z \succ X \succ Y$`. Determina el ganador bajo pluralidad, segunda vuelta, regla de Borda (3, 2, 1 puntos) y verifica si existe ganador de Condorcet.

### Ejercicio 2 (Conexión: [Clase 08](/cursos/microeconomia-ii/microeconomia-ii-09-clase-08-eleccion-social-condorcet-arrow "Recorderis: Clase 08: Elección Social, Condorcet y Teorema de Arrow") — Axioma `$IIA$` de Arrow)
Explica con precisión por qué el conteo de Borda viola el axioma de Independencia de las Alternativas Irrelevantes `$(IIA)$` y cómo la segunda vuelta viola la monotonicidad o `$IIA$` cuando un candidato moderado es eliminado en primera ronda.

### Ejercicio 3 (Conexión: [Clase 09](/cursos/microeconomia-ii/microeconomia-ii-10-clase-09-votacion-votante-mediano "Recorderis: Clase 09: Mecanismos de Votación y Votante Mediano") — Preferencias unimodales y elecciones)
Cinco votantes evalúan cuatro candidatos ordenados de izquierda a derecha `$(A, B, C, D)$`:
- Votante 1: `$A \succ B \succ C \succ D$`
- Votante 2: `$B \succ A \succ C \succ D$`
- Votante 3: `$C \succ B \succ D \succ A$`
- Votante 4: `$D \succ C \succ B \succ A$`
- Votante 5: `$A \succ D \succ B \succ C$`
Verifica cuáles votantes tienen preferencias unimodales bajo el orden `$(A, B, C, D)$` y determina qué ocurre si el Votante 5 cambia a `$C \succ D \succ B \succ A$`.

### Ejercicio 4 (Conexión: [Clase 09](/cursos/microeconomia-ii/microeconomia-ii-10-clase-09-votacion-votante-mediano "Recorderis: Clase 09: Mecanismos de Votación y Votante Mediano") — Votación por Aprobación)
En el comité de `$15$` profesores del Ejercicio 1, supón que cada votante aprueba sus dos primeras opciones bajo Votación por Aprobación (*Approval Voting*). Calcula los puntajes y compara el resultado con la pluralidad.

### Ejercicio 5 (Conexión: [Clase 09](/cursos/microeconomia-ii/microeconomia-ii-10-clase-09-votacion-votante-mediano "Recorderis: Clase 09: Mecanismos de Votación y Votante Mediano") — Modelo de gasto público `$g$` y corrupción `$K$`, respectivamente)
Una ciudad tiene `$N = 100$` habitantes, ingreso promedio `$\bar{y} = 40$` e ingreso mediano `$y_m = 25$`. Las preferencias sobre el bien público `$g$` son `$U_i(g) = (1-\tau)y_i + 2\ln(g)$`, donde `$g = (1-K)\tau N \bar{y}$`. Calcula el gasto público elegido por el votante mediano cuando la corrupción es `$K = 0$` y cuando sube a `$K = 0.25$`. ¿Qué tasa impositiva `$\tau$` paga la ciudad en ambos casos?

### Ejercicio 6 (Conexión: [Clase 10](/cursos/microeconomia-ii/microeconomia-ii-11-clase-10-funciones-bienestar-social "Recorderis: Clase 10: Funciones de Bienestar Social y Justicia") — Bentham, Rawls y Bergson-Samuelson)
La Frontera de Posibilidades de Utilidad de una sociedad de dos personas es `$U_1 + 2 U_2 = 120$`. Calcula las asignaciones óptimas bajo: (a) función Benthamita `$W = U_1 + U_2$`, (b) función ponderada `$W = U_1 + 3 U_2$`, y (c) función Rawlsiana `$W = \min\{U_1, U_2\}$`.

### Ejercicio 7 (Conexión: [Clase 10](/cursos/microeconomia-ii/microeconomia-ii-11-clase-10-funciones-bienestar-social "Recorderis: Clase 10: Funciones de Bienestar Social y Justicia") — Nozick frente a Varian)
Dos hermanas heredan `$10$` manzanas y `$2$` naranjas en partes iguales (como `$(5, 1)$` cada una). Sofía tiene `$U_S = X_S + Y_S$` y Laura tiene `$U_L = 2 X_L + Y_L$`. Si intercambian voluntariamente hasta llegar a una asignación eficiente en Pareto, evalúa si la asignación final es libre de envidia (Varian) y si cumple la justicia procedimental (Nozick).

## Soluciones paso a paso

### Solución 1
1. **Pluralidad (solo primeros lugares):** `$X$` obtiene `$6$` votos, `$Y$` obtiene `$5$` y `$Z$` obtiene `$4$`. Gana **`$X$`**.
2. **Segunda vuelta (Runoff):** Pasan los dos primeros (como `$X$` y `$Y$`, respectivamente). Los `$4$` votantes de `$Z$` prefieren `$X \succ Y$`, así que en segunda vuelta `$X$` suma `$6 + 4 = 10$` frente a `$5$` de `$Y$`. Gana **`$X$`**.
3. **Conteo de Borda (3, 2, 1):**
   - `$X$`: `$6(3) + 5(1) + 4(2) = 18 + 5 + 8 = 31$`.
   - `$Y$`: `$6(2) + 5(3) + 4(1) = 12 + 15 + 4 = 31$`.
   - `$Z$`: `$6(1) + 5(2) + 4(3) = 6 + 10 + 12 = 28$`.
   Empate técnico en `$31$` entre **`$X$` y `$Y$`** (como `$Z$` queda tercero).
4. **Duelos por pares (Condorcet):**
   - `$X$` vs `$Y$`: `$X$` recibe `$6 + 4 = 10$` votos contra `$5$` `$(X \succ Y)$`.
   - `$Y$` vs `$Z$`: `$Y$` recibe `$6 + 5 = 11$` votos contra `$4$` `$(Y \succ Z)$`.
   - `$Z$` vs `$X$`: `$Z$` recibe `$5 + 4 = 9$` votos contra `$6$` `$(Z \succ X)$`.
   Se forma el ciclo `$X \succ Y \succ Z \succ X$`, por lo que **no existe ganador de Condorcet**.

### Solución 2
El conteo de Borda viola `$IIA$` porque el puntaje entre dos alternativas `$X$` e `$Y$` depende de cuántas opciones intermedias se ubiquen entre ellas: si un votante mueve una tercera alternativa irrelevante `$Z$` entre `$X$` y `$Y$`, modifica la diferencia de puntos entre `$X$` e `$Y$`. Por su parte, la segunda vuelta viola `$IIA$` porque la presencia de un candidato menor puede dividir los votos de un ganador de Condorcet, eliminándolo en primera ronda y cambiando el vencedor final.

### Solución 3
Bajo el orden lineal `$(A, B, C, D)$`:
- Votantes 1, 2, 3 y 4 tienen un único pico (en `$A$`, `$B$`, `$C$` y `$D$` respectivamente) y caen monótonamente hacia los lados: son **unimodales**.
- El Votante 5 ordena `$A \succ D \succ B \succ C$`: su utilidad es máxima en `$A$`, cae al pasar a `$B$` y `$C$`, pero vuelve a subir en el extremo `$D$`. Tiene dos picos (bimodal), violando la unimodalidad.
Si el Votante 5 cambia a `$C \succ D \succ B \succ A$`, su curva ahora sube hasta `$C$` y baja hacia `$B, A$` y `$D$`, volviéndose unimodal. Los cinco picos quedan en `$(A, B, C, C, D)$`, cuyo votante mediano es **`$C$`**, garantizando que `$C$` sea el ganador único de Condorcet por el Teorema de Black.

### Solución 4
Cada grupo aprueba sus dos primeras opciones:
- `$6$` votantes aprueban `$X$` y `$Y$`.
- `$5$` votantes aprueban `$Y$` y `$Z$`.
- `$4$` votantes aprueban `$Z$` y `$X$`.
Sumando aprobaciones totales: `$X$` recibe `$6 + 4 = 10$`, `$Y$` recibe `$6 + 5 = 11$` y `$Z$` recibe `$5 + 4 = 9$`. Bajo Votación por Aprobación gana **`$Y$`**, a diferencia de la pluralidad y la segunda vuelta donde ganó `$X$`. Esto muestra que `$Y$` genera mayor consenso amplio aunque no tenga mayoría de primeros lugares.

### Solución 5
La utilidad es `$U_i(g) = y_i - \frac{y_i g}{(1-K) N \bar{y}} + 2\ln(g)$`. Derivamos e igualamos a cero:

$$
\begin{aligned}
\frac{dU_i}{dg} &= -\frac{y_i}{(1-K) N \bar{y}} + \frac{2}{g} = 0 \\
g_i^* &= \frac{2(1-K) N \bar{y}}{y_i}
\end{aligned}
$$

Evaluamos en el votante mediano `$(y_m = 25, N = 100, \bar{y} = 40 \implies N\bar{y} = 4000)$`:
- Con `$K = 0$`: `$g_m^* = \frac{2(1)(4000)}{25} = 320$`. La tasa impositiva es `$\tau = \frac{320}{4000} = 0.08$` `$(8\%)$`.
- Con `$K = 0.25$`: `$g_m^* = \frac{2(0.75)(4000)}{25} = 240$`. La tasa impositiva es `$\tau = \frac{240}{0.75(4000)} = \frac{240}{3000} = 0.08$` `$(8\%)$`.
Nota el resultado notable: con utilidad cuasilineal logarítmica, cuando sube la corrupción `$K$`, el votante mediano mantiene la misma carga tributaria `$(8\%)$`, pero la ciudad pierde una cuarta parte de su bien público.

### Solución 6
La FPU lineal es `$U_1 + 2 U_2 = 120$`, cuya pendiente en valor absoluto es `$|dU_2/dU_1| = 0.5$` (producir `$1$` unidad de `$U_2$` sacrifica `$2$` unidades de `$U_1$`, respectivamente).
- **(a) Benthamita `$(W = U_1 + U_2)$`:** La pendiente social es `$1 > 0.5$`. Cada unidad de `$U_1$` vale igual que `$U_2$` en `$W$`, pero `$U_1$` es más barato en recursos. Solución de esquina: `$U_1^B = 120, U_2^B = 0$`, con `$W^B = 120$`.
- **(b) Ponderada `$(W = U_1 + 3 U_2)$`:** Ahora cada unidad de `$U_2$` pesa `$3$` veces más que `$U_1$` `$(1/3 < 0.5)$`. Solución de esquina opuesta: `$U_1 = 0, U_2 = 60$`, con `$W = 180$`.
- **(c) Rawlsiana `$(W = \min\{U_1, U_2\})$`:** Igualamos `$U_1 = U_2$` sobre la FPU: `$U_1 + 2 U_1 = 120 \implies 3 U_1 = 120 \implies U_1^R = U_2^R = 40$`.

### Solución 7
Parten de dotaciones iguales `$(5, 1)$`, luego al inicio no hay envidia. En intercambio, Laura valora más las manzanas `$(RMS_L = 2 > 1 = RMS_S)$`. Si intercambian `$1$` manzana de Sofía por `$1.5$` naranjas de Laura (no alcanza), Sofía entrega sus `$5$` manzanas a cambio de la `$1$` naranja de Laura a un precio relativo `$P_x / P_y = 1.5$`, o bien llegan a un punto en el borde donde Laura tiene todas las manzanas (como `$10$` manzanas y `$0$` naranjas si es esquina, o `$U_L \ge 11$`, respectivamente) y Sofía todas las naranjas `$(2)$` más algunas manzanas. Bajo el criterio de **Nozick**, cualquier resultado de intercambio voluntario desde dotaciones legítimas es justo. Bajo **Varian**, si partieron de dotaciones idénticas y comerciaron a un precio competitivo común `$p^* \in [1, 2]$`, ambas eligen su cesta óptima dentro del mismo conjunto presupuestario, garantizando que la asignación final sea **libre de envidia y eficiente en Pareto** (equitativa).

> **Siguiente paso:** En la [Clase 11](/cursos/microeconomia-ii/microeconomia-ii-13-clase-11-externalidades-coase "Recorderis: Clase 11: Externalidades, Óptimo Social y Teorema de Coase") iniciamos la Unidad 3 (Externalidades), analizando qué ocurre cuando la producción o el consumo afectan directamente a terceros sin pasar por un precio de mercado.

## Mini-glosario

**Equilibrio:** Resultado electoral o distributivo estable bajo una regla de votación o función de bienestar dada.

**Utilidad:** Indicador de bienestar individual que permite evaluar políticas públicas o justicia distributiva.

## Referencias

Arrow, K. J. (1950). A Difficulty in the Concept of Social Welfare. *Journal of Political Economy*, 58(4), 328–346.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
