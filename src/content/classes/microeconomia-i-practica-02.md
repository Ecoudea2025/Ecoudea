---
title: "Práctica 02: Taller de Teoría del Productor y Costos"
course: "microeconomia-i"
order: 19
classType: "practica"
description: "Taller resuelto de Teoría del Productor: etapas de producción, CES, minimización de costos, envolvente LP, dos plantas, beneficio y V/F/I."
math: true
unit: "Unidad 3: Teoría del Productor"
conceptos: ["Etapas de producción", "Minimización de costos", "Envolvente LP", "Lema de Hotelling"]
bibliography: "../../referencias.bib"
bloom: "aplicar, analizar, evaluar"
prerequisites: "microeconomia-i-clase-17"
exam_patterns: "tmst-isocuantas, minimizacion-costos, envolvente-cp-lp, hotelling, vfi-productor"
---

## Problemas Propuestos

Resuelve estos siete ejercicios integrados del taller de Teoría del Productor y Costos combinando derivación analítica y lectura geométrica (Cano, 2006; Nicholson & Snyder, 2018).

### Bloque 1: Producción a Corto y Largo Plazo

> **Consejo de parcial:** En funciones de producción cúbicas de corto plazo, el inicio de la Etapa II coincide siempre con el máximo de $PMe_L$ (donde $PMg_L = PMe_L$), nunca con el máximo de $PMg_L$.

1. **(Ejemplo modelo — Etapas de producción):** Una empresa tiene $q(L) = 12L^2 - L^3$. Calcule $PMe_L$ y $PMg_L$, halle los límites exactos de la Etapa II y verifique que $PMe_L = PMg_L$ en el máximo de $PMe_L$.

2. **(Ejercicio guiado — Escala y elasticidad de sustitución CES):** Considere $q(K, L) = (K^{0.5} + L^{0.5})^4$. Determine sus rendimientos a escala y su elasticidad de sustitución $\sigma$.
   *Pista: Evalúa $f(tK, tL)$ factorizando $t^{0.5}$ dentro del paréntesis antes de elevar a la $4$, y usa $\sigma = 1/(1-\rho)$.*

### Bloque 2: Minimización de Costos, Envolvente y Dos Plantas

> **Consejo de parcial:** Al repartir producción entre dos plantas con costos marginales lineales crecientes, iguala $CMg_1(q_1) = CMg_2(q_2)$ y verifica que ninguna cantidad resulte negativa.

3. **(Ejemplo modelo — Minimización de costos Cobb-Douglas):** Para $q = K^{1/2} L^{1/2}$ con $w = 4, r = 9$, halle $L^c(w, r, q)$, $K^c(w, r, q)$, la función de costo $C(w, r, q)$, verifique el Lema de Shephard y evalúe para $q = 60$.

4. **(Problema independiente — Costos unitarios y asignación entre dos plantas):**
   a) Para $CT_{CP}(q) = 100 + 20q + q^2$, halle $CMe$, $CVMe$, $CMg$ y el mínimo de $CMe$.
   b) Otra firma opera dos plantas con $C_1(q_1) = 10 + 2q_1^2$ y $C_2(q_2) = 15 + q_2^2$. Reparta óptimamente $Q = 30$ unidades entre ambas plantas.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/practica-envolvente-dos-plantas-light.svg" alt="Costos totales de dos plantas CT1=2q1^2, CT2=3q2^2 y envolvente óptima conjunta CT*(Q)=1.2 Q^2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/practica-envolvente-dos-plantas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: asignación óptima de costos entre dos plantas y envolvente de costo mínimo.</figcaption>
</figure>

5. **(Problema independiente — Demandas condicionadas Leontief):** Una empresa usa tecnología $q = \min\{2K, 3L\}$ con $w = 6$ y $r = 10$. Derive $L^c, K^c$ y $C(w, r, q)$, y calcule el costo medio de largo plazo.

### Bloque 3: Beneficios, Hotelling y Verdadero/Falso

6. **(Problema independiente — Beneficio a corto plazo y Excedente del Productor):** Con $q = 4L^{1/2}$, $CF = 16$, $p = 10$ y $w = 5$, encuentre $L^*, q^*, \Pi^*$ y $EP$.

7. **(Verdadero, Falso o Incierto — Justificación analítica):** Indique si cada enunciado es verdadero o falso y justifique:
   a) Un costo hundido afecta la decisión óptima de producción a corto plazo si representa más del $50\%$ del capital invertido.
   b) La curva de envolvente $CMe_{LP}$ es tangente a cada $CMe_{CP}$ exactamente en el punto mínimo de cada curva de corto plazo.

---

## Solucionario y Guía Analítica Paso a Paso

### Solución 1
1. $PMe_L = 12L - L^2$ y $PMg_L = 24L - 3L^2$.
2. Máximo de $PMe_L$: $\frac{dPMe_L}{dL} = 12 - 2L = 0 \implies L_1 = 6$, con $PMe_L(6) = PMg_L(6) = 36$.
3. Máximo técnico ($PMg_L = 0$): $3L(8 - L) = 0 \implies L_2 = 8$. La Etapa II es $L \in [6, 8]$.

### Solución 2
1. **Escala:** $f(tK, tL) = \bigl(t^{0.5}(K^{0.5} + L^{0.5})\bigr)^4 = t^2 q$. Como $k = 2 > 1$, exhibe **rendimientos crecientes a escala**.
2. **Sustitución:** aquí $\rho = 0.5$, luego $\sigma = \frac{1}{1 - 0.5} = 2$.

### Solución 3
1. $TMST = \frac{K}{L} = \frac{w}{r} \implies K = \frac{w}{r}L$. Sustituyendo en $q = K^{1/2}L^{1/2}$: $L^c = q\sqrt{r/w}$ y $K^c = q\sqrt{w/r}$.
2. $C(w, r, q) = 2q\sqrt{wr}$. Verificación de Shephard: $\frac{\partial C}{\partial w} = q\sqrt{r/w} = L^c$.
3. Para $w = 4, r = 9, q = 60$: $L^c = 90$, $K^c = 40$ y $C = 720$.

### Solución 4
1. **Costos unitarios:** $CMe = \frac{100}{q} + 20 + q$, $CVMe = 20 + q$, $CMg = 20 + 2q$. Mínimo de $CMe$: $CMg = CMe \implies q^* = 10$ y $CMe_{\min} = 40$.
2. **Dos plantas ($Q = 30$):** $CMg_1 = 4q_1 = 2q_2 = CMg_2 \implies q_2 = 2q_1$. En $q_1 + q_2 = 30$: $q_1^* = 10$ y $q_2^* = 20$, con $CMg = 40$.

> **Errores frecuentes:** Repartir la producción por igual ($q_1 = q_2 = 15$) sin igualar los costos marginales, lo cual eleva innecesariamente el costo total.

### Solución 5
En el vértice de Leontief se cumple $2K = 3L = q$, de modo que $K^c = \frac{q}{2}$ y $L^c = \frac{q}{3}$. Así:
$$
C(w, r, q) = 6\left(\frac{q}{3}\right) + 10\left(\frac{q}{2}\right) = 2q + 5q = 7q, \qquad CMe_{LP} = 7
$$

### Solución 6
Igualando $p \cdot PMg_L = w$: $10\left(\frac{2}{\sqrt{L}}\right) = 5 \implies \sqrt{L^*} = 4 \implies L^* = 16$ y $q^* = 16$.
- $IT = 160$, $CV = 80$, $\Pi^* = 160 - 80 - 16 = 64$, y $EP = IT - CV = 80 = \Pi^* + CF$.

### Solución 7
a) **Falsa.** Por definición, un costo hundido es irreversible y no varía con $q$; nunca altera las condiciones marginales ni el punto óptimo de producción.
b) **Falsa.** La tangencia ocurre en el tramo decreciente de $CMe_{CP}$ cuando hay economías de escala y en el tramo creciente cuando hay deseconomías; solo coincide con el mínimo de $CMe_{CP}$ en el mínimo global de $CMe_{LP}$.

## Ejercicios Reto Adicionales

1. **Reto 1 (Lema de Hotelling desde función de beneficios):** Una firma competitiva tiene función de beneficios $\Pi(p, w, r) = \frac{p^3}{27 w r}$. Deduzca su función de oferta $q(p, w, r)$ y sus demandas de factores $L(p, w, r)$ y $K(p, w, r)$, y verifique la homogeneidad de grado $0$ de las elecciones.
   - **Solución:** Por Hotelling:
     $$
     q = \frac{\partial \Pi}{\partial p} = \frac{p^2}{9wr}, \qquad L = -\frac{\partial \Pi}{\partial w} = \frac{p^3}{27 w^2 r}, \qquad K = -\frac{\partial \Pi}{\partial r} = \frac{p^3}{27 w r^2}
     $$
     Si $(p, w, r)$ se multiplican por $t > 0$, en $q$ aparece $t^2 / t^2 = 1$ y en $L, K$ aparece $t^3 / t^3 = 1$: todas son homogéneas de grado $0$.

2. **Reto 2 (Relación entre $CMg_{CP}$ y $CMg_{LP}$ en la envolvente):** Dada $CT_{CP}(q, K) = 4K + \frac{q^2}{K}$, halle el tamaño óptimo de planta $K^*(q)$, deduzca $CT_{LP}(q)$ y verifique que en $q = 10$ coinciden tanto los costos medios como los marginales.
   - **Solución:** Minimizando respecto a $K$: $\frac{\partial CT_{CP}}{\partial K} = 4 - \frac{q^2}{K^2} = 0 \implies K^*(q) = \frac{q}{2}$. Sustituyendo: $CT_{LP}(q) = 4(q/2) + \frac{q^2}{q/2} = 4q$, luego $CMe_{LP} = CMg_{LP} = 4$. Para $q = 10$, la planta óptima es $K^* = 5$, donde $CT_{CP}(10, 5) = 20 + \frac{100}{5} = 40$ ($CMe_{CP} = 4$) y $CMg_{CP}(10, 5) = \frac{2(10)}{5} = 4$.
