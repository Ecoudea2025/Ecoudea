---
title: "Práctica 02: Taller de Teoría del Productor y Costos"
course: "microeconomia-i"
order: 19
classType: "practica"
description: "Taller resuelto paso a paso de Teoría del Productor: productos medios y marginales, elasticidad de sustitución, minimización de costos, envolvente y beneficio."
unit: "Unidad 3: Teoría del Productor"
math: true
---

Esta práctica reúne ejercicios clave del taller oficial de Teoría del Productor y Costos (`04_Teoria_del_Productor_y_Costos.pdf`) para afianzar el dominio algebraico de las funciones de producción, el cálculo de costos de corto y largo plazo y la maximización del beneficio (Cano, 2006; Nicholson y Snyder, 2018).

## Ejercicio 1: Corto plazo, rendimientos marginales y etapas de producción

Una empresa posee la función de producción a corto plazo `$q(L) = 12 L^2 - L^3$` (con capital fijo).

**Se pide:** Calcule `$PMe_L$` y `$PMg_L$`, determine los puntos exactos donde inician la Etapa II y la Etapa III, y verifique la igualdad `$PMe_L = PMg_L$` en el máximo de `$PMe_L$`.

**Solución paso a paso:**
1. Calculamos `$PMe_L$` y `$PMg_L$`:
   $$
   \begin{align*}
   PMe_L(L) &= \frac{q(L)}{L} = 12 L - L^2 \\
   PMg_L(L) &= \frac{dq}{dL} = 24 L - 3 L^2
   \end{align*}
   $$

2. Para hallar el inicio de la **Etapa II** (máximo de `$PMe_L$` en este caso), derivamos `$PMe_L$` e igualamos a cero:
   $$
   \begin{align*}
   \frac{d PMe_L}{dL} &= 12 - 2 L = 0 \implies L_1 = 6
   \end{align*}
   $$
   Evaluando en `$L_1 = 6$`: `$PMe_L(6) = 12(6) - 36 = 36$` y `$PMg_L(6) = 24(6) - 3(36) = 144 - 108 = 36$`, verificando la igualdad exacta.
3. Para hallar el inicio de la **Etapa III** (máximo técnico donde `$PMg_L = 0$` en este caso):
   $$
   \begin{align*}
   24 L - 3 L^2 &= 3 L (8 - L) = 0 \implies L_2 = 8
   \end{align*}
   $$
   La Etapa II abarca el intervalo `$L \in [6, 8]$`, con un producto total máximo en `$L = 8$` igual a `$q(8) = 12(64) - 512 = 256$`.

## Ejercicio 2: Minimización de costos con tecnología Cobb-Douglas

Considere la función de producción `$q = K^{1/2} L^{1/2}$`, con precios de factores `$w = 4$` y `$r = 9$`.

**Se pide:** Halle las demandas condicionadas `$L^c(w, r, q)$` y `$K^c(w, r, q)$`, la función de costo total de largo plazo `$C(w, r, q)$`, verifique el Lema de Shephard y calcule el costo total para `$q = 60$`.

**Solución paso a paso:**
1. Calculamos la `$TMST$` e igualamos a `$w/r$`:
   $$
   \begin{align*}
   TMST_{L,K} &= \frac{PMg_L}{PMg_K} = \frac{K}{L} = \frac{w}{r} \implies K = \frac{w}{r} L
   \end{align*}
   $$

2. Sustituimos en la restricción tecnológica `$q = K^{1/2} L^{1/2}$`:
   $$
   \begin{align*}
   q &= \left(\frac{w}{r} L\right)^{1/2} L^{1/2} = \left(\frac{w}{r}\right)^{1/2} L \implies L^c(w, r, q) = q \left(\frac{r}{w}\right)^{1/2}
   \end{align*}
   $$
   Por simetría, `$K^c(w, r, q) = q \left(\frac{w}{r}\right)^{1/2}$`.
3. Sustituimos en el gasto total `$C = w L^c + r K^c$`:
   $$
   \begin{align*}
   C(w, r, q) &= w q \left(\frac{r}{w}\right)^{1/2} + r q \left(\frac{w}{r}\right)^{1/2} = 2 q \sqrt{w r}
   \end{align*}
   $$

4. **Verificación de Shephard:** `$\frac{\partial C}{\partial w} = 2 q \frac{\sqrt{r}}{2\sqrt{w}} = q \left(\frac{r}{w}\right)^{1/2} = L^c$`.
5. Evaluando en `$w = 4$`, `$r = 9$` y `$q = 60$`:
   - `$L^c = 60 \sqrt{9/4} = 90$`, `$K^c = 60 \sqrt{4/9} = 40$`.
   - `$C = 2(60)\sqrt{36} = 720$` (y `$CMe_{LP} = CMg_{LP} = 12$` constante, reflejando rendimientos constantes a escala).

## Ejercicio 3: Costos de corto plazo, envolvente y dos plantas

Una empresa tiene costo total a corto plazo `$CT_{CP}(q) = 100 + 20 q + q^2$`. Además, otra firma opera dos plantas con costos `$C_1(q_1) = 10 + 2 q_1^2$` y `$C_2(q_2) = 15 + q_2^2$`.

**Se pide:** Para la primera firma halle `$CMe$`, `$CVMe$`, `$CMg$` y el mínimo de `$CMe$`. Para la segunda firma determine cómo repartir óptimamente una producción total de `$Q = 30$` unidades entre ambas plantas.

**Solución paso a paso:**
1. **Primera firma:**
   - `$CMe(q) = \frac{100}{q} + 20 + q$`, `$CVMe(q) = 20 + q$`, `$CMg(q) = 20 + 2 q$`.
   - El mínimo de `$CMe$` ocurre donde `$CMg = CMe$` (o derivando `$CMe$` en este caso):
   $$
   \begin{align*}
   -\frac{100}{q^2} + 1 &= 0 \implies q^* = 10, \qquad CMe_{\min} = \frac{100}{10} + 20 + 10 = 40
   \end{align*}
   $$

2. **Dos plantas , `$Q = q_1 + q_2 = 30$`:** Igualamos los costos marginales `$CMg_1(q_1) = CMg_2(q_2)$`:
   $$
   \begin{align*}
   4 q_1 &= 2 q_2 \implies q_2 = 2 q_1
   \end{align*}
   $$
   Sustituyendo en `$q_1 + q_2 = 30$`: `$3 q_1 = 30 \implies q_1^* = 10$` y `$q_2^* = 20$`, con un costo marginal común de `$40$`.

## Ejercicio 4: Maximización del beneficio y Lema de Hotelling

Una empresa competitiva produce con `$q = 4 L^{1/2}$` en el corto plazo , `$CF = 16$`, enfrenta precio de producto `$p = 10$` y salario `$w = 5$`.

**Se pide:** Encuentre `$L^*$`, `$q^*$`, el beneficio máximo `$\Pi^*$` y el Excedente del Productor , `$EP$`.

**Solución paso a paso:**
1. Igualamos el valor del producto marginal al salario , `$p \cdot PMg_L = w$`:
   $$
   \begin{align*}
   PMg_L &= \frac{2}{\sqrt{L}} \implies 10 \left(\frac{2}{\sqrt{L}}\right) = 5 \implies \sqrt{L^*} = 4 \implies L^* = 16
   \end{align*}
   $$

2. Calculamos producción, beneficio y excedente:
   - `$q^* = 4 \sqrt{16} = 16$`.
   - Ingreso total: `$IT = 10(16) = 160$`. Costo variable: `$CV = 5(16) = 80$`.
   - Beneficio económico: `$\Pi^* = 160 - 80 - 16 = 64$`.
   - Excedente del productor: `$EP = IT - CV = 160 - 80 = 80$` (verificando `$EP = \Pi^* + CF = 64 + 16 = 80$` en este caso).

> **Siguiente clase:** En la Clase 18 iniciaremos la Unidad 4 (Equilibrio del Mercado Competitivo) derivando la curva de oferta de la empresa y de la industria a corto y largo plazo, la condición de cierre y la renta ricardiana.
