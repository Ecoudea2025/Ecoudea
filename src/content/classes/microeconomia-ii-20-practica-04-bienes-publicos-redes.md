---
title: "Práctica 04: Taller de Bienes Públicos y Redes"
course: "microeconomia-ii"
order: 20
classType: "practica"
description: "Taller reescrito de Bienes Públicos y Redes: Samuelson-Lindahl, polizón en apartamento, Tobón-Jaramillo, redes con N=27 y N=33."
math: true
unit: "Unidad 4: Bienes Públicos y Redes"
bloom: [aplicar, analizar, evaluar]
conceptos: ["Regla de Samuelson", "Equilibrio de Lindahl", "Masa crítica"]
---

## Orientación del taller y conexión con las clases

Este taller reescribe y aclara los problemas de la Guía de Estudio de Bienes Públicos y Externalidades de Red, conectando cada ejercicio con las Clases 14, 15 y 16 y el simulador de Cramer. Identifica primero si el bien es público puro, club o recurso común, plantea la condición de Samuelson o la ecuación de masa crítica de red, y luego verifica tus cálculos con las soluciones completas.

> **Consejo de parcial:** En problemas de bienes públicos, verifica siempre si el enunciado pide la **suma vertical** (como `$\sum RMS_i = P_y/P_x$` para bien público) o **suma horizontal** (bien privado). En economía de redes, al resolver `$p(n) = c$` obtendrás dos raíces: la menor es siempre la masa crítica inestable `$(n_1)$` y la mayor es el equilibrio estable `$(n_2)$`.

> **Errores frecuentes:** Igualar `$RMS_1 = RMS_2$` en lugar de sumarlas para un bien público, olvidar la restricción agregada `$X_1 + X_2 + (P_y/P_x) Y = M_1 + M_2$`, y confundir el equilibrio inestable `$n_1$` con el equilibrio estable `$n_2$`.

> **Laboratorio interactivo:** Resuelve sistemas $2 \times 2$ y $6 \times 6$ en vivo en el [Simulador de Bienes Públicos](/cursos/microeconomia-ii/microeconomia-ii-18-clase-15-simulador-bienes-publicos-cramer "Abrir simulador de Cramer") y explora los equilibrios múltiples de red en el [Laboratorio de Gráficas](/laboratorio "Abrir modelo de economía de redes").

## Ejercicios propuestos (Guía reescrita)

### Ejercicio 1 (Conexión: [Clase 14](/cursos/microeconomia-ii/microeconomia-ii-17-clase-14-diferenciacion-bienes-samuelson-lindahl "Recorderis: Clase 14: Diferenciación Conceptual II (Bienes y Samuelson)") — Tipología de bienes)
Clasifica según rivalidad y exclusión los siguientes cuatro bienes: (a) una señal de radio abierta en FM, (b) un puente con peaje electrónico sin congestión, (c) un acuífero subterráneo sin medidores y (d) una entrada a concierto numerada. Explica qué fallo de mercado domina en cada caso no privado.

### Ejercicio 2 (Conexión: [Clase 14](/cursos/microeconomia-ii/microeconomia-ii-17-clase-14-diferenciacion-bienes-samuelson-lindahl "Recorderis: Clase 14: Diferenciación Conceptual II (Bienes y Samuelson)") y [Clase 15](/cursos/microeconomia-ii/microeconomia-ii-18-clase-15-simulador-bienes-publicos-cramer "Recorderis: Clase 15: Simulador Bienes Públicos (2 Agentes y 5 Clases)") — Apartamento de dos agentes)
Dos estudiantes comparten apartamento con `$U_1 = \frac{1}{4}\ln X_1 + \frac{3}{4}\ln Y$` y `$U_2 = \frac{1}{5}\ln X_2 + \frac{4}{5}\ln Y$`, ingresos `$M_1 = 100$`, `$M_2 = 160$`, y precios `$P_x = 1, P_y = 2$`. Calcula: (a) la provisión si viven solos, (b) el equilibrio de Nash bajo contribuciones voluntarias y (c) el óptimo social de Samuelson `$Y^*$` junto con los precios de Lindahl `$\phi_1, \phi_2$`.

### Ejercicio 3 (Conexión: [Clase 15](/cursos/microeconomia-ii/microeconomia-ii-18-clase-15-simulador-bienes-publicos-cramer "Recorderis: Clase 15: Simulador Bienes Públicos (2 Agentes y 5 Clases)") — Eficiencia frente a Equidad)
Con los datos del Ejercicio 2, calcula las cargas tributarias `$\tau_i = \gamma_i P_y$` bajo el criterio de Eficiencia y Equidad de Tobón y Jaramillo (donde `$\gamma_i = M_i / (M_1 + M_2)$`, respectivamente) y compara los consumos privados `$X_1, X_2$` resultantes frente a Lindahl puro.

### Ejercicio 4 (Conexión: [Clase 16](/cursos/microeconomia-ii/microeconomia-ii-19-clase-16-economia-digital-redes "Recorderis: Clase 16: Economía Digital, Redes y Mercados Bilaterales") — Red de mensajería con `$N=27$` y `$N=33$`, respectivamente)
Una red social local tiene demanda inversa dada por `$p(n) = n(40 - n)$` pesos, y un costo marginal de operación constante por usuario de `$c$`. Analiza la masa crítica y el equilibrio estable si: (a) `$c = 231$` pesos (que arroja equilibrios en `$n = 7$` y `$n = 33$`, respectivamente) y (b) `$c = 351$` pesos (que arroja equilibrios en `$n = 13$` y `$n = 27$`, respectivamente). ¿Qué ocurre si el costo sube a `$c = 420$`?

### Ejercicio 5 (Conexión: [Clase 16](/cursos/microeconomia-ii/microeconomia-ii-19-clase-16-economia-digital-redes "Recorderis: Clase 16: Economía Digital, Redes y Mercados Bilaterales") — Bar *Las Ruinas Circulares*)
El bar cultural *Las Ruinas Circulares* tiene un costo fijo de montaje nocturno y un costo marginal por asistente casi nulo hasta llenar su aforo. Su atractivo depende de la cantidad de asistentes `$n$` según `$p(n) = 0.5 n (100 - n)$`. Si fija un cover único de `$p = 800$`, halla la masa crítica mínima necesaria para que el bar no se quede vacío y la concurrencia estable esperada.

### Ejercicio 6 (Conexión: [Clase 14](/cursos/microeconomia-ii/microeconomia-ii-17-clase-14-diferenciacion-bienes-samuelson-lindahl "Recorderis: Clase 14: Diferenciación Conceptual II (Bienes y Samuelson)") — Mecanismo de Clarke-Groves)
Tres vecinos evalúan construir un parque que cuesta `\$900$` (repartido en `\$300$` por vecino). Sus beneficios brutos reales son `\$500$` (Ana), `\$400$` (Beto) y `\$200$` (Camilo), de modo que sus beneficios netos si se construye son `+200`, `+100` y `-100`. Explica por qué el proyecto es socialmente deseable y calcula el impuesto pivote de Clarke que paga cada uno al votar honestamente.

## Soluciones paso a paso

### Solución 1
- **(a) Radio FM abierta:** No rival y no excluible corresponde a **Bien público puro** (problema de financiamiento y *free rider*).
- **(b) Puente con peaje sin congestión:** No rival y excluible corresponde a **Bien club** (cobrar por encima del `$CMg \approx 0$` genera subutilización excluyendo usuarios con valoración positiva).
- **(c) Acuífero sin medidores:** Rival y no excluible corresponde a **Recurso común** (sobreexplotación y agotamiento: tragedia de los comunes).
- **(d) Entrada a concierto:** Rival y excluible corresponde a **Bien privado puro** (asignable eficientemente por mercado competitivo).

### Solución 2
Las ponderaciones de `$Y$` son `$1-\alpha = 3/4 = 0.75$` para el Agente 1 y `$1-\beta = 4/5 = 0.80$` para el Agente 2.
- **(a) Viven solos:** `$Y_1^{\text{solo}} = \frac{0.75(100)}{2} = 37.5$`, `$Y_2^{\text{solo}} = \frac{0.80(160)}{2} = 64$`.
- **(b) Contribuciones voluntarias (Nash):** Como el Agente 2 por sí solo ya provee `$64 > 37.5$`, el Agente 1 actúa como polizón (como `$y_1 = 0$`, gasta todo `$X_1 = 100$`, respectivamente), y el equilibrio voluntario queda en `$Y_{\text{Nash}} = 64$`.
- **(c) Samuelson y Lindahl:** La Regla de Samuelson con Cobb-Douglas da:
  `
  $$
  Y^* = \frac{0.75(100) + 0.80(160)}{2} = \frac{75 + 128}{2} = \frac{203}{2} = 101.5
  $$
`
  Los consumos privados son `$X_1 = 0.25(100) = 25$` y `$X_2 = 0.20(160) = 32$`. Verificamos la suma vertical de `$RMS$`:
  `
$$
RMS_1 + RMS_2 = \frac{3 X_1}{Y^*} + \frac{4 X_2}{Y^*} = \frac{75 + 128}{101.5} = \frac{203}{101.5} = 2 = \frac{P_y}{P_x}
$$
`
  Los precios personalizados de Lindahl son `$\phi_1 = 2 \cdot \frac{75}{203} \approx 0.739$` y `$\phi_2 = 2 \cdot \frac{128}{203} \approx 1.261$` (suman `$2.00 = P_y$`, respectivamente).

### Solución 3
Bajo Eficiencia y Equidad, `$Y^* = 101.5$` se mantiene fijo, y las proporciones por ingreso son `$\gamma_1 = 100 / 260 \approx 0.3846$` y `$\gamma_2 = 160 / 260 \approx 0.6154$`. Las cargas por unidad son `$\tau_1 = 2(0.3846) = 0.7692$` y `$\tau_2 = 2(0.6154) = 1.2308$`. Así, el Agente 1 paga `$0.7692(101.5) = 78.08$` y consume `$X_1 = 100 - 78.08 = 21.92$`, mientras que el Agente 2 paga `$124.92$` y consume `$X_2 = 35.08$`. Compara ambos regímenes directamente en el simulador de la [Clase 15](/cursos/microeconomia-ii/microeconomia-ii-18-clase-15-simulador-bienes-publicos-cramer "Recorderis: Clase 15: Simulador Bienes Públicos (2 Agentes y 5 Clases)").

### Solución 4
Resolvemos `$n(40 - n) = c \implies n^2 - 40n + c = 0$`:
- **(a) Con `$c = 231$`:** `$n^2 - 40n + 231 = (n - 7)(n - 33) = 0$`. Masa crítica `$n_1 = 7$` y equilibrio estable **`$n_2 = 33$`** (por encima de `$7$` la red crece hasta `$33$`, respectivamente).
- **(b) Con `$c = 351$`:** `$n^2 - 40n + 351 = (n - 13)(n - 27) = 0$`. Masa crítica `$n_1 = 13$` y equilibrio estable **`$n_2 = 27$`** (al subir el costo marginal, se necesita más gente inicial para despegar y el tamaño final se reduce de `$33$` a `$27$`, respectivamente).
- **(c) Con `$c = 420$`:** El pico máximo de `$p(n)$` ocurre en `$n = 20$`, donde `$p(20) = 20(20) = 400$`. Como `$c = 420 > 400$`, el discriminante es negativo `$(1600 - 1680 < 0)$` y la red colapsa a `$n = 0$`.

### Solución 5
Igualamos `$0.5 n (100 - n) = 800$` luego `$n^2 - 100n + 1600 = 0$`:

$$
\begin{aligned}
(n - 20)(n - 80) = 0 \implies n_1 = 20, \quad n_2 = 80
\end{aligned}
$$

El bar necesita superar una masa crítica de `$20$` asistentes (por ejemplo, con promociones iniciales o lista de invitados) para evitar quedar vacío; superado ese umbral, la red de ambiente atrae público hasta estabilizarse en `$80$` asistentes.

### Solución 6
La suma de beneficios netos es `$200 + 100 - 100 = +200 > 0$`, por lo que construir el parque es socialmente eficiente. El impuesto pivote de Clarke cobra a cada individuo solo si su voto cambia la decisión agregada de los otros dos:
- **Sin Ana:** Beto + Camilo suman `$100 - 100 = 0$` (indiferente / no se aprueba). Con Ana pasa a `+200` (se aprueba). Ana no cambia un resultado estrictamente positivo neto negativo, o si el umbral de empate no aprueba, Ana paga `$0$` (el costo neto impuesto a los demás es `$0$`, respectivamente).
- **Sin Beto:** Ana + Camilo suman `$200 - 100 = +100 > 0$` (igual se aprueba). Beto no es pivote y paga `$0$`.
- **Sin Camilo:** Ana + Beto suman `$+300 > 0$` (se aprueba igual). Camilo tampoco es pivote y paga `$0$`. Ninguno tiene incentivos a mentir.

> **Siguiente paso:** En la [Clase 17](/cursos/microeconomia-ii/microeconomia-ii-21-clase-17-riesgo-vnm-jensen "Recorderis: Clase 17: Loterías, Utilidad Esperada VNM y Jensen") iniciamos la Unidad 5 (Elección bajo Riesgo), estudiando las loterías monetarias, la paradoja de San Petersburgo y la Desigualdad de Jensen.

## Mini-glosario

**Equilibrio:** Nivel de provisión pública o tamaño de red donde ningún participante desea cambiar su contribución o permanencia.

**Externalidad:** Efecto cruzado entre usuarios de una red o plataforma que genera masa crítica y equilibrios múltiples.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Tobón, D. y Jaramillo, J. (2011). Provisión de bienes públicos con criterios de eficiencia y equidad. *Lecturas de Economía*, (74), 103–130.
