---
title: "Clase 04: Restricciones No Lineales, Impuestos y Tarifas"
course: "microeconomia-i"
order: 4
classType: "clase"
description: "Impuestos específicos, ad valorem y de suma fija, racionamiento, subsidios en especie (cupones) y tarifas escalonadas por tramos."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Impuesto específico", "Impuesto ad valorem", "Subsidio en especie", "Tarifas por tramos"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-03"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 03](/cursos/microeconomia-i/microeconomia-i-clase-03) construimos la recta presupuestaria lineal bajo precios constantes. Sin embargo, los hogares enfrentan impuestos, racionamientos, cupones y tarifas escalonadas de servicios públicos que quiebran esa linealidad.

Comprender cómo la política fiscal y los esquemas tarifarios deforman el conjunto presupuestario permite predecir cambios en el consumo, comparar la eficiencia entre impuestos y transferencias, y resolver problemas reales de tarifas eléctricas o telefónicas (Varian, 2014).

## Definición de Variables y Supuestos

- $t > 0$: impuesto específico por unidad física de $x_1$.
- $\tau \in (0, 1)$: tasa de impuesto *ad valorem* sobre el precio de $x_1$ (por ejemplo, IVA).
- $T > 0$: impuesto de suma fija independiente del consumo.
- $\bar{x}_1 > 0$: cuota máxima de racionamiento, monto de cupón gratuito o umbral entre tramos tarifarios.
- $p_1' \ne p_1$: precio marginal en el segundo tramo de una tarifa escalonada.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Impuestos Específicos, *Ad Valorem* y de Suma Fija

| Instrumento fiscal | Nueva ecuación presupuestaria | Efecto sobre pendiente | Efecto sobre bienestar (a igual recaudación) |
| :--- | :--- | :--- | :--- |
| **Impuesto específico ($t$)** | $(p_1 + t)x_1 + p_2 x_2 = W$ | Empina a $-\frac{p_1+t}{p_2}$ | Distorsiona precios relativos |
| **Impuesto *ad valorem* ($\tau$)** | $(1 + \tau)p_1 x_1 + p_2 x_2 = W$ | Empina a $-\frac{(1+\tau)p_1}{p_2}$ | Distorsiona precios relativos |
| **Impuesto suma fija ($T$)** | $p_1 x_1 + p_2 x_2 = W - T$ | Sin cambio ($-\frac{p_1}{p_2}$) | **Mayor utilidad** que $t$ o $\tau$ |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/impuestos-especifico-advalorem-sumafija-light.svg" alt="Comparación entre impuesto específico/ad valorem (óptimo Et=(3,6) con U=18) e impuesto de suma fija de igual recaudación (óptimo ESF=(4.5,4.5) con U=20.25)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/impuestos-especifico-advalorem-sumafija-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: superioridad en bienestar del impuesto de suma fija frente a impuestos distorsivos a igual recaudación.</figcaption>
</figure>

#### Ejemplo resuelto 1: Comparación a igual recaudación

Un consumidor con $U(x_1, x_2) = x_1 x_2$, $W = 12$ y $p_1 = p_2 = 1$ enfrenta un impuesto específico $t = 1$ sobre $x_1$ (precio efectivo $p_1' = 2$).

1. **Con impuesto específico ($t = 1$):** elige $x_1^t = \frac{12}{2(2)} = 3$ y $x_2^t = \frac{12}{2(1)} = 6$. Su utilidad es $U_t = 3 \times 6 = 18$, y el Estado recauda $R = t x_1^t = 1 \times 3 = 3$.
2. **Con impuesto de suma fija equivalente ($T = R = 3$):** el ingreso neto baja a $W' = 12 - 3 = 9$ manteniendo $p_1 = p_2 = 1$. Elige $(4.5, 4.5)$ y alcanza $U_{SF} = 20.25 > 18$.

> **Intuición económica:** A igual recaudación, el impuesto específico encarece relativamente el bien 1 e induce al consumidor a sustituirlo ineficientemente; el impuesto de suma fija extrae la misma renta sin distorsionar precios relativos.

### Paso 2: Racionamiento y Subsidios en Especie (Cupones)

- **Racionamiento ($x_1 \le \bar{x}_1$):** impide consumir por encima de $\bar{x}_1$, recortando verticalmente el conjunto presupuestario.
- **Subsidio en especie (cupones de $\bar{x}_1$ unidades no revendibles):** el consumidor recibe $\bar{x}_1$ gratis, por lo que para $0 \le x_1 \le \bar{x}_1$ conserva todo su ingreso $W/p_2$ en el bien 2 (tramo horizontal). Para $x_1 > \bar{x}_1$ paga $p_1$ por unidad adicional (Varian, 2014):

$$
x_2 = \begin{cases}
\dfrac{W}{p_2}, & \text{si } 0 \le x_1 \le \bar{x}_1 \\
\dfrac{W + p_1 \bar{x}_1}{p_2} - \dfrac{p_1}{p_2} x_1, & \text{si } x_1 > \bar{x}_1
\end{cases} \tag{MIC1-4.1}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/restricciones-no-lineales-light.svg" alt="Panel triple: (a) racionamiento con corte vertical, (b) subsidio en especie con tramo horizontal, (c) descuento por bloques con quiebre no convexo." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/restricciones-no-lineales-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: restricciones presupuestarias quebradas por racionamiento, cupones y descuentos por volumen.</figcaption>
</figure>

### Paso 3: Tarifas por Tramos y Descuentos por Volumen

En servicios públicos con recargo por alto consumo ($p_1' > p_1$ para $x_1 > \bar{x}_1$), la recta se vuelve más empinada tras $\bar{x}_1$ (conjunto convexo). En descuentos por volumen ($p_1' < p_1$), la recta se aplana tras $\bar{x}_1$ (conjunto **no convexo**, donde pueden aparecer múltiples tangencias locales):

$$
p_1 \bar{x}_1 + p_1'(x_1 - \bar{x}_1) + p_2 x_2 = W \qquad (x_1 > \bar{x}_1) \tag{MIC1-4.2}
$$

#### Ejemplo resuelto 2: Factura eléctrica por tramos

Un hogar con $W = 100$ y $p_2 = 1$ paga $p_1 = 2$ por los primeros $\bar{x}_1 = 20\text{ kWh}$ y $p_1' = 4$ por cada kWh adicional.
- Si consume $x_1 \le 20$: $x_2 = 100 - 2x_1$ (en el quiebre $x_1 = 20$, queda $x_2 = 60$).
- Si consume $x_1 > 20$: ya gastó $2(20) = 40$, luego $40 + 4(x_1 - 20) + x_2 = 100 \implies x_2 = 140 - 4x_1$, con intercepto horizontal máximo en $x_1 = 35$.

> **Error común:** Multiplicar todo el consumo $x_1$ por el precio del último tramo ($4x_1$). Solo el excedente $(x_1 - \bar{x}_1)$ paga la tarifa marginal superior; las primeras $\bar{x}_1$ unidades siguen pagándose al precio base.

> **Advertencia metodológica:** Cuando una tarifa por bloques genera un conjunto presupuestario no convexo (descuentos por volumen o cargos fijos), las condiciones de primer orden no bastan: debes comparar directamente el nivel de utilidad en cada tramo candidato.

> **Intuición económica:** Un subsidio en especie (cupones) siempre es al menos tan malo como una transferencia en efectivo equivalente: si el hogar deseaba consumir menos de $\bar{x}_1$, el cupón lo obliga a sobreconsumir el bien subsidiado, alcanzando menor utilidad que con efectivo.

## Mini-glosario

- **Racionamiento:** Límite físico máximo sobre la cantidad adquirible de un bien.
- **Subsidio en especie:** Entrega gratuita de una cantidad fija de un bien no revendible, generando un tramo horizontal en la frontera presupuestaria.
- **Impuesto específico:** Tributo monetario fijo por unidad física vendida o comprada.
- **Utilidad:** Medida ordinal del bienestar usada para comparar si una política fiscal perjudica menos al consumidor a igual recaudación.

> **Siguiente paso:** En la [Clase 05: Preferencias, Axiomas, Curvas de Indiferencia y TMS](/cursos/microeconomia-i/microeconomia-i-clase-05) modelamos el ordenamiento subjetivo de las cestas y su geometría en el plano.
