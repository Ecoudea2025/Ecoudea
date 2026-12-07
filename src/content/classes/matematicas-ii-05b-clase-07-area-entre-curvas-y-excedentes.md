---
title: "Clase 05B: Área entre Curvas y Excedentes Económicos"
course: "matematicas-ii"
order: 7
classType: "clase"
description: "Cálculo de áreas entre gráficas integrando respecto a x o respecto a y, regiones con múltiples cruces, y excedente del consumidor (EC) y del productor (EP)."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-05a"
math: true
interactive: true
unit: "Unidad 2: La Integral Definida"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con el Primer TFC demostrado en la [Clase 05A](/cursos/matematicas-ii/matematicas-ii-05a-clase-06-teorema-fundamental-y-sustitucion), ahora cerramos la Unidad 2 midiendo áreas encerradas entre dos funciones cualesquiera y cuantificando el bienestar agregado de compradores y vendedores en un mercado competitivo (Zill y Wright, Sec. 6.2).

## Definición de Variables y Supuestos

- `$f(x) \ge g(x)$`: curva superior y curva inferior sobre `$[a, b]$` para franjas verticales `$\Delta x$`.
- `$u(y) \ge v(y)$`: curva derecha y curva izquierda sobre `$[c, d]$` para franjas horizontales `$\Delta y$`.
- `$p = D(q)$` y `$p = S(q)$`: curvas inversas de demanda y oferta que se cruzan en el equilibrio `$(q^*, p^*)$`.

## Desarrollo Analítico y Visual

### Paso 1: Área Integrando Respecto a `$x$` y Respecto a `$y$`

La altura de un rectángulo diferencial vertical entre dos curvas es siempre `$\text{superior} - \text{inferior}$`, sin importar si las curvas pasan por debajo del eje `$x$` (los signos negativos se cancelan al restar). Si dos curvas se cruzan en un punto interior `$c \in (a, b)$`, la integral debe dividirse en `$[a, c]$` y `$[c, b]$` para mantener siempre positivo el integrando `$|f(x) - g(x)|$`.

Cuando una región tiene una frontera izquierda y derecha claramente definidas por funciones de `$y$` (como `$x = u(y)$` y `$x = v(y)$`), integrar respecto a `$y$` evita partir la región en múltiples subintervalos:

$$
A = \int_a^b \left[f_{\text{sup}}(x) - g_{\text{inf}}(x)\right]dx, \qquad A = \int_c^d \left[u_{\text{der}}(y) - v_{\text{izq}}(y)\right]dy \tag{m2-05b-1}
$$

**Ejemplo resuelto paso a paso (integración respecto a `$y$`):**
Calculemos el área de la región encerrada por la parábola `$x = 1 - y^2$` y la recta `$x = y - 1$`.

1. **Hallamos los puntos de corte** igualando `$x$`:
   $$
   1 - y^2 = y - 1 \implies y^2 + y - 2 = 0 \implies (y + 2)(y - 1) = 0 \implies y = -2, \quad y = 1.
   $$

2. **Identificamos derecha e izquierda** evaluando en un punto interior, como `$y = 0$`: en la parábola `$x = 1$` y en la recta `$x = -1$`, luego `$1 - y^2 \ge y - 1$` en `$[-2, 1]$`.
3. **Integramos en `$y$`:**
   $$
   A = \int_{-2}^1 \left[(1 - y^2) - (y - 1)\right]dy = \int_{-2}^1 (2 - y - y^2)\,dy = \left[2y - \frac{y^2}{2} - \frac{y^3}{3}\right]_{-2}^1 = \left(2 - \frac{1}{2} - \frac{1}{3}\right) - \left(-4 - 2 + \frac{8}{3}\right) = \frac{9}{2}.
   $$

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 6.2.11). Región encerrada por la parábola `$x = 1 - y^2$` (derecha) y la recta `$x = y - 1$` (izquierda) entre `$y = -2$` y `$y = 1$`, destacando un rectángulo diferencial horizontal de espesor `$\Delta y$` y longitud `$(1 - y^2) - (y - 1)$`.

### Paso 2: Excedente del Consumidor (`$EC$`) y Excedente del Productor (`$EP$`)

En un mercado competitivo con equilibrio `$(q^*, p^*)$`, la curva de demanda `$D(q)$` indica la máxima disposición a pagar de cada comprador marginal, mientras que la curva de oferta `$S(q)$` refleja el costo marginal mínimo de cada productor.

$$
EC = \int_0^{q^*} \left[D(q) - p^*\right]dq, \qquad EP = \int_0^{q^*} \left[p^* - S(q)\right]dq \tag{m2-05b-2}
$$

**Ejemplo resuelto paso a paso (excedentes con curvas no lineales):**
Sean la demanda `$D(q) = 36 - q^2$` y la oferta `$S(q) = 6 + q^2$`. Calculemos `$(q^*, p^*)$`, `$EC$` y `$EP$`.

1. **Equilibrio de mercado:**
   $$
   36 - q^2 = 6 + q^2 \implies 2q^2 = 30 \implies q^2 = 15 \implies q^* = \sqrt{15} \approx 3.873, \qquad p^* = 36 - 15 = 21.
   $$

2. **Excedente del Consumidor (`$EC$`):**
   $$
   EC = \int_0^{\sqrt{15}} \left[(36 - q^2) - 21\right]dq = \int_0^{\sqrt{15}} (15 - q^2)\,dq = \left[15q - \frac{q^3}{3}\right]_0^{\sqrt{15}} = 15\sqrt{15} - \frac{15\sqrt{15}}{3} = 10\sqrt{15} \approx 38.73.
   $$

3. **Excedente del Productor (`$EP$`):**
   $$
   EP = \int_0^{\sqrt{15}} \left[21 - (6 + q^2)\right]dq = \int_0^{\sqrt{15}} (15 - q^2)\,dq = 10\sqrt{15} \approx 38.73.
   $$

> **Intuición económica:** La suma `$EC + EP$` representa el **bienestar social total** generado por el intercambio voluntario en el mercado. Si se introduce un impuesto unitario `$t$` o un control de precios, la reducción de `$EC + EP$` neta del recaudo fiscal mide exactamente la **pérdida irrecuperable de eficiencia**.

> **Error común:** Integrar hasta el punto de corte con el eje `$q$` en vez de hacerlo hasta la cantidad de equilibrio `$q^*$`, o restar al revés (`$S(q) - p^*$` dando un excedente negativo). Verifica siempre en un bosquejo que `$D(q) \ge p^* \ge S(q)$` en todo `$[0, q^*]$`.

> **Espacio para gráfica 2:** Curvas de demanda `$D(q)$` y oferta `$S(q)$` cortándose en `$(q^*, p^*)$`, con la región superior entre `$D(q)$` y `$p^*$` sombreada en azul (`$EC$`) y la región inferior entre `$p^*$` y `$S(q)$` sombreada en verde (`$EP$`).

### Simulador Interactivo: Excedentes del Consumidor y Productor

Explora en el tercer panel cómo un impuesto unitario $t$ desplaza la oferta, modifica el equilibrio $(Q^*, P^*)$ y redistribuye $EC$ y $EP$:

<eco-lab model="riemann-tfc-excedentes" layout="3"></eco-lab>

## Mini-glosario

- **Elemento diferencial horizontal (`$dy$`):** Rectángulo de altura `$\Delta y$` y ancho `$u_{\text{der}}(y) - v_{\text{izq}}(y)$` útil cuando las fronteras se despejan como funciones de `$y$`.
- **Excedente del consumidor (`$EC$`):** Ahorro agregado de los compradores cuya disposición a pagar supera el precio de equilibrio `$p^*$`.
- **Excedente del productor (`$EP$`):** Beneficio bruto adicional sobre costos variables recibido por los oferentes al vender al precio de equilibrio `$p^*$`.

> **Siguiente paso:** En la [Clase 06A: Integración de Logarítmicas y Exponenciales](/cursos/matematicas-ii/matematicas-ii-06a-clase-08-integracion-logaritmicas-y-exponenciales) iniciamos la Unidad 3 ampliando las técnicas de integración a funciones logarítmicas, exponenciales y racionales mediante división larga.
