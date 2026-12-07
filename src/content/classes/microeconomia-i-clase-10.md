---
title: "Clase 10: Descomposición de Slutsky y Hicks y Ley de la Demanda"
course: "microeconomia-i"
order: 10
classType: "clase"
description: "Separación del efecto sustitución y efecto ingreso por Slutsky y Hicks, bienes normales, inferiores y Giffen, y Ecuación de Slutsky."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Efecto sustitución", "Efecto ingreso", "Bien Giffen", "Ecuación de Slutsky"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-09"
interactive: true
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 09](/cursos/microeconomia-i/microeconomia-i-clase-09) clasificamos los bienes según su respuesta al ingreso y al precio. Cuando cambia $p_1$, ocurren dos fenómenos a la vez: cambia el precio relativo y cambia el poder adquisitivo real.

La descomposición de Eugen Slutsky y John Hicks separa ambos mecanismos para demostrar cuándo se cumple la **Ley de la Demanda** y en qué condiciones extremas aparece un bien Giffen (Slutsky, 1915; Hicks, 1956).

## Definición de Variables y Supuestos

- $A = (x_1^A, x_2^A)$: cesta óptima inicial bajo $(p_1, p_2, W)$ con utilidad $U_0$.
- $C = (x_1^C, x_2^C)$: cesta óptima final tras bajar el precio a $p_1' < p_1$, con utilidad $U_1$.
- $B_S, B_H$: cestas intermedias compensadas bajo el criterio de Slutsky y de Hicks respectivamente.
- $ES, EI$: efecto sustitución y efecto ingreso ($\Delta x_1 = ES + EI$).

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Compensación de Slutsky frente a Compensación de Hicks

| Criterio de compensación | Nivel que se mantiene constante | Ingreso compensado | Ventaja principal |
| :--- | :--- | :--- | :--- |
| **Slutsky** | Poder adquisitivo para comprar $A$ | $W' = p_1' x_1^A + p_2 x_2^A$ | Observable sin conocer $U$ |
| **Hicks** | Nivel de utilidad inicial $U_0$ | $\hat{W} = e(p_1', p_2, U_0)$ | Exacto en bienestar; usa $x^h$ |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/slutsky-vs-hicks-light.svg" alt="Descomposición comparada ante caída de p1 de 2 a 1: cesta inicial A(3,6), Slutsky Bs(4.5,4.5), Hicks Bh(4.24,4.24) y final C(6,6)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/slutsky-vs-hicks-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comparación geométrica de los puntos intermedios de Slutsky (Bs) y Hicks (Bh).</figcaption>
</figure>

#### Ejemplo resuelto 1: Cálculo numérico de Slutsky y Hicks

Sea $U(x_1, x_2) = x_1 x_2$, con $W = 12$, $p_1 = 2$, $p_2 = 1$. El precio $p_1$ cae a $p_1' = 1$.
1. **Inicial ($A$):** $x_1^A = \frac{12}{2(2)} = 3$, $x_2^A = \frac{12}{2(1)} = 6$, $U_0 = 18$.
2. **Final ($C$):** $x_1^C = \frac{12}{2(1)} = 6$, $x_2^C = 6$, $U_1 = 36$. Efecto total: $\Delta x_1 = 6 - 3 = +3$.
3. **Slutsky ($B_S$):** $W' = 1(3) + 1(6) = 9$. Con $W' = 9$ y $p_1' = 1$: $x_1^{B_S} = \frac{9}{2(1)} = 4.5$. Luego $ES_S = 4.5 - 3 = +1.5$ y $EI_S = 6 - 4.5 = +1.5$.
4. **Hicks ($B_H$):** Con $U_0 = 18$ y $p_1' = p_2 = 1$, minimizar $x_1 + x_2$ sujeto a $x_1 x_2 = 18$ da $x_1^{B_H} = \sqrt{18} \approx 4.24$. Luego $ES_H \approx +1.24$ y $EI_H \approx +1.76$.

> **Intuición económica:** Slutsky deja al consumidor con dinero suficiente para seguir comprando exactamente la cesta $A$; como los precios cambiaron, reasignar hacia el bien abaratado le permite alcanzar una utilidad ligeramente mayor a $U_0$ ($B_S$ está por encima de $B_H$).

### Paso 2: Bienes Normales, Inferiores y Paradoja de Giffen

El efecto sustitución siempre tiene signo opuesto al cambio de precio ($\Delta x_1^s / \Delta p_1 \le 0$). La clasificación depende del efecto ingreso (Varian, 2014):
- **Bien normal ($EI > 0$ al bajar $p_1$):** $ES$ y $EI$ se refuerzan ($\Delta x_1 > 0$).
- **Bien inferior no-Giffen ($EI < 0$, $|EI| < |ES|$):** el efecto sustitución domina ($\Delta x_1 > 0$, demanda decreciente).
- **Bien Giffen ($EI < 0$, $|EI| > |ES|$):** el efecto ingreso negativo revierte al efecto sustitución ($\Delta x_1 < 0$, demanda con pendiente positiva).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/slutsky-normal-y-giffen-light.svg" alt="Panel doble: bien normal a la izquierda con ES y EI positivos; bien Giffen a la derecha donde EI negativo supera a ES." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/slutsky-normal-y-giffen-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición de Slutsky para un bien normal (izquierda) frente a un bien Giffen (derecha).</figcaption>
</figure>

### Paso 3: Ecuación de Slutsky y Casos Extremos

Derivando $x_1^h(p, U_0) = x_1^*(p, e(p, U_0))$ respecto a $p_1$ y aplicando el Lema de Shephard se obtiene la **Ecuación de Slutsky** (Nicholson & Snyder, 2018):

$$
\frac{\partial x_1^*}{\partial p_1} = \frac{\partial x_1^h}{\partial p_1} - x_1^* \frac{\partial x_1^*}{\partial W} \tag{MIC1-10.1}
$$

- **Leontief:** $ES = 0$ (no hay sustitución en el vértice); todo el ajuste es efecto ingreso.
- **Cuasilineal (interior):** $EI = 0$ sobre $x_1$; Slutsky y Hicks coinciden con el efecto total.

> **Intuición económica:** Si el Estado grava un bien y devuelve íntegramente lo recaudado ($T = t x_1'$) como transferencia fija, el consumidor empeora respecto a la situación sin impuesto porque la distorsión de precios relativos sigue generando un efecto sustitución ineficiente.

> **Error común:** Creer que todo bien inferior es Giffen. Todo bien Giffen es necesariamente inferior, pero casi todos los bienes inferiores tienen un efecto sustitución mayor que su efecto ingreso y cumplen la Ley de la Demanda.

> **Advertencia metodológica:** En el cálculo de Slutsky, usa siempre la cesta **inicial** $A$ para calcular el ingreso compensado $W' = p_1' x_1^A + p_2 x_2^A$, nunca la cesta final $C$.

## Exploración Interactiva en Vivo

Laboratorio interactivo: ajusta los precios $(p_1, p_1')$ y la renta para observar en tiempo real el pivote de Slutsky, la tangencia de Hicks y los desplazamientos $ES$ y $EI$ (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=slutsky-consumidor)):

<eco-lab model="slutsky-consumidor" layout="3"></eco-lab>

## Mini-glosario

- **Efecto sustitución:** Cambio en la cantidad demandada ante una variación del precio relativo manteniendo constante la utilidad (Hicks) o el poder adquisitivo inicial (Slutsky).
- **Efecto ingreso:** Cambio en la cantidad demandada atribuible exclusivamente a la variación del poder adquisitivo real.
- **Bien Giffen:** Bien fuertemente inferior cuya demanda aumenta al subir su precio porque $|EI| > |ES|$.
- **Utilidad:** Nivel de bienestar que permanece fijo a lo largo de la compensación de Hicks.

> **Siguiente paso:** En la [Clase 11: Preferencias Reveladas e Índices de Bienestar](/cursos/microeconomia-i/microeconomia-i-clase-11) comprobamos la racionalidad del consumidor sin observar su función de utilidad mediante WARP, SARP e índices de precios.
