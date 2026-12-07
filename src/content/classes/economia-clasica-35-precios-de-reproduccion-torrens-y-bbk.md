---
title: "Clase 08: Precios de Reproducción: Modelos de Torrens y BBK"
course: "economia-clasica"
order: 35
classType: "clase"
description: "Unificación de equilibrio y desequilibrio mediante precios de reproducción: despliegue matricial de Torrens y modelo BBK con consumo."
bloom: "entender, aplicar, analizar, evaluar"
prerequisites: "economia-clasica-7"
math: true
unit: "Módulo II: Formalización Matricial y Dinámica Clásica"
---

# Precios de Reproducción: Modelos de Torrens y BBK

## Motivación y Puente Conceptual

> **Conexión previa:** En la **Clase 7** vimos que el programa tradicional clásico separa en dos teorías distintas el equilibrio (precios de producción) y el desequilibrio (gravitación). En esta clase final estudiamos una ruta alternativa y unificada: la **teoría de los precios de reproducción**, iniciada por **Robert Torrens** y generalizada por **Benetti, Bidard y Klimovsky (BBK)** (Torrens, 1821; Bidard, 2006; Bolaños, 2012).

En lugar de postular dos lógicas separadas, la teoría de los precios de reproducción formula un único sistema matricial capaz de determinar simultáneamente precios relativos, tasas de ganancia sectoriales y tasas de acumulación tanto en desequilibrio como en equilibrio. La clave de esta unificación reside en las decisiones capitalistas de reinversión del excedente físico para ampliar la escala productiva de un período a otro, integrando en un solo esquema formal la formación de los precios relativos, la distribución del ingreso entre sectores y la dinámica del crecimiento económico a lo largo de períodos sucesivos de producción.

## El Modelo de Torrens (Acumulación Total del Excedente)

Robert Torrens analiza una economía de bienes reproducibles donde el consumo improductivo de los capitalistas es nulo `($\mathbf{F}_t = \mathbf{0}$)`, de modo que **todo el excedente social se invierte** `($\mathbf{E}_t = \mathbf{G}_t$)` para expandir los medios de producción y subsistencias del período siguiente (torrens1821).

### Ecuaciones de Reproducción : Cantidades y Tasas `$g_{it}$`

Si el sector `$i$` crece a la tasa de acumulación `$g_{it}$`, la demanda efectiva total del bien `$j$` para reponer el consumo corriente y financiar la expansión es:

$$
\begin{align*}
y_{jt} = (1 + g_{1t}) y_{1t} b_{1j} + (1 + g_{2t}) y_{2t} b_{2j} \qquad \forall j = 1, 2 \\tag{ec35-1}
\end{align*}
$$

Definiendo el vector fila `$\mathbf{u} + \mathbf{g}_t = [(1+g_{1t}) \;\; (1+g_{2t})]$` y la matriz diagonal de producciones `$\hat{\mathbf{y}}_t = \operatorname{diag}(y_{1t}, y_{2t})$`, el sistema de **ecuaciones de reproducción** en forma matricial es:

$$
\begin{align*}
\mathbf{y}_t &= (\mathbf{u} + \mathbf{g}_t)\hat{\mathbf{y}}_t \mathbf{B} \\tag{ec35-2}
\end{align*}
$$

### Ecuaciones de Circulación y Producción (Precios y Rentabilidad)

Una vez determinadas las tasas de acumulación `$g_{it}$` en (2), los precios que igualan ingresos y gastos de reposición más expansión en cada industria vienen dados por las **ecuaciones de circulación**:

$$
\begin{align*}
\mathbf{p}_t &= (\mathbf{I} + \hat{\mathbf{g}}_t)\mathbf{B}\mathbf{p}_t \\tag{ec35-3}
\end{align*}
$$

Como todo el excedente acumulado equivale a las ganancias totales de la economía, en cada sector se cumple `$g_{it} = r_{it}$`, haciendo idénticas las ecuaciones de circulación (3) y las de producción `$\mathbf{p}_t = (\mathbf{I} + \hat{\mathbf{r}}_t)\mathbf{B}\mathbf{p}_t$`. Si `$g_{1t} \neq g_{2t}$` —y `$r_{1t} \neq r_{2t}$`, la economía está en **desequilibrio**. Además, como `$(\mathbf{u}+\mathbf{g}_t)\hat{\mathbf{y}}_t = \mathbf{y}_{t+1}$`, la dinámica física obedece la ley iterativa:

$$
\begin{align*}
\mathbf{y}_t = \mathbf{y}_{t+1}\mathbf{B} \implies \mathbf{y}_{t+1} = \mathbf{y}_t \mathbf{B}^{-1} \\tag{ec35-4}
\end{align*}
$$

### Posición Natural (Equilibrio Dinámico con Buenas Proporciones)

El equilibrio ocurre únicamente cuando la estructura productiva inicial `$\mathbf{y}^*$` posee las **buenas proporciones** —vector propio a izquierda de `$\mathbf{B}$` asociado a su autovalor dominante `$\alpha^*$`, :

$$
\begin{align*}
\mathbf{y}^* &= (1 + g^*)\mathbf{y}^*\mathbf{B}, \qquad \mathbf{p}^* = (1 + g^*)\mathbf{B}\mathbf{p}^*, \qquad g^* = r^* = \frac{1 - \alpha^*}{\alpha^*} \\tag{ec35-5}
\end{align*}
$$

### Ejemplo Numérico Completo: Trigo y Carbón (Ejemplo 15 de Bolaños)

Consideremos el sistema concreto de trigo (bien 1) y carbón (bien 2):

$$
\begin{align*}
120 \text{ trigo} \oplus 30 \text{ carbón} &\to 460 \text{ trigo} \\
240 \text{ trigo} \oplus 12 \text{ carbón} &\to 60 \text{ carbón} \\tag{ec35-6}
\end{align*}
$$

Su matriz sociotécnica es `$\mathbf{B} = \begin{bmatrix} 6/23 & 3/46 \\ 4 & 1/5 \end{bmatrix}$` y su proporción inicial es `$y_{1t}/y_{2t} = 460/60 = 7.667$`. Al resolver el sistema (2) y (3) con trigo como numerario:

- **En desequilibrio (sistema concreto):** `$g_{1t} = r_{1t} = 54.16\%$`, `$g_{2t} = r_{2t} = 14.58\%$` y `$p_{21(t)} = 5.946$`. Como las tasas difieren, la economía cambia de proporciones en `$t+1$` de forma oscilante e inestable.
- **En posición natural (sistema homotético):** Calculando el autovalor dominante de `$\mathbf{B}$` `($\alpha^* = 0.7421$)` y su autovector a izquierda `($k_2 = 0.1203 k_1$)`, se obtiene la buena proporción `$y_1^*/y_2^* = 8.31$`,`$460$` trigo y `$55.343$` carbón—. Aquí ambos sectores crecen y rentan exactamente igual: `$g^* = r^* = 34.7\%$` y `$p_{21}^* = 7.379$`.

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-torrens-bbk-light.svg" alt="Comparación de tasas sectoriales en regímenes Torrens-BBK y trayectoria oscilante de y1/y2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-torrens-bbk-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: tasas sectoriales r₁ y r₂ en los cuatro regímenes Torrens–BBK (izquierda) y trayectoria oscilante bajo yₜ₊₁ = yₜ B⁻¹ alrededor de 8.31 (derecha).</figcaption>
</figure>

## El Modelo de Benetti, Bidard y Klimovsky (BBK)

Los economistas de París X-Nanterre generalizan a Torrens levantando el supuesto extremo de que todo el excedente se acumula (bidard2006). En el **modelo BBK**, los capitalistas consumen improductivamente una parte `$\mathbf{F}_t > \mathbf{0}$` del excedente, de manera que `$\mathbf{E}_t = \mathbf{G}_t + \mathbf{F}_t$`.

### Condiciones de Reproducción y Sistema Matricial BBK

Ahora el vector de tasas de acumulación `$\mathbf{g}_t$` es **exógeno** (decidido libremente por los capitalistas), sujeto a la restricción de viabilidad física:

$$
\begin{align*}
(\mathbf{u} + \mathbf{g}_t)\hat{\mathbf{y}}_t \mathbf{B} &< \mathbf{y}_t \\tag{ec35-7}
\end{align*}
$$

El consumo improductivo residual es `$\mathbf{F}_t = \mathbf{y}_t - (\mathbf{u} + \mathbf{g}_t)\hat{\mathbf{y}}_t \mathbf{B}$`. Definiendo la matriz diagonal de coeficientes unitarios de consumo `$\hat{\mathbf{f}}_t = \operatorname{diag}(F_{1t}/y_{1t}, F_{2t}/y_{2t})$`, el modelo BBK queda completamente especificado por las ecuaciones de circulación y de producción:

$$
\begin{align*}
(\mathbf{I} + \hat{\mathbf{g}}_t)\mathbf{B}\mathbf{p}_t + \hat{\mathbf{f}}_t \mathbf{p}_t &= \mathbf{p}_t \\tag{ec35-8} \\
(\mathbf{I} + \hat{\mathbf{r}}_t)\mathbf{B}\mathbf{p}_t &= \mathbf{p}_t \\tag{ec35-9}
\end{align*}
$$

Dados `$\hat{\mathbf{g}}_t$` y `$\hat{\mathbf{f}}_t$` exógenos, la ecuación (8) determina endógenamente los precios relativos `$\mathbf{p}_t$`, los cuales se sustituyen en (9) para obtener las tasas sectoriales de ganancia `$\hat{\mathbf{r}}_t$`.

### Ejemplo Numérico BBK (Ejemplo 16 de Bolaños)

Sobre la misma economía trigo-carbón de `(6)`:

- **Caso concreto con tasas distintas `($g_{1t}=25\%, g_{2t}=6\%$)`:** Resultan consumos `$F_{1t}=55.6$` y `$F_{2t}=9.78$` `($f_{1t}=0.1208, f_{2t}=0.163$)`, precio `$p_{21(t)}=6.784$` y rentabilidades desiguales `$r_{1t}=42.2\%$`, `$r_{2t}=26.6\%$`.
- **Caso concreto con tasas iguales `($g_{1t}=g_{2t}=20\%$)`:** Se logra equilibrio en la reproducción física, pero persiste el desequilibrio en rentabilidad `($r_{1t}=27.7\% \neq r_{2t}=42.8\%$)` porque la estructura inicial no está en buenas proporciones.
- **Caso homotético con tasas iguales `($g^*=20\%$)`:** Con la buena proporción `$8.31$`, los coeficientes de consumo se igualan `($f_1^*=f_2^*=0.10949$)`, el precio es `$p_{21}^*=7.3788$` y las tasas de ganancia se igualan en `$r^* = 34.7\%$`.

> **Intuición económica:** El modelo BBK demuestra que las tasas de acumulación `($g^*$)` y las tasas de ganancia `($r^*$)` no necesitan coincidir cuando hay consumo capitalista: `$g^* = 20\%$` es compatible con `$r^* = 34.7\%$`, rompiendo la identidad rígida de Torrens e integrando producción, distribución y crecimiento en un solo marco clásico.

> **Error común:** Suponer que igualar las tasas de crecimiento sectoriales `($g_1 = g_2$)` basta para alcanzar el equilibrio clásico de precios. El modelo BBK prueba que si el sistema físico concreto no está en las "buenas proporciones" homotéticas, incluso con `$g_1 = g_2$` las tasas de ganancia sectoriales seguirán siendo distintas `($r_1 \neq r_2$)`.

### Simulación Matricial Torrens–BBK en Python (`numpy`)

```python
import numpy as np

B = np.array([[0.56, 0.04],
              [2.40, 0.20]])
B_inv = np.linalg.inv(B)

# Trayectoria dinámica de cantidades y_{t+1} = y_t B^{-1}
y = np.array([500.0, 50.0])
for t in range(5):
    print(f"t={t}: y={np.round(y, 2)}, razón y1/y2={y[0]/y[1]:.3f}")
    y = y @ B_inv
```

## Mini-glosario

- **Precios de reproducción:** Precios relativos que garantizan simultáneamente la reposición de los insumos y la expansión productiva a las tasas de acumulación vigentes.
- **Posición natural (Torrens):** Estado de equilibrio dinámico en el cual la economía posee buenas proporciones y crece indefinidamente a una tasa uniforme `$g^* = r^*$`.
- **Modelo BBK:** Formulación contemporánea de precios de reproducción que incorpora consumo improductivo de los capitalistas y tasas de acumulación exógenas.
- **Buenas proporciones:** Vector propio a izquierda de la matriz sociotécnica `$\mathbf{B}$` que iguala las tasas físicas de excedente en todos los sectores.

> **Siguiente paso:** Has completado las ocho clases magistrales del curso de Economía Clásica. Pon a prueba tu dominio algebraico y conceptual resolviendo la **Práctica 1** (sistemas matriciales y Ricardo) y la **Práctica 2** (Sraffa, MCP, gravitación y reproducción).
