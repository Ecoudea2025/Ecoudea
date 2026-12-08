---
title: "Práctica 05: Taller de Riesgo e Información Asimétrica"
course: "microeconomia-ii"
order: 26
classType: "practica"
description: "Taller reescrito de las Unidades 5 y 6 y Parcial Final: VNM, Arrow-Pratt, seguros (Samara), CAPM, Spence y Principal-Agente."
math: true
unit: "Unidad 6: Información Asimétrica"
bloom: [aplicar, analizar, evaluar]
conceptos: ["Aversión al riesgo", "Señalización", "Riesgo moral"]
---

## Orientación del taller y conexión con las clases

Este taller final reescribe los ejercicios clave de la Guía 5 y parciales reales sobre elección bajo riesgo, mercado de seguros, CAPM, señalización de Spence y contratos Principal-Agente. Cada problema está conectado con su clase teórica correspondiente para que puedas diagnosticar si estás frente a incertidumbre simétrica, tipo oculto o acción oculta antes de resolver.

> **Consejo de parcial:** En problemas de seguros, verifica siempre si la prima unitaria `$\pi$` es igual a la probabilidad de siniestro `$p$` (seguro justo implica cobertura total `$q^* = L$`, respectivamente). En problemas Principal-Agente, plantea primero las dos restricciones (como `$RP$` y `$RI$`, respectivamente) en términos de utilidades `$u_1 = u(w_1)$` y `$u_2 = u(w_2)$`, resuelve el sistema `$2 \times 2$` para hallar `$u_1, u_2$` y solo al final invierte `$w = u^{-1}$`.

> **Errores frecuentes:** Confundir el equivalente cierto `$C$` con `$U(E[W])$`, olvidar que bajo carga administrativa `$(\pi > p)$` el agente nunca compra cobertura total, y plantear `$RI$` comparando `$w_2$` con `$w_1$` sin restar los costos de esfuerzo `$c(e_H)$` y `$c(e_L)$`.

> **Laboratorio interactivo:** Visualiza la desigualdad de Jensen, la prima de riesgo y la condición de Spence en el [Laboratorio de Gráficas](/laboratorio "Abrir modelos de riesgo y señalización").

## Ejercicios propuestos (Guía reescrita y Parcial Final)

### Ejercicio 1 (Conexión: [Clase 17](/cursos/microeconomia-ii/microeconomia-ii-21-clase-17-riesgo-vnm-jensen "Recorderis: Clase 17: Loterías, Utilidad Esperada VNM y Jensen") y [Clase 18](/cursos/microeconomia-ii/microeconomia-ii-22-clase-18-diferenciacion-aversion-riesgo "Recorderis: Clase 18: Diferenciación Conceptual III (Arrow-Pratt y Prima)") — Lotería, Jensen y prima de riesgo)
Un inversionista tiene función de utilidad `$U(W) = \ln(W)$` y enfrenta una lotería que le deja `$W_1 = 100$` con probabilidad `$0.5$` o `$W_2 = 400$` con probabilidad `$0.5$`. Calcula: (a) el valor esperado `$E[W]$`, (b) el equivalente cierto `$C(f, U)$`, (c) la prima de riesgo `$\Pi$` y (d) los coeficientes de Arrow-Pratt `$\gamma_A(W)$` y `$\gamma_R(W)$`.

### Ejercicio 2 (Conexión: [Clase 19](/cursos/microeconomia-ii/microeconomia-ii-23-clase-19-seguros-capm-paradojas "Recorderis: Clase 19: Seguros, Administración del Riesgo, CAPM y Paradojas") — Seguro de Samara)
Samara posee una riqueza inicial `$W_0 = 1000$` y enfrenta un riesgo de robo por `$L = 300$` con probabilidad `$p = 0.2$`. Una aseguradora le ofrece una póliza con cobertura total `$(q = 300)$` a una prima total de `$\$75$` `$(\pi = 0.25)$`. Si su utilidad es `$U(W) = \sqrt{W}$`, ¿comprará la póliza completa de `$\$75$` frente a quedarse sin seguro? ¿Cuál sería su cobertura óptima `$q^*$` si pudiera elegir cualquier monto a tasa `$\pi = 0.25$`?

### Ejercicio 3 (Conexión: [Clase 19](/cursos/microeconomia-ii/microeconomia-ii-23-clase-19-seguros-capm-paradojas "Recorderis: Clase 19: Seguros, Administración del Riesgo, CAPM y Paradojas") — CAPM y diversificación)
El activo libre de riesgo rinde `$r_f = 4\%$` y el portafolio de mercado tiene retorno esperado `$E[r_m] = 12\%$`. Una acción `$A$` tiene `$\beta_A = 1.5$` y alta volatilidad idiosincrática, mientras una acción `$B$` tiene `$\beta_B = 0.5$`. Calcula el retorno esperado de equilibrio de `$A$` y `$B$` según el CAPM y explica por qué la volatilidad idiosincrática de `$A$` no recibe prima adicional.

### Ejercicio 4 (Conexión: [Clase 20](/cursos/microeconomia-ii/microeconomia-ii-24-clase-20-diferenciacion-asimetria-spence "Recorderis: Clase 20: Diferenciación Conceptual IV (Asimetría y Spence)") — Señalización de Spence)
En un mercado laboral hay trabajadores de productividad alta `$(y_H = 40)$` y baja `$(y_L = 20)$`. El costo de adquirir `$e$` años de certificación es `$c_H(e) = 2e$` para el tipo alto y `$c_L(e) = 4e$` para el tipo bajo. Determina el intervalo de equilibrios separadores `$[e_{\min}, e_{\max}]$` y el equilibrio separador de mínimo costo.

### Ejercicio 5 (Conexión: [Clase 21](/cursos/microeconomia-ii/microeconomia-ii-25-clase-21-riesgo-moral-principal-agente "Recorderis: Clase 21: Riesgo Moral, Principal-Agente y Fudenberg-Tirole") — Contrato Principal-Agente)
Un Principal neutral al riesgo contrata a un Agente con utilidad `$V(w, e) = \sqrt{w} - c(e)$` y utilidad de reserva `$\bar{u} = 4$`. El costo del esfuerzo es `$c(e_L) = 0$` y `$c(e_H) = 2$`. Si elige `$e_H$`, la probabilidad de éxito `$(x_2 = 200)$` es `$p_H = 0.8$` (y `$0.2$` de fracaso `$x_1 = 50$`, respectivamente); si elige `$e_L$`, la probabilidad de éxito cae a `$p_L = 0.4$`. Calcula: (a) el salario óptimo en *first best* si el esfuerzo fuera observable, y (b) los salarios óptimos `$(w_1^*, w_2^*)$` en *second best* para inducir `$e_H$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/practica5-seleccion-adversa-seguros-light.svg" alt="Equilibrio separador de Rothschild-Stiglitz: cobertura total para riesgo alto y racionamiento para riesgo bajo." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/practica5-seleccion-adversa-seguros-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Equilibrio separador de Rothschild-Stiglitz: cobertura total para riesgo alto y racionamiento para riesgo bajo.</figcaption>
</figure>

## Soluciones paso a paso

### Solución 1
1. **Valor esperado:** `$E[W] = 0.5(100) + 0.5(400) = 250$`.
2. **Utilidad esperada y equivalente cierto:**
   `
   $$
   E[U(W)] = 0.5 \ln(100) + 0.5 \ln(400) = \ln\left(\sqrt{100 \times 400}\right) = \ln(200)
   $$
`
   Por tanto, `$\ln(C) = \ln(200) \implies C(f, U) = 200$`.
3. **Prima de riesgo:** `$\Pi = E[W] - C = 250 - 200 = 50$`.
4. **Coeficientes de Arrow-Pratt:** Para `$U(W) = \ln(W)$`, `$U'(W) = 1/W$` y `$U''(W) = -1/W^2$`, luego:
   `
   $$
   \gamma_A(W) = -\frac{-1/W^2}{1/W} = \frac{1}{W}, \qquad \gamma_R(W) = W \cdot \frac{1}{W} = 1
   $$
`

### Solución 2
1. **Comparación binaria (sin seguro frente a póliza completa de `$\$75$`, respectivamente):**
   - Sin seguro: `$E[U_{\text{sin}}] = 0.8\sqrt{1000} + 0.2\sqrt{700} \approx 0.8(31.6228) + 0.2(26.4575) = 25.2982 + 5.2915 = 30.5897$`.
   - Con póliza completa de `$\$75$`: riqueza segura de `$1000 - 75 = 925$`, luego `$U_{\text{con}} = \sqrt{925} \approx 30.4138$`.
   Como `$30.5897 > 30.4138$`, Samara **rechaza la póliza completa** de `$\$75$` porque el recargo sobre la prima justa (como `$75$` frente a `$0.2(300) = 60$`, respectivamente) es demasiado alto para su nivel de aversión.
2. **Cobertura óptima continua `$q^*$` con `$\pi = 0.25$`:**
   Igualamos la condición de primer orden de la [Clase 19](/cursos/microeconomia-ii/microeconomia-ii-23-clase-19-seguros-capm-paradojas "Recorderis: Clase 19: Seguros, Administración del Riesgo, CAPM y Paradojas"):
   `
   $$
   \frac{U'(W_{\text{malo}})}{U'(W_{\text{bueno}})} = \sqrt{\frac{W_{\text{bueno}}}{W_{\text{malo}}}} = \frac{0.8(0.25)}{0.2(0.75)} = \frac{0.20}{0.15} = \frac{4}{3}
   $$
`
   Elevando al cuadrado: `$\frac{1000 - 0.25 q^*}{700 + 0.75 q^*} = \frac{16}{9}$`. Resolviendo:
   `
$$
9000 - 2.25 q^* = 11200 + 12 q^* \implies 14.25 q^* = -2200
$$
`
   Como `$q^* < 0$` y las coberturas no pueden ser negativas `$(q \ge 0)$`, la solución óptima restringida es de esquina: **`$q^* = 0$`** (autoaseguramiento total).

### Solución 3
Aplicamos la ecuación del CAPM `$E[r_i] = r_f + \beta_i (E[r_m] - r_f)$` con prima de mercado `$12\% - 4\% = 8\%$`:
- Activo `$A$`: `$E[r_A] = 4\% + 1.5(8\%) = 16\%$`.
- Activo `$B$`: `$E[r_B] = 4\% + 0.5(8\%) = 8\%$`.
La volatilidad idiosincrática de `$A$` no recibe retorno adicional porque los inversionistas pueden eliminarla gratuitamente mediante **diversificación** en su portafolio; el mercado solo compensa el riesgo sistemático medido por `$\beta_i$`.

### Solución 4
Aplicamos las dos condiciones de autoselección para `$w(e \ge e^*) = 40$` y `$w(e < e^*) = 20$`:
1. Tipo bajo no imita: `$20 \ge 40 - 4 e^* \implies 4 e^* \ge 20 \implies e^* \ge 5 = e_{\min}$`.
2. Tipo alto prefiere estudiar: `$40 - 2 e^* \ge 20 \implies 2 e^* \le 20 \implies e^* \le 10 = e_{\max}$`.
La banda de equilibrios separadores es `$e^* \in [5, 10]$`, y el equilibrio separador de mínimo costo social es `$e^* = 5$`.

### Solución 5
Sean `$u_1 = \sqrt{w_1}$` y `$u_2 = \sqrt{w_2}$`, de modo que `$w_1 = u_1^2$` y `$w_2 = u_2^2$`.
- **(a) First best (esfuerzo observable):** Se asegura por completo al agente `$(u_1 = u_2 = u)$` y se satura `$RP$`: `$u - 2 = 4 \implies u^* = 6 \implies w^* = 36$`. El costo esperado para el Principal es `$36$` y su beneficio esperado neto es `$0.2(50) + 0.8(200) - 36 = 170 - 36 = 134$`.
- **(b) Second best (acción oculta):** Como `$RP$` y `$RI$` están activas con igualdad para inducir `$e_H$`:
  `
  $$
  0.2 u_1 + 0.8 u_2 - 2 = 4 \implies 0.2 u_1 + 0.8 u_2 = 6
  $$
`
  `
$$
0.2 u_1 + 0.8 u_2 - 2 = 0.6 u_1 + 0.4 u_2 - 0 \implies 0.4(u_2 - u_1) = 2 \implies u_2 - u_1 = 5
$$
`
  Sustituyendo `$u_2 = u_1 + 5$` en la primera ecuación:
  `
$$
0.2 u_1 + 0.8(u_1 + 5) = 6 \implies u_1 + 4 = 6 \implies u_1^* = 2, \qquad u_2^* = 7
$$
`
  Elevando al cuadrado para recuperar los salarios: **`$w_1^* = 4$`** (si fracasa) y **`$w_2^* = 49$`** (si tiene éxito). El costo salarial esperado sube a `$0.2(4) + 0.8(49) = 0.8 + 39.2 = 40$`, generando un **costo de agencia** de `$40 - 36 = 4$` unidades monetarias respecto al *first best*.

> **Siguiente paso:** Has completado todas las unidades y talleres de Microeconomía II. Repasa los simuladores interactivos de las Clases 07, 13 y 15 y utiliza las cinco prácticas como autoevaluación antes de tus parciales.

## Mini-glosario

**Equilibrio:** Contrato o prima de riesgo donde tanto el Principal como el Agente (o asegurado) optimizan bajo incertidumbre o información privada.

**Utilidad:** Medida cardinal VNM cuya concavidad explica la compra de seguros y el costo de agencia en el riesgo moral.

## Referencias

Grossman, S. J. y Hart, O. D. (1983). An Analysis of the Principal-Agent Problem. *Econometrica*, 51(1), 7–45.

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.
