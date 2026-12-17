---
title: "Clase 25: Modelo de Solow-Swan, Dinámica y Convergencia"
course: "macroeconomia-i"
order: 25
classType: "clase"
unit: "Unidad 6: Crecimiento Económico"
description: "Acumulación de capital, ecuación fundamental de Solow-Swan, diagrama de fase, estado estacionario, estática comparativa y convergencia."
math: true
bloom: [entender, aplicar, analizar]
---

## 1. Punto de partida y motivación

En la [Clase 24](/cursos/macroeconomia-i/macroeconomia-i-clase-24 "Recorderis: función de producción neoclásica y contabilidad del crecimiento") demostramos que, con tecnología constante ($\gamma_A = 0$), el crecimiento del PIB per cápita depende enteramente de si el stock de capital crece más rápido que la población ($\gamma_y = \alpha(\gamma_K - n)$). Sin embargo, dejamos abierta la pregunta decisiva: **¿qué determina cuánto crece el capital?**

El capital físico no cae del cielo: crece únicamente porque la sociedad renuncia a consumir parte de su ingreso presente para ahorrarlo e invertirlo en nuevas máquinas, infraestructura y equipo, y se reduce porque ese equipo se desgasta con el uso. Además, cuando la población crece, cada nueva cohorte de trabajadores necesita ser equipada con herramientas para no diluir la productividad promedio de la economía. El modelo neoclásico desarrollado de manera independiente por Robert Solow (1956) y Trevor Swan (1956) cierra la economía especificando una regla de ahorro constante y rastreando cómo interactúan la inversión bruta, la depreciación y el crecimiento poblacional a lo largo del tiempo para determinar si una economía converge hacia un nivel de vida estacionario o diverge indefinidamente.

---

## 2. Intuición antes del formalismo

Imagina una economía cerrada que funciona como un tanque de agua con dos grifos opuestos. El nivel del agua representa el **capital por trabajador** $k_t$:

- El **grifo de entrada** es el ahorro por trabajador $s y_t = s A k_t^\alpha$, que financia nueva inversión bruta por cada habitante ocupado. Como $y_t$ presenta rendimientos marginales decrecientes, el chorro de entrada crece cada vez más lento a medida que el tanque se llena.
- El **desagüe** tiene dos fugas simultáneas: por un lado, una fracción $\delta$ del capital existente se oxida o queda obsoleta cada año (**depreciación física**); por otro lado, llegan nuevos trabajadores a tasa $n$ que necesitan ser equipados con máquinas para no diluir la dotación promedio (**dilución demográfica del capital**). La salida total es $(n + \delta) k_t$, que crece de manera estrictamente proporcional al nivel del tanque.

Cuando el tanque está casi vacío ($k_t$ pequeño), el chorro de entrada supera con amplitud al desagüe y el capital por trabajador sube con rapidez. A medida que $k_t$ aumenta, la entrada se frena por los rendimientos decrecientes mientras el desagüe sigue creciendo en línea recta, hasta que ambos se igualan exactamente en un nivel de equilibrio de largo plazo llamado <Def title="Estado estacionario" text="Situación de equilibrio dinámico de largo plazo en la que el capital y el producto por trabajador permanecen constantes en el tiempo porque la inversión bruta compensa exactamente la depreciación y el crecimiento poblacional.">estado estacionario</Def> ($k^*$).

---

## 3. Teoría rigurosa: ahorro, inversión y acumulación de capital

Partimos de la identidad macroeconómica básica para una economía cerrada y sin sector público:

$$
Y_t = C_t + I_t \qquad \text{(componentes de demanda)} \tag{25.1}
$$

$$
Y_t = C_t + S_t \qquad \text{(usos del ingreso)} \tag{25.2}
$$

donde $C_t \ge 0$ es el consumo agregado, $I_t \ge 0$ es la inversión bruta agregada y $S_t \ge 0$ es el ahorro agregado. Igualando $(25.1)$ y $(25.2)$, obtenemos la condición de equilibrio macroeconómico entre ahorro e inversión bruta:

$$
I_t = S_t \tag{25.3}
$$

:::definicion Supuestos conductuales del modelo de Solow-Swan básico

En la versión canónica de Solow (1956) y Swan (1956):

1. **Tasa de ahorro exógena y constante:** Los hogares ahorran una fracción fija $s \in (0, 1)$ de su ingreso total y consumen el resto:
   $$
   S_t = s Y_t \implies I_t = s Y_t, \qquad C_t = (1 - s) Y_t \tag{25.4}
   $$

2. **Depreciación proporcional:** El capital físico se deprecia a una tasa constante $\delta \in (0, 1)$ por período, de modo que el desgaste agregado es $D_t = \delta K_t$.
3. **Población y tecnología exógenas:** La fuerza laboral crece a tasa constante $n \ge 0$ ($\dot{L}_t / L_t = n$) y la tecnología permanece constante ($A_t = A > 0$).

:::

La inversión neta (el cambio en el stock de capital agregado) es la diferencia entre la inversión bruta y la depreciación:

- En **tiempo discreto**: $K_{t+1} - K_t = \Delta K_t = I_t - \delta K_t$.
- En **tiempo continuo**:
  $$
  \dot{K}_t \equiv \frac{d K_t}{dt} = I_t - \delta K_t = s Y_t - \delta K_t \tag{25.5}
  $$

Sustituyendo la función de producción Cobb-Douglas $Y_t = A K_t^{\alpha} L_t^{1-\alpha}$ con $\alpha \in (0,1)$ en $(25.5)$:

$$
\dot{K}_t = s A K_t^{\alpha} L_t^{1-\alpha} - \delta K_t \tag{25.6}
$$

### Tasa de crecimiento del capital agregado ($\gamma_K$)

Si dividimos ambos lados de $(25.6)$ por $K_t > 0$, obtenemos la tasa de crecimiento del acervo de capital agregado:

$$
\gamma_K \equiv \frac{\dot{K}_t}{K_t} = s A K_t^{\alpha - 1} L_t^{1 - \alpha} - \delta \tag{25.7}
$$

Dado que $K_t^{\alpha - 1} = \frac{1}{K_t^{1 - \alpha}}$, podemos reescribir $(25.7)$ en términos de la razón capital-trabajo $k_t \equiv K_t / L_t$:

$$
\gamma_K = s A \left(\frac{L_t}{K_t}\right)^{1 - \alpha} - \delta = s A k_t^{\alpha - 1} - \delta \tag{25.8}
$$

Como $\alpha \in (0, 1)$, se cumple que $\alpha - 1 < 0$. Al derivar $\gamma_K$ respecto a $k_t = K_t / L_t$:

$$
\frac{\partial \gamma_K}{\partial k_t} = (\alpha - 1) s A k_t^{\alpha - 2} < 0 \tag{25.9}
$$

Esta desigualdad demuestra que **a mayor capital por trabajador, menor es la tasa de crecimiento del capital**: el crecimiento del capital depende negativamente del nivel de capital per cápita.

---

## 4. Derivación paso a paso: ecuación fundamental y estado estacionario

Necesitamos una ecuación diferencial que gobierne directamente la evolución de $k_t = K_t / L_t$, ya que es la variable que determina el nivel de vida $y_t = A k_t^\alpha$.

### Paso 1: Diferenciación de $k_t = K_t / L_t$ respecto al tiempo

Escribimos $k_t = K_t L_t^{-1}$ y aplicamos la regla del producto respecto al tiempo $t$:

$$
\dot{k}_t = \frac{d}{dt}\left(K_t L_t^{-1}\right) = \dot{K}_t L_t^{-1} - K_t L_t^{-2} \dot{L}_t = \frac{\dot{K}_t}{L_t} - \frac{K_t}{L_t} \frac{\dot{L}_t}{L_t} \tag{25.10}
$$

Sustituimos $\frac{\dot{L}_t}{L_t} = n$ y $\frac{K_t}{L_t} = k_t$:

$$
\dot{k}_t = \frac{\dot{K}_t}{L_t} - n k_t \implies \frac{\dot{K}_t}{L_t} = \dot{k}_t + n k_t \tag{25.11}
$$

### Paso 2: Sustitución de la acumulación agregada

Tomamos la ecuación $(25.5)$, $\dot{K}_t = s Y_t - \delta K_t$, y dividimos ambos lados entre $L_t$:

$$
\frac{\dot{K}_t}{L_t} = s \frac{Y_t}{L_t} - \delta \frac{K_t}{L_t} = s y_t - \delta k_t \tag{25.12}
$$

Igualando $(25.11)$ y $(25.12)$ obtenemos $\dot{k}_t + n k_t = s y_t - \delta k_t$, y al despejar $\dot{k}_t$ llegamos a la **ecuación fundamental del crecimiento de Solow-Swan**:

$$
\dot{k}_t = s y_t - (n + \delta) k_t = s A k_t^{\alpha} - (n + \delta) k_t \tag{25.13}
$$

> **Intuición económica:** La ecuación $(25.13)$ descompone la variación del capital por trabajador en dos fuerzas opuestas: el **ahorro por trabajador** $s A k_t^\alpha$ (que añade capital nuevo) y la **depreciación ampliada** $(n + \delta) k_t$ (el capital necesario tanto para reponer el desgaste físico $\delta k_t$ como para dotar de capital a los nuevos trabajadores $n k_t$).

### Paso 3: Tasa de crecimiento del capital per cápita ($\gamma_k$)

Dividiendo $(25.13)$ por $k_t > 0$, obtenemos la tasa instantánea de crecimiento del capital por trabajador:

$$
\gamma_k \equiv \frac{\dot{k}_t}{k_t} = s A k_t^{\alpha - 1} - (n + \delta) \tag{25.14}
$$

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-tasa-crecimiento-k-light.svg" alt="Relación negativa entre la tasa de crecimiento del capital per cápita y el nivel de capital por trabajador con asíntota en menos delta más n" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-tasa-crecimiento-k-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: $\gamma_k$ decreciente en $k$, con raíz en $k^*$ y asíntota $-(n+\delta)$.</figcaption>
</figure>

Observa la geometría de $\gamma_k$: es estrictamente decreciente en $k_t$, tiende a $+\infty$ cuando $k_t \to 0^+$ y converge asintóticamente a $-(n+\delta)$ cuando $k_t \to \infty$.

### Paso 4: Diagrama fundamental y cálculo del estado estacionario

El **estado estacionario** ($k^*$) se alcanza cuando el capital por trabajador deja de cambiar ($\dot{k}_t = 0$, lo que equivale a $\gamma_k = 0$). En términos gráficos, corresponde a la intersección entre la curva cóncava de ahorro $s A k_t^\alpha$ y la recta de depreciación ampliada $(n + \delta) k_t$.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-diagrama-fundamental-light.svg" alt="Diagrama fundamental de Solow-Swan mostrando ingreso, ahorro, depreciación ampliada, consumo de estado estacionario y flechas de convergencia" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-diagrama-fundamental-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: diagrama fundamental de Solow-Swan: ahorro, depreciación ampliada, estado estacionario $k^*$ y consumo $c^*$.</figcaption>
</figure>

A partir del diagrama se distinguen tres regímenes dinámicos:

- **Si $k_t < k^*$:** $s A k_t^\alpha > (n + \delta) k_t$, por lo que $\dot{k}_t > 0$ y $\gamma_k > 0$. La economía acumula capital por trabajador y avanza hacia la derecha.
- **Si $k_t > k^*$:** $s A k_t^\alpha < (n + \delta) k_t$, por lo que $\dot{k}_t < 0$ y $\gamma_k < 0$. El ahorro no alcanza para cubrir desgaste y dilución, por lo que $k_t$ se contrae hacia la izquierda.
- **Si $k_t = k^*$:** $s A k_t^\alpha = (n + \delta) k_t$, por lo que $\dot{k}_t = 0$. El estado estacionario es **globalmente estable**.

Para hallar el valor explícito de $k^*$, igualamos $(25.13)$ a cero:

$$
s A (k^*)^{\alpha} = (n + \delta) k^* \implies \frac{(k^*)^{\alpha}}{k^*} = \frac{n + \delta}{s A} \implies (k^*)^{\alpha - 1} = \frac{n + \delta}{s A} \tag{25.15}
$$

Elevando ambos lados a la potencia $\frac{1}{\alpha - 1} = -\frac{1}{1 - \alpha}$:

$$
k^* = \left(\frac{s A}{n + \delta}\right)^{\frac{1}{1 - \alpha}} \tag{25.16}
$$

Sustituyendo $(25.16)$ en $y^* = A (k^*)^\alpha$ y en $c^* = (1 - s) y^*$:

$$
y^* = A \left(\frac{s A}{n + \delta}\right)^{\frac{\alpha}{1 - \alpha}} = A^{\frac{1}{1-\alpha}} \left(\frac{s}{n + \delta}\right)^{\frac{\alpha}{1-\alpha}}, \qquad c^* = (1 - s) y^* \tag{25.17}
$$

> **Advertencia metodológica:** En el estado estacionario, las variables **per cápita** ($k^*, y^*, c^*$) son constantes, de modo que sus tasas de crecimiento son cero ($\gamma_k = \gamma_y = \gamma_c = 0$). En contraste, las variables **agregadas** ($K_t = k^* L_t$, $Y_t = y^* L_t$, $C_t = c^* L_t$) crecen exactamente a la tasa de crecimiento de la población ($\gamma_K = \gamma_Y = \gamma_C = n$).

### Estática comparativa y predicciones del modelo

Al analizar un choque positivo y permanente en la tasa de ahorro ($s_0 \to s_1$), la curva de ahorro se desplaza hacia arriba. En el instante del choque ($t_0$), $\gamma_k$ y $\gamma_y$ saltan a valores positivos; sin embargo, conforme la economía acumula capital y se acerca al nuevo estado estacionario $k_1^* > k_0^*$, los rendimientos decrecientes frenan la expansión hasta que la tasa de crecimiento vuelve a cero.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-choque-ahorro-light.svg" alt="Efecto de un aumento permanente en la tasa de ahorro sobre el estado estacionario y trayectoria temporal de la tasa de crecimiento per cápita" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-choque-ahorro-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: un alza permanente de $s$ eleva el nivel de $y^*$ pero solo acelera de forma transitoria la tasa de crecimiento.</figcaption>
</figure>

> **Error común:** Pensar que aumentar la tasa de ahorro $s$ genera mayor crecimiento económico *para siempre*. En el modelo de Solow sin progreso técnico, un aumento de $s$ produce un **efecto permanente en el nivel** de ingreso ($y_1^* > y_0^*$), pero solo un **efecto transitorio en la tasa de crecimiento** ($\gamma_y$ regresa a $0$).

De las ecuaciones $(25.14)$ y $(25.16)$ se desprenden las cuatro predicciones clásicas del modelo:

1. **Hipótesis de convergencia:** Todas las economías que comparten los mismos parámetros estructurales ($s, A, n, \delta, \alpha$) convergen al mismo estado estacionario $k^*$ sin importar su capital inicial (**convergencia absoluta**). Si difieren en parámetros, cada país converge a su propio $k_i^*$ (**convergencia condicional**).
2. **Velocidad de crecimiento y brecha:** Las economías lejos de su estado estacionario ($k_t \ll k^*$) crecen más rápido que aquellas que ya están cerca de su $k^*$, debido al mayor producto marginal del capital cuando este es escaso.
3. **Determinantes del nivel de vida de largo plazo:** $k^*$ aumenta con $s$ y $A$, y disminuye con $n$ y $\delta$.
4. **Crecimiento nulo en estado estacionario sin progreso técnico:** Sin crecimiento de $A_t$, el ingreso per cápita no puede crecer indefinidamente.

---

## 5. Ejemplos resueltos y ejercicio tipo parcial

### Ejemplo 1: Cálculo completo de estado estacionario

Considere una economía de Solow-Swan caracterizada por $Y_t = 2 K_t^{0{,}5} L_t^{0{,}5}$, tasa de ahorro $s = 0{,}25$, tasa de depreciación $\delta = 0{,}06$ y crecimiento poblacional $n = 0{,}04$. Determine: (a) $k^*$, $y^*$ y $c^*$, y (b) las tasas de crecimiento de $k_t$, $y_t$, $K_t$ y $Y_t$ en estado estacionario.

**Solución paso a paso:**

1. Identificamos los parámetros: $A = 2$, $\alpha = 0{,}5$, $s = 0{,}25$, $n + \delta = 0{,}04 + 0{,}06 = 0{,}10$.
2. Aplicamos $(25.16)$ para el capital per cápita estacionario:
   $$
   k^* = \left(\frac{s A}{n + \delta}\right)^{\frac{1}{1 - \alpha}} = \left(\frac{0{,}25 \times 2}{0{,}10}\right)^{\frac{1}{1 - 0{,}5}} = (5)^2 = 25
   $$

3. Calculamos el producto y el consumo per cápita de estado estacionario:
   $$
   y^* = 2 (25)^{0{,}5} = 2 \times 5 = 10, \qquad c^* = (1 - 0{,}25) \times 10 = 7{,}5
   $$
   Verificamos la igualdad ahorro-depreciación: $s y^* = 0{,}25 \times 10 = 2{,}5$ y $(n+\delta)k^* = 0{,}10 \times 25 = 2{,}5$. Cuadra exactamente.
4. En estado estacionario, $\gamma_k = \gamma_y = 0$, mientras que $\gamma_K = \gamma_Y = n = 0{,}04$ ($4\%$ anual).

### Ejemplo 2: Dinámica fuera del estado estacionario

Con los mismos parámetros del Ejemplo 1 ($A=2, \alpha=0{,}5, s=0{,}25, \delta=0{,}06, n=0{,}04$), suponga que hoy la economía parte con un capital per cápita inicial $k_0 = 9$. Calcule $\dot{k}_0$, $\gamma_k(0)$, $\gamma_K(0)$ y $\gamma_y(0)$, e indique hacia dónde evoluciona la economía.

**Solución paso a paso:**

1. Evaluamos el producto y el ahorro iniciales: $y_0 = 2 \sqrt{9} = 6$, por lo que $s y_0 = 0{,}25 \times 6 = 1{,}5$.
2. Evaluamos la depreciación ampliada: $(n + \delta) k_0 = 0{,}10 \times 9 = 0{,}9$.
3. Calculamos $\dot{k}_0 = 1{,}5 - 0{,}9 = +0{,}6 > 0$. Como $k_0 = 9 < 25 = k^*$, el capital por trabajador está aumentando.
4. Calculamos las tasas de crecimiento instantáneas:
   $$
   \gamma_k = \frac{\dot{k}_0}{k_0} = \frac{0{,}6}{9} \approx 0{,}0667 \quad (6{,}67\%)
   $$
   $$
   \gamma_K = \gamma_k + n = 0{,}0667 + 0{,}04 = 0{,}1067 \quad (10{,}67\%)
   $$
   $$
   \gamma_y = \alpha \gamma_k = 0{,}5 \times 0{,}0667 = 0{,}0333 \quad (3{,}33\%)
   $$
   A medida que $k_t$ suba desde $9$ hacia $25$, estas tasas positivas irán disminuyendo gradualmente hasta llegar a cero en el estado estacionario.

### Ejercicio tipo parcial (estilo Wilman Gómez)

A partir de la ecuación de estado estacionario $k^* = \left(\frac{s A}{n + \delta}\right)^{\frac{1}{1-\alpha}}$ con $\alpha \in (0,1)$:
1. Calcule formalmente los signos de $\frac{\partial k^*}{\partial s}$ y $\frac{\partial k^*}{\partial n}$, y explique el mecanismo económico detrás de cada signo.
2. Dos países idénticos ($A=2, \alpha=0{,}5, s=0{,}30, \delta=0{,}05, n=0{,}05$) sufren historias distintas: el País X parte con $k_X = 4$ y el País Y parte con $k_Y = 49$. ¿Cuál crece más rápido hoy y cuál tiene mayor consumo per cápita en el largo plazo? Justifique usando $\gamma_k$.

<button id="Show1" class="btn-solucion">Ver solución</button>
<main id="botoncito1" style="display:none;">

**1. Derivadas parciales de $k^*$ y su interpretación económica:**

Para la tasa de ahorro $s$:

$$
\frac{\partial k^*}{\partial s} = \frac{1}{1-\alpha} \left(\frac{s A}{n + \delta}\right)^{\frac{\alpha}{1-\alpha}} \left(\frac{A}{n + \delta}\right) > 0
$$

*Mecanismo:* Una mayor tasa de ahorro eleva la inversión disponible por trabajador para cada nivel de $k_t$, generando un superávit sobre la depreciación ampliada ($\dot{k}_t > 0$) hasta alcanzar un acervo de capital estacionario más alto.

Para la tasa de crecimiento poblacional $n$:

$$
\frac{\partial k^*}{\partial n} = \frac{1}{1-\alpha} \left(\frac{s A}{n + \delta}\right)^{\frac{\alpha}{1-\alpha}} \left(-\frac{s A}{(n + \delta)^2}\right) < 0
$$

*Mecanismo:* Un mayor crecimiento poblacional exige destinar más ahorro a equipar a los nuevos entrantes al mercado laboral (empina la recta $(n+\delta)k_t$), diluyendo el capital disponible por trabajador y reduciendo $k^*$.

**2. Comparación entre el País X y el País Y:**

Primero hallamos el estado estacionario común:

$$
k^* = \left(\frac{0{,}30 \times 2}{0{,}05 + 0{,}05}\right)^{\frac{1}{0{,}5}} = (6)^2 = 36
$$

Evaluamos $\gamma_k = s A k^{\alpha - 1} - (n+\delta) = 0{,}6 k^{-0{,}5} - 0{,}10$ en cada país:

- **País X ($k_X = 4 < 36$):** $\gamma_k^X = \frac{0{,}6}{\sqrt{4}} - 0{,}10 = 0{,}30 - 0{,}10 = +0{,}20$ ($+20\%$ anual).
- **País Y ($k_Y = 49 > 36$):** $\gamma_k^Y = \frac{0{,}6}{\sqrt{49}} - 0{,}10 \approx 0{,}0857 - 0{,}10 = -0{,}0143$ ($-1{,}43\%$ anual).

**Conclusión:** El País X crece mucho más rápido hoy porque su escasez relativa de capital le otorga un producto marginal muy elevado ($\gamma_k^X > 0$), mientras el País Y decrece levemente hacia $k^*$ porque sobrepasó su capacidad de reposición ($\gamma_k^Y < 0$). En el largo plazo, como comparten todos sus parámetros estructurales, ambos convergen al mismo $k^* = 36$, $y^* = 12$ y $c^* = (1-0{,}30)\times 12 = 8{,}4$.

</main>

> **Errores frecuentes:** No confundas $k^* = \left(\frac{sA}{n+\delta}\right)^{\frac{1}{1-\alpha}}$ con $y^*$: al elevar a la potencia $\alpha$, el exponente de $y^*$ respecto a $\frac{s}{n+\delta}$ es $\frac{\alpha}{1-\alpha}$, no $\frac{1}{1-\alpha}$.

---

## 6. Cierre y vocabulario clave

En esta clase construimos el motor dinámico del modelo neoclásico de crecimiento y dedujimos sus implicaciones centrales de largo plazo:

- **Ecuación fundamental:** La ley de movimiento $\dot{k}_t = s A k_t^\alpha - (n+\delta)k_t$ resume la tensión continua entre el ahorro por trabajador (que acumula capital) y la depreciación ampliada (que combina desgaste físico $\delta k_t$ y dilución demográfica $n k_t$).
- **Equilibrio y estabilidad:** Gracias a los rendimientos marginales decrecientes y a las condiciones de Inada, toda economía converge de forma globalmente estable hacia su **estado estacionario:** $k^* = \left(\frac{s A}{n+\delta}\right)^{\frac{1}{1-\alpha}}$, donde $\dot{k}_t = 0$.
- **Efecto nivel frente a efecto crecimiento:** Las políticas que elevan $s$ o reducen $n$ aumentan permanentemente los niveles de ingreso per cápita ($y^*$), pero solo aceleran la tasa de crecimiento $\gamma_y$ de manera transitoria. En estado estacionario, todas las variables per cápita crecen a tasa cero y las agregadas crecen a tasa $n$.

## Referencias

- De Gregorio, J. (2007). *Macroeconomía: Teoría y Políticas*. Pearson Educación.
- Gómez Muñoz, W. A. (2026). *Notas didácticas de Macroeconomía I: El modelo de Solow-Swan*. Universidad de Antioquia.
- Solow, R. M. (1956). A Contribution to the Theory of Economic Growth. *The Quarterly Journal of Economics*, 70(1), 65-94.
- Swan, T. W. (1956). Economic Growth and Capital Accumulation. *Economic Record*, 32(2), 334-361.

> **Siguiente paso:** En la [Clase 26](/cursos/macroeconomia-i/macroeconomia-i-clase-26 "Regla de Oro, ineficiencia dinámica y límites del modelo de Solow-Swan") resolveremos una pregunta normativa crucial: si ahorrar más siempre aumenta el PIB per cápita $y^*$, ¿por qué no deberíamos ahorrar el $100\%$ del ingreso? Descubriremos la **Regla de Oro** y la zona de ineficiencia dinámica.
