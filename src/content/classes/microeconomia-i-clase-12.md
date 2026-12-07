---
title: "Clase 12: Elección Intertemporal y Medidas de Bienestar (EC, VC, VE)"
course: "microeconomia-i"
order: 12
classType: "clase"
description: "Consumo intertemporal, tasa de interés real e inflación, prestamistas vs prestatarios, valor presente y comparación de EC, VC y VE."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Elección intertemporal", "Tasa real de Fisher", "Variación compensatoria", "Variación equivalente"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-11"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 11](/cursos/microeconomia-i/microeconomia-i-clase-11) estudiamos las dotaciones físicas y el tiempo. Ahora cerramos la **Unidad 2** trasladando ese marco a decisiones entre presente y futuro (ahorro y crédito) y midiendo en dinero las ganancias o pérdidas de bienestar ante cambios de precios.

Estas herramientas permiten evaluar desde el impacto de una reforma tributaria o arancelaria sobre los hogares hasta la rentabilidad de proyectos mediante el Valor Actual Neto (Varian, 2014; Mas-Colell et al., 1995).

## Definición de Variables y Supuestos

- $(m_1, m_2)$ y $(c_1, c_2)$: dotaciones de ingreso y consumos en periodo presente ($1$) y futuro ($2$).
- $r, \pi, \rho$: tasa de interés nominal, tasa de inflación y tasa de interés real.
- $\Delta EC$: variación del Excedente del Consumidor (área bajo demanda marshalliana).
- $VC, VE$: Variación Compensatoria y Variación Equivalente (áreas bajo demandas hicksianas).

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Restricción Intertemporal, Prestamistas, Prestatarios y Fisher

Con tasa nominal $r$, la restricción presupuestaria intertemporal en valor presente (pendiente $-(1+r)$ pasando por $(m_1, m_2)$) es:

$$
c_1 + \frac{c_2}{1 + r} = m_1 + \frac{m_2}{1 + r} \tag{MIC1-12.1}
$$

- Si $c_1^* < m_1$: el hogar ahorra y es **prestamista** (mejora si sube $r$).
- Si $c_1^* > m_1$: el hogar se endeuda y es **prestatario** (mejora si baja $r$).

Con inflación $\pi$, la tasa de interés real $\rho$ obedece la **ecuación de Fisher**: $1 + \rho = \frac{1 + r}{1 + \pi} \implies \rho = \frac{r - \pi}{1 + \pi} \approx r - \pi$. Un flujo futuro $(M_0, \dots, M_T)$ se valora por su $VAN = \sum_{t=0}^T \frac{M_t}{(1+r)^t}$, y una perpetuidad de cupón $C$ vale $VP = C/r$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/eleccion-intertemporal-light.svg" alt="Restricción intertemporal pasando por la dotación (50, 55), distinguiendo zona de prestamista (c1 < m1) y prestatario (c1 > m1) y rotación al subir r." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/eleccion-intertemporal-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: elección intertemporal con dotación de ingresos y efecto de un alza en la tasa de interés.</figcaption>
</figure>

#### Ejemplo resuelto 1: Óptimo intertemporal y tasa real

Un hogar con $U(c_1, c_2) = \ln c_1 + 0.9 \ln c_2$ tiene dotación $m_1 = 50, m_2 = 55$ y enfrenta $r = 0.10$.
1. **Riqueza en valor presente:** $W_{VP} = 50 + \frac{55}{1.10} = 100$.
2. **Demandas óptimas** (Cobb-Douglas con $\alpha = 1, \beta = 0.9$ y precios $1$ y $\frac{1}{1.1}$):
   $$
   c_1^* = \frac{1}{1.9}(100) \approx 52.63 > 50, \qquad c_2^* = \frac{0.9}{1.9}(100)(1.10) \approx 52.11
   $$
   Como $c_1^* > m_1$, el hogar es **prestatario** de $2.63$ unidades en el periodo $1$.

### Paso 2: Excedente del Consumidor, $VC$ y $VE$

Cuando el precio cambia de $p_1^0$ a $p_1^1$ (con utilidades $U_0 = v(p^0, W)$ y $U_1 = v(p^1, W)$):

| Medida de bienestar | Definición formal | Curva asociada | Relación con caída de $p_1$ (bien normal) |
| :--- | :--- | :--- | :--- |
| **$\Delta EC$** | Área izquierda de $x_1^*(p_1, W)$ | Marshalliana | Intermedia: $|VC| < |\Delta EC| < |VE|$ |
| **Variación Compensatoria ($VC$)** | $W - e(p^1, U_0)$ | Hicksiana en $U_0$ | Menor en magnitud ($|VC|$) |
| **Variación Equivalente ($VE$)** | $e(p^0, U_1) - W$ | Hicksiana en $U_1$ | Mayor en magnitud ($|VE|$) |

Cuando el precio **sube** ($p_1^1 > p_1^0$) en un bien normal, el orden se invierte ($|VE| < |\Delta EC| < |VC|$). Si las preferencias son **cuasilineales**, $EI = 0$ y las tres medidas coinciden exactamente: $VC = \Delta EC = VE$.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/excedente-vc-ve-light.svg" alt="Demanda marshalliana flanqueada por las dos demandas hicksianas en U0 y U1 con el área sombreada de ΔEC entre p0=5 y p1=2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/excedente-vc-ve-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comparación geométrica de VC, ΔEC y VE ante una caída de precio.</figcaption>
</figure>

#### Ejemplo resuelto 2: Cálculo exacto de $VC$ y $VE$ en Cobb-Douglas

Con $U = x_1^{0.5} x_2^{0.5}$, $W = 100$, $p_2 = 1$, el precio $p_1$ cae de $p_1^0 = 4$ a $p_1^1 = 1$. Sabemos que $e(p_1, p_2, U) = 2U\sqrt{p_1 p_2}$ y $v(p_1, p_2, W) = \frac{W}{2\sqrt{p_1 p_2}}$.
1. **Utilidades:** $U_0 = \frac{100}{2\sqrt{4}} = 25$ y $U_1 = \frac{100}{2\sqrt{1}} = 50$.
2. **Variación Compensatoria ($VC$):** $e(1, 1, 25) = 2(25)(1) = 50 \implies VC = 100 - 50 = 50$.
3. **Variación Equivalente ($VE$):** $e(4, 1, 50) = 2(50)\sqrt{4} = 200 \implies VE = 200 - 100 = 100$.
   En efecto, $VC = 50 < \Delta EC < VE = 100$.

> **Intuición económica:** La $VC$ responde cuánto dinero habría que quitarle al consumidor *después* del cambio para dejarlo en $U_0$, mientras que la $VE$ mide cuánto dinero adicional habría que darle *antes* del cambio para que alcance $U_1$ sin bajar el precio.

> **Intuición económica:** En evaluación de proyectos públicos, la $VE$ tiene una ventaja clave sobre la $VC$: usa siempre los precios iniciales $p^0$ como referencia común cuando se comparan varias políticas alternativas.

> **Error común:** Calcular $\Delta EC$ suponiendo que la demanda marshalliana mantiene la utilidad constante. La demanda marshalliana mezcla sustitución e ingreso; solo las demandas hicksianas mantienen fija la utilidad y producen medidas exactas de bienestar ($VC$ y $VE$).

> **Advertencia metodológica:** Al aplicar la ecuación de Fisher con inflación alta, evita usar la aproximación lineal $\rho \approx r - \pi$ y utiliza la fórmula exacta $\rho = \frac{r - \pi}{1 + \pi}$.

## Mini-glosario

- **Valor presente:** Equivalente monetario actual de un flujo futuro descontado a la tasa $(1+r)^t$.
- **Variación compensatoria:** Ajuste de ingreso tras un cambio de precio para devolver al agente a su utilidad inicial $U_0$.
- **Variación equivalente:** Ajuste de ingreso a precios iniciales para lograr la utilidad final $U_1$.
- **Utilidad:** Nivel de bienestar que permanece constante en las medidas compensadas $VC$ y $VE$.

> **Siguiente paso:** Antes de pasar a la Unidad 3 (Teoría del Productor), consolida todo el bloque del consumidor en la [Práctica 01: Consumidor, Dualidad, Slutsky y Bienestar](/cursos/microeconomia-i/microeconomia-i-practica-01) o inicia directamente la [Clase 13: Función de Producción a Corto Plazo](/cursos/microeconomia-i/microeconomia-i-clase-13).
