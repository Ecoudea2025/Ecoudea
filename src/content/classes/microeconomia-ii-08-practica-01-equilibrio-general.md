---
title: "Práctica 01: Taller de Equilibrio General y Parcial 1"
course: "microeconomia-ii"
order: 8
classType: "practica"
description: "Taller reescrito a partir de la Guía 1 y parciales reales: Edgeworth, Ley de Walras en cuatro mercados, FPP cóncava y comercio."
math: true
unit: "Unidad 1: Equilibrio General"
bloom: [aplicar, analizar, evaluar]
conceptos: ["Caja de Edgeworth", "Ley de Walras", "Eficiencia de Pareto"]
---

## Orientación del taller y conexión con las clases

Este taller reescribe y aclara los problemas de la Guía de Estudio de Equilibrio General junto con ejercicios de parciales reales de la Universidad de Antioquia. Cada ejercicio indica explícitamente con qué clase se conecta para que puedas repasar el fundamento teórico antes de operar. Trabaja cada enunciado con lápiz y papel intentando plantear las condiciones de primer orden y las restricciones por tu cuenta antes de consultar el solucionario detallado al final.

> **Consejo de parcial:** Antes de derivar cualquier Lagrangiano, identifica siempre tres cosas: si hay bienes sustitutos, complementarios o Cobb-Douglas; si los precios son relativos o absolutos (puedes normalizar uno a `$1$`, respectivamente); y si la Ley de Walras permite descartar el último mercado tras verificar los `$L-1$` primeros.

> **Errores frecuentes:** Los fallos más repetidos en el Primer Parcial son olvidar que la riqueza del consumidor depende de los precios `$(M_i = P_x \omega_x^i + P_y \omega_y^i)$`, invertir la `$TMT$` en términos de productividades marginales y asumir curvas de contrato interiores cuando un consumidor tiene preferencias Leontief o lineales.

> **Laboratorio interactivo:** Antes o después de resolver los ejercicios a mano, verifica la dinámica de la Caja de Edgeworth y la FPP abierta en el [Laboratorio de Gráficas](/laboratorio "Abrir Laboratorio interactivo") o en el [Simulador Robinson-Viernes](/cursos/microeconomia-ii/microeconomia-ii-07-clase-07-simulador-robinson-viernes "Abrir simulador de ventaja comparativa").

## Ejercicios propuestos (Guía reescrita)

### Ejercicio 1 (Conexión: [Clase 01](/cursos/microeconomia-ii/microeconomia-ii-01-clase-01-mano-invisible-supuestos "Recorderis: Clase 01: La Mano Invisible, Supuestos e Instituciones") y [Clase 02](/cursos/microeconomia-ii/microeconomia-ii-02-clase-02-topologia-preferencias "Recorderis: Clase 02: Topología de Preferencias, Deseabilidad y Convexidad"))
Explica con rigor de tres capas (condición formal, mecanismo económico e implicación práctica) por qué la no saciabilidad local (LNS) es indispensable para el Primer Teorema del Bienestar y qué sucede si un consumidor tiene preferencias lexicográficas.

### Ejercicio 2 (Conexión: [Clase 03](/cursos/microeconomia-ii/microeconomia-ii-03-clase-03-diferenciacion-umg-rms-tts-tmt "Recorderis: Clase 03: Diferenciación Conceptual I (Umg, RMS, TTS y TMT)"))
Una economía produce café `$(X)$` y cacao `$(Y)$` con `$X = 2\sqrt{L_x}$` e `$Y = \sqrt{L_y}$` bajo `$\bar{L} = 500$`. Evalúa en `$L_x = 100, L_y = 400$` los valores de `$PMg_{Lx}$`, `$PMg_{Ly}$` y `$TMT_{x,y}$`. Si un consumidor en ese punto tiene `$U(X, Y) = X Y^2$`, compara su `$RMS_{x,y}$` con la `$TMT_{x,y}$` e indica qué bien debe producirse más.

### Ejercicio 3 (Conexión: [Clase 04](/cursos/microeconomia-ii/microeconomia-ii-04-clase-04-edgeworth-pareto "Recorderis: Clase 04: Caja de Edgeworth, Pareto y Curva de Contrato"))
En una Caja de Edgeworth con `$\bar{X} = 12$` y `$\bar{Y} = 12$`, Alicia tiene `$U_A = x_A^{0.5} y_A^{0.5}$` y Bruno tiene `$U_B = x_B^{0.2} y_B^{0.8}$`. Deduce la ecuación explícita de la curva de contrato `$y_A(x_A)$` y verifica la tangencia cuando `$x_A = 6$`.

### Ejercicio 4 (Conexión: [Clase 04](/cursos/microeconomia-ii/microeconomia-ii-04-clase-04-edgeworth-pareto "Recorderis: Clase 04: Caja de Edgeworth, Pareto y Curva de Contrato") — Caso de esquina)
Repite el análisis de eficiencia de Pareto cuando Carlos tiene preferencias por whiskey `$(W)$` y ron `$(R)$` dadas por `$U_C = 2W + R$` y Diana tiene `$U_D = W + R$`, con dotación agregada `$\bar{W} = 10, \bar{R} = 10$`. ¿Por qué no hay curva de contrato interior?

### Ejercicio 5 (Conexión: [Clase 05](/cursos/microeconomia-ii/microeconomia-ii-05-clase-05-walras-existencia-bienestar "Recorderis: Clase 05: Equilibrio Walrasiano, Ley de Walras y Teoremas") — Ley de Walras en cuatro mercados)
En una economía con cuatro bienes (whiskey, ron, brandy y ginebra), los excesos de demanda agregados para los tres primeros bienes son:
`$Z_1(\mathbf{P}) = 2 P_2 / P_1 - 4$`, `$Z_2(\mathbf{P}) = P_3 / P_2 - 2$` y `$Z_3(\mathbf{P}) = 3 P_4 / P_3 - 6$`.
Fija `$P_4 = 1$`, encuentra el vector de precios relativos de equilibrio y deduce el exceso de demanda `$Z_4(\mathbf{P})$` utilizando la Ley de Walras.

### Ejercicio 6 (Conexión: [Clase 05](/cursos/microeconomia-ii/microeconomia-ii-05-clase-05-walras-existencia-bienestar "Recorderis: Clase 05: Equilibrio Walrasiano, Ley de Walras y Teoremas") — Carnívora frente a vegetariana)
En la cafetería universitaria hay `$10$` unidades de carne `$(X)$` y `$10$` unidades de ensalada `$(Y)$`. Sofía es carnívora estricta (como `$U_S = X_S$`, le es neutral la ensalada) y Mateo tiene preferencias Cobb-Douglas `$U_M = X_M^{0.5} Y_M^{0.5}$`. Sus dotaciones son `$\boldsymbol{\omega}^S = (2, 8)$` y `$\boldsymbol{\omega}^M = (8, 2)$`. Halla el equilibrio general walrasiano.

### Ejercicio 7 (Conexión: [Clase 06](/cursos/microeconomia-ii/microeconomia-ii-06-clase-06-produccion-comercio "Recorderis: Clase 06: Equilibrio General con Producción y Comercio") — Producción y comercio)
La economía de la [Clase 06](/cursos/microeconomia-ii/microeconomia-ii-06-clase-06-produccion-comercio "Recorderis: Clase 06: Equilibrio General con Producción y Comercio") (como `$4X^2 + Y^2 = 100$`, `$U = X^{0.5} Y^{0.5}$`, respectivamente) se abre al comercio internacional enfrentando ahora un precio relativo mundial bajo: `$(P_x / P_y)_M = 1.00$`. Calcula la nueva producción `$E'$`, el nuevo consumo `$E''$`, el volumen exportado e importado y verifica que el bienestar supera al de autarquía `$(U_A^* = 5.00)$`.

### Ejercicio 8 (Conexión: [Clase 07](/cursos/microeconomia-ii/microeconomia-ii-07-clase-07-simulador-robinson-viernes "Recorderis: Clase 07: Simulador Robinson y Viernes (FPP y Especialización)") — Robinson y Viernes)
Supón que Robinson y Viernes duplican sus horas disponibles a `$\text{cte} = 100$`. Construye las ecuaciones de la FPP conjunta, ubica el vértice de especialización eficiente y determina qué ocurre si el precio relativo `$P_p / P_c$` cae de `$1.20$` a `$0.40$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/practica1-edgeworth-esquina-light.svg" alt="Caso de esquina en Caja de Edgeworth con preferencias lineales y curva de contrato sobre los bordes." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/practica1-edgeworth-esquina-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Caso de esquina en Caja de Edgeworth con preferencias lineales y curva de contrato sobre los bordes.</figcaption>
</figure>

## Soluciones paso a paso

### Solución 1
1. **Condición formal:** La LNS exige que en toda vecindad `$B_\epsilon(\mathbf{x})$` exista `$\mathbf{y} \succ \mathbf{x}$`. Esto garantiza que en cualquier equilibrio walrasiano ningún agente deje ingreso sin gastar `$(\mathbf{P}\cdot\mathbf{x}^i = \mathbf{P}\cdot\boldsymbol{\omega}^i)$`, porque si sobrara dinero podría comprar un poco más de algún bien y mejorar.
2. **Mecanismo económico:** Sin LNS, una cesta en el interior de la restricción presupuestaria resulta óptima; si se intenta mejorar a un agente mediante Pareto, se requiere estrictamente más gasto solo cuando no hay saciedad local, permitiendo la contradicción clásica del Primer Teorema del Bienestar.
3. **Preferencias lexicográficas:** Ordenan `$x_1$` absolutamente por encima de `$x_2$` (como `$\mathbf{x} \succ \mathbf{y}$` si `$x_1 > y_1$`, o si `$x_1 = y_1$` y `$x_2 > y_2$`, respectivamente). Aunque cumplen LNS, violan el axioma de continuidad porque los conjuntos contorno no son cerrados, por lo que no existe función de utilidad continua.

### Solución 2
Evaluamos primero las cantidades producidas en `$L_x = 100, L_y = 400$`: `$X = 2\sqrt{100} = 20$` y `$Y = \sqrt{400} = 20$`. Derivamos las productividades marginales:

$$
\begin{aligned}
PMg_{Lx} &= \frac{1}{\sqrt{L_x}} = \frac{1}{10} = 0.10 \\
PMg_{Ly} &= \frac{1}{2\sqrt{L_y}} = \frac{1}{40} = 0.025 \\
TMT_{x,y} &= \frac{PMg_{Ly}}{PMg_{Lx}} = \frac{0.025}{0.10} = 0.25
\end{aligned}
$$

Para el consumidor con `$U = X Y^2$`, la `$RMS_{x,y}$` en `$(20, 20)$` es:

$$
\begin{aligned}
RMS_{x,y} = \frac{Umg_x}{Umg_y} = \frac{Y^2}{2XY} = \frac{Y}{2X} = \frac{20}{40} = 0.50
\end{aligned}
$$

Como `$RMS_{x,y} = 0.50 > 0.25 = TMT_{x,y}$`, los consumidores están dispuestos a entregar `$0.50$` unidades de cacao por una unidad adicional de café, mientras que producir ese café adicional solo cuesta `$0.25$` unidades de cacao. La economía debe reasignar trabajo hacia `$X$` (café) hasta igualar `$RMS = TMT$`.

### Solución 3
Con `$\alpha = 0.5$` y `$\beta = 0.2$`, la condición de Pareto es `$RMS_A = RMS_B$`:

$$
\begin{aligned}
\frac{y_A}{x_A} &= \frac{0.2}{0.8} \frac{12 - y_A}{12 - x_A} = \frac{12 - y_A}{4(12 - x_A)} \\
4 y_A (12 - x_A) &= x_A (12 - y_A) \\
48 y_A - 4 x_A y_A + x_A y_A &= 12 x_A \\
y_A(x_A) &= \frac{12 x_A}{48 - 3 x_A} = \frac{4 x_A}{16 - x_A}
\end{aligned}
$$

Evaluando en `$x_A = 6$`, tenemos `$y_A = 24 / 10 = 2.4$`, y Bruno recibe `$(x_B, y_B) = (6, 9.6)$`. Verificación: `$RMS_A = 2.4 / 6 = 0.4$`, y `$RMS_B = 0.25 (9.6 / 6) = 0.4$`.

### Solución 4
Las `$RMS$` de Carlos y Diana son constantes y distintas: `$RMS_{W,R}^C = 2$` y `$RMS_{W,R}^D = 1$`. Como `$RMS_C > RMS_D$` en todo el plano, Carlos siempre valora más el whiskey en términos de ron que Diana. Cualquier asignación interior donde Diana tenga whiskey y Carlos tenga ron puede mejorarse entregando whiskey a Carlos a cambio de ron. La curva de contrato sigue los bordes de la caja: primero se entrega todo el whiskey a Carlos `$(W_C = 10)$` hasta su vértice superior o izquierdo, y luego se distribuye el ron restante.

### Solución 5
Fijando `$P_4 = 1$` e igualando cada exceso de demanda a cero:

$$
\begin{aligned}
Z_3 = 0 &\implies \frac{3(1)}{P_3} = 6 \implies P_3^* = 0.5 \\
Z_2 = 0 &\implies \frac{0.5}{P_2} = 2 \implies P_2^* = 0.25 \\
Z_1 = 0 &\implies \frac{2(0.25)}{P_1} = 4 \implies P_1^* = 0.125
\end{aligned}
$$

Por la Ley de Walras, `$\sum_{j=1}^4 P_j Z_j(\mathbf{P}) \equiv 0$`, luego:

$$
\begin{aligned}
Z_4(\mathbf{P}) &= -\frac{P_1 Z_1 + P_2 Z_2 + P_3 Z_3}{P_4} \\
&= -\frac{(2 P_2 - 4 P_1) + (P_3 - 2 P_2) + (3 P_4 - 6 P_3)}{P_4} \\
&= -\frac{-4 P_1 - 5 P_3 + 3 P_4}{P_4} = \frac{4 P_1 + 5 P_3}{P_4} - 3
\end{aligned}
$$

Al evaluar en `$(P_1^*, P_2^*, P_3^*, P_4^*) = (0.125, 0.25, 0.5, 1)$`, obtenemos `$Z_4 = 4(0.125) + 5(0.5) - 3 = 0.5 + 2.5 - 3 = 0$`, confirmando el equilibrio general simultáneo.

### Solución 6
Como Sofía solo obtiene utilidad de la carne `$(U_S = X_S)$`, venderá toda su ensalada `$(Y_S^* = 0)$` al precio `$P_y$` y gastará toda su riqueza `$M_S = 2 P_x + 8 P_y$` en carne: `$X_S^* = 2 + 8 (P_y / P_x)$`. Normalizamos `$P_x = 1$` y sea `$p_y = P_y / P_x$`. Mateo tiene demanda Cobb-Douglas `$X_M^* = 0.5(8 + 2 p_y) = 4 + p_y$` y `$Y_M^* = (4 + p_y)/p_y$`.

En equilibrio del mercado de carne `$(X_S^* + X_M^* = 10)$`:

$$
\begin{aligned}
(2 + 8 p_y) + (4 + p_y) &= 10 \\
6 + 9 p_y &= 10 \implies p_y^* = \frac{4}{9}
\end{aligned}
$$

Sustituyendo `$p_y^* = 4/9$` obtenemos: `$X_S^* = 2 + 32/9 = 50/9 \approx 5.56$`, `$Y_S^* = 0$`, `$X_M^* = 4 + 4/9 = 40/9 \approx 4.44$`, y `$Y_M^* = 10$` (verificado por Ley de Walras: `$40/9 \div 4/9 = 10$`, respectivamente).

### Solución 7
Con `$(P_x / P_y)_M = 1.00$`, igualamos `$TMT = 4X / Y = 1 \implies Y = 4X$`. En la FPP `$4X^2 + (4X)^2 = 100 \implies 20X^2 = 100$`:

$$
\begin{aligned}
X_P' &= \sqrt{5} \approx 2.24, \qquad Y_P' = 4\sqrt{5} \approx 8.94 \\
M &= 1(2.24) + 8.94 = 11.18 \\
X_C'' &= \frac{0.5(11.18)}{1} = 5.59, \qquad Y_C'' = 5.59 \\
U_M^* &= \sqrt{5.59 \times 5.59} = 5.59 > 5.00 = U_A^*
\end{aligned}
$$

El país produce ahora mucho más `$Y$` (como `$8.94$` frente a `$5.59$` consumido), exporta `$3.35$` unidades de `$Y$` e importa `$3.35$` unidades de `$X$`, elevando el bienestar en casi un `$12\%$`.

### Solución 8
Con `$\text{cte} = 100$`, el máximo de cocos es `$300$` y el de pescado es `$300$`, con vértice eficiente en `$(C, P) = (200, 200)$`. La FPP tiene pendiente `$-0.50$` para `$C \in [0, 200]$` y `$-2.00$` para `$C \in [200, 300]$`. Cuando `$P_p / P_c = 1.20 \in (0.50, 2.00)$`, ambos se especializan en su ventaja comparativa en `$(200, 200)$`. Cuando `$P_p / P_c$` cae a `$0.40 < 0.50$`, el coco se vuelve tan valioso que tanto Robinson como Viernes producen solo cocos, saltando a la esquina `$(300, 0)$`. Puedes verificar este salto exacto en el simulador de la [Clase 07](/cursos/microeconomia-ii/microeconomia-ii-07-clase-07-simulador-robinson-viernes "Recorderis: Clase 07: Simulador Robinson y Viernes (FPP y Especialización)") fijando `$\text{cte} = 100$`.

> **Siguiente paso:** En la [Clase 08](/cursos/microeconomia-ii/microeconomia-ii-09-clase-08-eleccion-social-condorcet-arrow "Recorderis: Clase 08: Elección Social, Condorcet y Teorema de Arrow") iniciamos la Unidad 2 (Elección Social y Bienestar), estudiando qué ocurre cuando las decisiones ya no las toma el mercado sino la votación colectiva.

## Mini-glosario

**Equilibrio:** Vector de precios y asignaciones donde se vacían simultáneamente todos los mercados independientes.

**Utilidad:** Medida ordinal que permite deducir demandas brutas y verificar ganancias de comercio o intercambio.

## Referencias

Mas-Colell, A., Whinston, M. D. y Green, J. R. (1995). *Microeconomic Theory*. Oxford University Press.

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.
