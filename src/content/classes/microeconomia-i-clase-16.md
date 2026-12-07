---
title: "Clase 16: Curvas de Costos a Corto y Largo Plazo y Envolvente"
course: "microeconomia-i"
order: 17
classType: "clase"
description: "Costos fijos, variables, medios y marginales a corto plazo, área bajo CMg, rendimientos a escala, envolvente LP y asignación entre dos plantas."
math: true
unit: "Unidad 3: Teoría del Productor"
conceptos: ["Costo marginal", "Costo medio", "Envolvente de costos", "Asignación multi-planta"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-15"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 15](/cursos/microeconomia-i/microeconomia-i-clase-15) derivamos la función de costo mínimo $C(w, r, q)$. Ahora fijamos los precios $(w, r)$ para estudiar las curvas de costos en función de la cantidad producida $q$ y conectar el corto con el largo plazo.

La geometría de estas curvas —y en especial la envolvente inferior de largo plazo— determina la escala mínima eficiente de una firma y su curva de oferta (Varian, 2014; Nicholson & Snyder, 2018).

## Definición de Variables y Supuestos

- $CF = r\bar{K}$ y $CV(q) = wL(q, \bar{K})$: costo fijo y costo variable a corto plazo.
- $CFMe = \frac{CF}{q}$, $CVMe = \frac{CV(q)}{q}$, $CMe_{CP} = \frac{CT_{CP}}{q}$: costos unitarios medios.
- $CMg_{CP} = \frac{dCT_{CP}}{dq} = \frac{dCV}{dq}$: costo marginal de corto plazo.
- $CMe_{LP}(q) = \frac{C(w, r, q)}{q}$: costo medio de largo plazo (envolvente).

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Costos a Corto Plazo y Área bajo el Costo Marginal

Dado $CT_{CP}(q) = CF + CV(q)$, el costo marginal corta exactamente por sus respectivos puntos mínimos a $CVMe$ y $CMe_{CP}$. Además, por el Teorema Fundamental del Cálculo, el área bajo $CMg_{CP}$ recupera el costo variable:

$$
\int_0^q CMg_{CP}(z)\,dz = CV(q) \tag{MIC1-16.1}
$$

#### Ejemplo resuelto 1: Mínimos de $CVMe$ y $CMe_{CP}$

Sea $CT(q) = 32 + 12q - 2q^2 + 0.2q^3$.
1. **Curvas unitarias:** $CVMe(q) = 12 - 2q + 0.2q^2$ y $CMg(q) = 12 - 4q + 0.6q^2$.
2. **Mínimo de $CVMe$:** $\frac{dCVMe}{dq} = -2 + 0.4q = 0 \implies q = 5$, donde $CVMe(5) = 7$ y $CMg(5) = 12 - 20 + 15 = 7$.

### Paso 2: Envolvente de Largo Plazo y Rendimientos a Escala

En el largo plazo no hay costos fijos ($CT_{LP}(0) = 0$) y la forma de $CMe_{LP}$ refleja los rendimientos a escala: plana bajo RCE, decreciente bajo economías de escala ($CMg_{LP} < CMe_{LP}$) y creciente bajo deseconomías ($CMg_{LP} > CMe_{LP}$). Como $CT_{LP}(q) \le CT_{CP}(q, K)$ para cualquier planta fija $K$, $CMe_{LP}$ es la **envolvente inferior** de todas las curvas $CMe_{CP}$:

$$
CMe_{LP}(q_0) = CMe_{CP}\bigl(q_0, K^*(q_0)\bigr), \qquad CMg_{LP}(q_0) = CMg_{CP}\bigl(q_0, K^*(q_0)\bigr) \tag{MIC1-16.2}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/costos-cp-y-envolvente-lp-light.svg" alt="Panel doble: curvas de costo medio, variable medio y marginal a corto plazo a la izquierda y envolvente inferior CMeLP tangente a tres plantas CMeCP a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/costos-cp-y-envolvente-lp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: curvas unitarias de corto plazo (izquierda) y envolvente de largo plazo (derecha).</figcaption>
</figure>

> **Intuición económica:** En el tramo de economías de escala, la tangencia entre $CMe_{LP}$ y $CMe_{CP}$ ocurre a la izquierda del mínimo de la planta de corto plazo: conviene operar una planta ligeramente más grande por debajo de su mínimo técnico para aprovechar menores costos a largo plazo.

### Paso 3: Asignación Óptima entre Dos Plantas

Si una firma produce $Q = q_1 + q_2$ repartida entre dos plantas con costos $C_1(q_1)$ y $C_2(q_2)$, minimizar $C_1(q_1) + C_2(q_2)$ sujeto a $q_1 + q_2 = Q$ exige igualar sus costos marginales (**suma horizontal** de $CMg_1$ y $CMg_2$): $CMg_1(q_1) = CMg_2(q_2)$ (Varian, 2014).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/asignacion-dos-plantas-light.svg" alt="Suma horizontal de CMg1 = 2 + 2q1 y CMg2 = 4 + q2 para asignar Q = 10 con q1*=4 y q2*=6 al costo marginal común de 10." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/asignacion-dos-plantas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: asignación óptima entre dos plantas mediante suma horizontal de costos marginales.</figcaption>
</figure>

#### Ejemplo resuelto 2: Reparto de producción entre dos plantas

Con $CMg_1 = 2 + 2q_1$ y $CMg_2 = 4 + q_2$, produzca $Q = 10$ unidades al menor costo.
1. Igualamos costos marginales: $2 + 2q_1 = 4 + q_2 \implies q_2 = 2q_1 - 2$.
2. Sustituimos en $q_1 + q_2 = 10$: $q_1 + (2q_1 - 2) = 10 \implies 3q_1 = 12 \implies q_1^* = 4$ y $q_2^* = 6$, con $CMg_1 = CMg_2 = 10$.

| Horizonte o caso | Costo fijo | Relación $CMe$ y $CMg$ | Propiedad clave |
| :--- | :--- | :--- | :--- |
| **Corto plazo** | $CF > 0$ | $CMg_{CP}$ corta mínimos de $CVMe, CMe_{CP}$ | $\int_0^q CMg\,dz = CV(q)$ |
| **Largo plazo** | $CF = 0$ | $CMe_{LP}$ envuelve por debajo a $CMe_{CP}$ | Tangencia en tramo decreciente/creciente |
| **Dos plantas** | Según horizonte | $CMg_1(q_1) = CMg_2(q_2)$ | Suma horizontal de $CMg$ |

> **Intuición económica:** Si una planta tiene un costo marginal menor que la otra, trasladar una unidad hacia la planta más barata reduce el costo total sin cambiar la producción agregada $Q$.

> **Error común:** Creer que $CMe_{LP}$ une los puntos mínimos de todas las curvas $CMe_{CP}$. Solo coincide con el mínimo de $CMe_{CP}$ en el mínimo global de $CMe_{LP}$ (escala mínima eficiente).

> **Advertencia metodológica:** En asignación entre dos plantas, si el nivel requerido $Q$ es muy pequeño y el costo marginal inicial de la planta 2 supera al de la planta 1 en todo el rango factible, la solución es de esquina ($q_2^* = 0$ y $q_1^* = Q$).

## Mini-glosario

- **Costo hundido:** Gasto pasado irreversible que no cambia con decisiones presentes.
- **Costo marginal:** Costo adicional de producir una unidad extra de producto ($dCT/dq$).
- **Envolvente de costos:** Contorno inferior formado por las tangencias con las curvas de costo medio de corto plazo.
- **Equilibrio:** Reparto óptimo entre plantas donde ningún traslado de producción reduce el costo total.

> **Siguiente paso:** En la [Clase 17: Maximización del Beneficio, Hotelling y Demanda de Factores](/cursos/microeconomia-i/microeconomia-i-clase-17) cerramos la Unidad 3 eligiendo el nivel óptimo de producción y contratación de insumos.
