---
title: "Práctica 03: Taller de Competencia Perfecta y Equilibrio Parcial"
course: "microeconomia-i"
order: 23
classType: "practica"
description: "Taller resuelto de Unidad 4: oferta a corto y largo plazo, subsidios con libre entrada, equilibrio parcial, impuestos y bienestar en Frijolandia."
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
math: true
---

Esta práctica final desarrolla con todo rigor algebraico los cinco problemas integrados del taller oficial de competencia perfecta y equilibrio parcial (`05_Oferta_Equilibrio_y_Competencia_Perfecta.pdf`) (Pindyck y Rubinfeld, 2013; Varian, 2014).

## Ejercicio 1: Empresa competitiva a corto y largo plazo

Una industria competitiva está conformada por empresas idénticas con función de costo total a corto plazo `$CT(q) = 16 + q^2$`. La demanda de mercado es `$Q^d(P) = 240 - 10 P$`.

**Se pide:** Halle la curva de oferta individual de corto plazo, el equilibrio de corto plazo si hay `$n = 20$` empresas, y el equilibrio de largo plazo con libre entrada y salida.

**Solución paso a paso:**
1. **Oferta individual de corto plazo:** De `$CT(q) = 16 + q^2$`, tenemos `$CF = 16$`, `$CV(q) = q^2$`, `$CVMe(q) = q$` y `$CMg(q) = 2 q$`. Como `$CMg \ge CVMe$` para todo `$q \ge 0$`, el punto de cierre es `$P = 0$` y la oferta individual es `$q(P) = P / 2$`.
2. **Equilibrio de corto plazo , `$n = 20$`:** La oferta de mercado es `$Q^s(P) = 20 (P/2) = 10 P$`. Igualando a la demanda:
   $$
   \begin{align*}
   240 - 10 P^* &= 10 P^* \implies P^* = 12, \qquad Q^* = 120
   \end{align*}
   $$
   Cada empresa produce `$q^* = 12/2 = 6$` y obtiene un beneficio `$\Pi_{CP} = 12(6) - (16 + 36) = 72 - 52 = +20 > 0$`.
3. **Equilibrio de largo plazo:** Los beneficios positivos atraen nuevas firmas hasta que `$P_{LP} = \min CMe$`. Minimizando `$CMe(q) = 16/q + q$` (o igualando `$CMg = CMe$` en este caso):
   $$
   \begin{align*}
   2 q_{LP} &= \frac{16}{q_{LP}} + q_{LP} \implies q_{LP}^2 = 16 \implies q_{LP}^* = 4
   \end{align*}
   $$
   El precio de largo plazo es `$P_{LP}^* = 2(4) = 8$`, la cantidad de mercado es `$Q_{LP}^* = 240 - 10(8) = 160$`, y el número de empresas se expande a `$n_{LP}^* = 160 / 4 = 40$`, con `$\Pi_{LP} = 0$`.

## Ejercicio 2: Subsidios vs. libre entrada en el mercado

Supóngase que en la industria de costos constantes del Ejercicio 1 , `$CMe_{\min} = 8$`, el Estado otorga un subsidio específico `$s = 2$` por unidad producida a las empresas.

**Se pide:** Analice cómo cambia el equilibrio de largo plazo y quién captura el beneficio del subsidio.

**Solución paso a paso:**
Con el subsidio `$s = 2$`, el costo medio neto por unidad cae en `$2$`: `$CMe_{\text{neto}}(q) = 16/q + q - 2$`. La escala eficiente sigue siendo `$q_{LP}^* = 4$`, pero el nuevo precio mínimo baja a `$P_{LP}' = 8 - 2 = 6$`. A ese precio, la demanda de mercado crece a `$Q_{LP}' = 240 - 10(6) = 180$`, entrando `$180 / 4 = 45$` empresas. Gracias a la libre entrada, las empresas siguen ganando beneficio económico cero y el 100% del subsidio se traslada al consumidor mediante la caída del precio de `$8$` a `$6$`.


Este resultado ilustra una lección central de economía pública en mercados competitivos de costos constantes: en el largo plazo, la libre entrada impide que las empresas retengan rentas extraordinarias derivadas de transferencias fiscales. Cualquier subsidio a la producción reduce el costo medio mínimo de la industria, expande la oferta agregada mediante el ingreso de nuevos competidores y termina beneficiando íntegramente a los consumidores en forma de precios más bajos y mayor volumen transado.

## Ejercicio 3: El mercado de chorizos (estática comparativa)

El mercado competitivo de chorizos tiene demanda `$Q^d = 100 - 2 P$` y oferta `$Q^s = 20 + 2 P$`.

**Se pide:** Determine el precio y la cantidad de equilibrio, calcule `$EC$` y `$EP$`, y evalúe qué ocurre si el gobierno impone un precio máximo `$P_{\max} = 15$`.

**Solución paso a paso:**
1. **Equilibrio competitivo:**
   $$
   \begin{align*}
   100 - 2 P^* &= 20 + 2 P^* \implies 4 P^* = 80 \implies P^* = 20, \qquad Q^* = 60
   \end{align*}
   $$

2. **Excedentes:** El intercepto de demanda es `$P_D(0) = 50$` y el de oferta es `$P_S(0) = -10$` (o corte en `$Q=20$` para `$P=0$`, aquí integrando sobre `$P \ge 0$`, `$P_D(60)=20$` en este caso):
   - `$EC = \frac{(50 - 20) \cdot 60}{2} = 900$`.
   - En `$Q = 60$`, `$EP$` sobre la curva `$P = Q/2 - 10$` (truncada en `$P=0$` cuando `$Q=20$` en este caso): el trapecio entre `$Q=0$` , `$P=0$`, y `$Q=60$` , `$P=20$`, es `$EP = 20(20) + \frac{20(40)}{2} = 800$`.
3. **Precio máximo `$P_{\max} = 15$`:** La cantidad ofrecida cae a `$Q_s = 20 + 2(15) = 50$`, mientras la demandada sube a `$Q_d = 100 - 2(15) = 70$`, creando una escasez de `$20$` chorizos. En `$Q_s = 50$`, el precio de demanda es `$P_D(50) = 50 - 25 = 25$`, generando una pérdida irrecuperable de eficiencia `$PIE = \frac{(25 - 15)(60 - 50)}{2} = 50$`.

## Ejercicio 4: La sociedad del chicharrón (incidencia de impuestos)

En un mercado competitivo de chicharrón, la demanda es `$P_D = 120 - 1{,}5 Q$` y la oferta es `$P_O = 20 + 0{,}5 Q$`. Se establece un impuesto específico de `$t = 20$` por kilogramo.

**Se pide:** Calcule el equilibrio inicial, el equilibrio con impuesto , `$Q_t, P_D, P_O$`, la recaudación fiscal, la incidencia sobre cada lado del mercado y la `$PIE$`.

**Solución paso a paso:**
1. **Equilibrio sin impuesto:**
   $$
   \begin{align*}
   120 - 1{,}5 Q^* &= 20 + 0{,}5 Q^* \implies 2 Q^* = 100 \implies Q^* = 50, \qquad P^* = 45
   \end{align*}
   $$

2. **Equilibrio con impuesto `$t = 20$`:** Aplicamos la cuña `$P_D - P_O = 20$`:
   $$
   \begin{align*}
   (120 - 1{,}5 Q_t) - (20 + 0{,}5 Q_t) &= 20 \implies 100 - 2 Q_t = 20 \implies Q_t = 40
   \end{align*}
   $$

3. **Precios y bienestar:**
   - `$P_D = 120 - 1{,}5(40) = 60$` (sube `$15$`: el consumidor asume el `$75\%$` de la carga).
   - `$P_O = 20 + 0{,}5(40) = 40$` (cae `$5$`: el productor asume el `$25\%$` de la carga).
   - Recaudación fiscal: `$T = 20 \cdot 40 = 800$`.
   - Pérdida Irrecuperable de Eficiencia: `$PIE = \frac{1}{2} (20)(50 - 40) = 100$`.

## Ejercicio 5: Frijolandia (comercio internacional y arancel)

La economía de Frijolandia tiene demanda doméstica de frijol `$Q^d = 200 - 2 P$` y oferta doméstica `$Q^s = 20 + P$`. El precio internacional en libre comercio es `$P_W = 40$` (menor al precio de autarquía).

**Se pide:** Determine el equilibrio de autarquía, las importaciones en libre comercio y el efecto sobre bienestar y recaudo si se impone un arancel específico de `$t = 10$` (llevando el precio interno a `$P' = 50$` en este caso).

**Solución paso a paso:**
1. **Autarquía:** `$200 - 2 P_A = 20 + P_A \implies 3 P_A = 180 \implies P_A = 60$`, `$Q_A = 80$`.
2. **Libre comercio , `$P_W = 40$`:** `$Q^d = 200 - 80 = 120$`, `$Q^s = 20 + 40 = 60$`. Frijolandia importa `$M_0 = 120 - 60 = 60$` toneladas.
3. **Con arancel , `$P' = 50$`:**
   - `$Q^d = 200 - 100 = 100$`, `$Q^s = 20 + 50 = 70$`. Las importaciones caen a `$M_1 = 100 - 70 = 30$` toneladas.
   - Recaudación arancelaria: `$T = t \cdot M_1 = 10(30) = 300$`.
   - Variación de excedentes: `$\Delta EP = \frac{(60 + 70) \cdot 10}{2} = +650$`; `$\Delta EC = -\frac{(120 + 100) \cdot 10}{2} = -1100$`.
   - Pérdida neta de eficiencia social (suma de los dos triángulos de distorsión en producción y consumo):
   $$
   \begin{align*}
   PIE &= \Delta EC + \Delta EP + T = -1100 + 650 + 300 = -150
   \end{align*}
   $$
   El arancel destruye `$150$` unidades de bienestar social neto al expandir producción doméstica ineficiente y restringir consumo valioso.

> **Cierre del curso:** Con esta práctica concluye el programa completo de Principios de Microeconomía (1503701) de la Universidad de Antioquia. Dominar estos cuatro bloques proporciona la base analítica indispensable para Microeconomía II, Economía Pública, Organización Industrial y Econometría Aplicada.
