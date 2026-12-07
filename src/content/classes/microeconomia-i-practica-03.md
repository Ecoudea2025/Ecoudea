---
title: "Práctica 03: Taller de Competencia Perfecta y Equilibrio Parcial"
course: "microeconomia-i"
order: 23
classType: "practica"
description: "Taller resuelto de Unidad 4: punto de cierre, subsidios con libre entrada, chorizos, chicharrón, Frijolandia con arancel, telaraña y V/F/I."
math: true
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
conceptos: ["Punto de cierre", "Libre entrada", "Incidencia fiscal", "Arancel"]
bibliography: "../../referencias.bib"
bloom: "aplicar, analizar, evaluar"
prerequisites: "microeconomia-i-clase-20"
exam_patterns: "punto-cierre, libre-entrada-lp, telarana, incidencia-impuestos-pie, comercio-arancel"
---

## Problemas Propuestos

Resuelve los problemas integrados de competencia perfecta, dinámica de mercado e intervención estatal para consolidar el cierre del curso (Pindyck & Rubinfeld, 2013; Varian, 2014).

### Bloque 1: Competencia Perfecta, Libre Entrada y Telaraña

> **Consejo de parcial:** En equilibrio de largo plazo con costos constantes y libre entrada, el precio siempre se fija en el mínimo del costo medio de largo plazo ($\min CMe_{LP}$), y las empresas adicionales ajustan exactamente la cantidad demandada a ese precio.

1. **(Ejemplo modelo — Corto y largo plazo):** Una industria competitiva tiene empresas idénticas con $CT(q) = 16 + q^2$ y demanda de mercado $Q^d(P) = 240 - 10P$. Halle la oferta individual de corto plazo, el equilibrio de corto plazo con $n = 20$ firmas y el equilibrio de largo plazo con libre entrada.

2. **(Ejercicio guiado — Subsidio con libre entrada):** En la industria de costos constantes del Ejercicio 1 ($CMe_{\min} = 8$), el Estado otorga un subsidio específico $s = 2$ por unidad producida. Determine el nuevo equilibrio de largo plazo y quién captura el subsidio.
   *Pista: Resta el subsidio $s = 2$ al costo medio de cada empresa antes de hallar el nuevo precio mínimo.*

3. **(Problema independiente — Estabilidad en el modelo de la telaraña):** Un mercado agrícola sigue $Q_t^d = 80 - 4P_t$ y $Q_t^s = -10 + 2P_{t-1}$, partiendo de $P_0 = 12$. Determine el precio de equilibrio estacionario $P^*$, indique si la trayectoria converge o diverge y calcule $P_1$ y $P_2$.

### Bloque 2: Controles de Precios, Impuestos y Comercio Internacional

> **Consejo de parcial:** En ejercicios de arancel en economía pequeña, recuerda que el precio interno sube exactamente en la cuantía del arancel ($P' = P_W + t$), y la pérdida irrecuperable de eficiencia equivale a la suma de los dos triángulos de distorsión en producción y consumo.

4. **(Ejemplo modelo — El mercado de chorizos):** La demanda es $Q^d = 100 - 2P$ y la oferta es $Q^s = 20 + 2P$. Calcule $(P^*, Q^*)$, $EC$ y $EP$, y evalúe la escasez y la $PIE$ ante un precio máximo $P_{\max} = 15$.

5. **(Problema independiente — La sociedad del chicharrón):** Con $P_D = 120 - 1.5Q$ y $P_O = 20 + 0.5Q$, se impone un impuesto específico $t = 20$. Calcule $Q_t, P_D, P_O$, recaudación, porcentaje de carga sobre cada lado y $PIE$.

6. **(Problema independiente — Frijolandia y arancel):** Frijolandia tiene $Q^d = 200 - 2P$ y $Q^s = 20 + P$, con precio mundial $P_W = 40$. Calcule el equilibrio de autarquía, las importaciones en libre comercio y el impacto sobre importaciones, recaudación y bienestar si se fija un arancel $t = 10$ ($P' = 50$).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/practica-frijolandia-arancel-light.svg" alt="Diagrama de economía pequeña con arancel específico mostrando precio mundial PW, precio con arancel PW+t, rectángulo de recaudación y dos triángulos de PIE." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/practica-frijolandia-arancel-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: efecto de un arancel específico sobre importaciones, recaudación y bienestar.</figcaption>
</figure>

7. **(Verdadero, Falso o Incierto — Justificación analítica):** Indique si cada afirmación es verdadera o falsa y justifique:
   a) Si el precio de mercado cae por debajo de $\min CMe$ pero permanece por encima de $\min CVMe$, la empresa debe cerrar de inmediato para evitar pérdidas.
   b) La incidencia económica de un impuesto específico depende de si la ley obliga a pagarlo al comprador o al vendedor.

---

## Solucionario y Guía Analítica Paso a Paso

### Solución 1
1. **Corto plazo ($n = 20$):** $CMg = 2q \ge q = CVMe$ para todo $q \ge 0$, luego $q(P) = P/2$ y $Q^s = 20(P/2) = 10P$. Igualando a $Q^d$: $240 - 10P = 10P \implies P^* = 12, Q^* = 120, q^* = 6$ y $\Pi_{CP} = 12(6) - (16 + 36) = +20$.
2. **Largo plazo:** $CMg = CMe \implies 2q = \frac{16}{q} + q \implies q_{LP}^* = 4$, $P_{LP}^* = 8$, $Q_{LP}^* = 160$ y $n_{LP}^* = \frac{160}{4} = 40$ firmas con $\Pi_{LP} = 0$.

### Solución 2
El costo medio neto cae a $CMe_{\text{neto}} = \frac{16}{q} + q - 2$. El mínimo sigue en $q_{LP}^* = 4$, pero el precio de largo plazo cae a $P_{LP}' = 8 - 2 = 6$. La demanda sube a $Q_{LP}' = 180$ ($45$ firmas) y los consumidores capturan el $100\%$ del subsidio mediante la caída de precio de $8$ a $6$.

### Solución 3
1. **Equilibrio:** $80 - 4P^* = -10 + 2P^* \implies 6P^* = 90 \implies P^* = 15$.
2. **Estabilidad:** como $d = 2 < 4 = b$, la telaraña es **convergente**.
3. **Iteraciones:** $Q_1^s = -10 + 2(12) = 14 \implies P_1 = \frac{80 - 14}{4} = 16.5$; $Q_2^s = -10 + 2(16.5) = 23 \implies P_2 = \frac{80 - 23}{4} = 14.25$.

### Solución 4
1. **Equilibrio:** $100 - 2P = 20 + 2P \implies P^* = 20, Q^* = 60$.
2. **Excedentes:** $EC = \frac{(50 - 20)\cdot 60}{2} = 900$; $EP = 20(20) + \frac{20(40)}{2} = 800$.
3. **Precio máximo ($P_{\max} = 15$):** $Q_s = 50, Q_d = 70$ (escasez de $20$). Como $P_D(50) = 25$, $PIE = \frac{(25 - 15)(60 - 50)}{2} = 50$.

### Solución 5
1. **Sin impuesto:** $120 - 1.5Q = 20 + 0.5Q \implies Q^* = 50, P^* = 45$.
2. **Con impuesto ($t = 20$):** $(120 - 1.5Q_t) - (20 + 0.5Q_t) = 20 \implies Q_t = 40$.
   - $P_D = 60$ (consumidor asume $15/20 = 75\%$), $P_O = 40$ (productor asume $5/20 = 25\%$).
   - Recaudación $T = 20 \times 40 = 800$, y $PIE = \frac{1}{2}(20)(50 - 40) = 100$.

> **Errores frecuentes:** Calcular el $PIE$ multiplicando $t \cdot \Delta Q$ sin dividir por $2$, duplicando erróneamente el área del triángulo de Harberger.

### Solución 6
1. **Autarquía:** $200 - 2P_A = 20 + P_A \implies P_A = 60, Q_A = 80$.
2. **Libre comercio ($P_W = 40$):** $Q^d = 120, Q^s = 60 \implies M_0 = 60$.
3. **Con arancel ($P' = 50$):** $Q^d = 100, Q^s = 70 \implies M_1 = 30$.
   - Recaudación: $T = 10 \times 30 = 300$.
   - $\Delta EP = \frac{(60 + 70) \cdot 10}{2} = +650$, $\Delta EC = -\frac{(120 + 100)\cdot 10}{2} = -1100$.
   - Pérdida neta de eficiencia: $PIE = -1100 + 650 + 300 = -150$.

### Solución 7
a) **Falsa.** Mientras $P \ge \min CVMe$, operar genera un margen sobre costos variables que reduce la pérdida frente a cerrar ($\Pi = -CF$).
b) **Falsa.** Por invariancia legal, la distribución económica de la carga depende exclusivamente de las elasticidades relativas de oferta y demanda.

## Ejercicios Reto Adicionales

1. **Reto 1 (Renta ricardiana por licencias limitadas):** En una ciudad con demanda de viajes $Q^d = 1000 - 20P$, cada taxi opera con costo total de largo plazo $CT(q) = 100 + q^2$. Si el municipio limita el parque a $n = 40$ licencias de taxi, halle el precio de equilibrio y la renta económica anual de cada licencia.
   - **Solución:** Cada taxi iguala $P = CMg(q) = 2q \implies q = P/2$. Con $40$ taxis, la oferta es $Q^s = 40(P/2) = 20P$. Igualando a la demanda: $1000 - 20P = 20P \implies P^* = 25$ y $Q^* = 500$ ($q^* = 12.5$ por taxi). El costo total por taxi es $100 + 12.5^2 = 256.25$ y su ingreso es $25 \times 12.5 = 312.50$. La renta económica capturada por cada licencia es $\Pi = 312.50 - 256.25 = 56.25$.

2. **Reto 2 (Impuesto *ad valorem* vs. específico):** En el mercado $P_D = 120 - 1.5Q$ y $P_O = 20 + 0.5Q$, ¿qué tasa *ad valorem* $\tau$ sobre el precio al productor ($P_D = (1+\tau)P_O$) produce exactamente la misma cantidad transada $Q_t = 40$ que el impuesto específico $t = 20$?
   - **Solución:** En $Q_t = 40$, sabemos que $P_D = 60$ y $P_O = 40$. Exigimos $60 = (1 + \tau)(40) \implies 1 + \tau = 1.5 \implies \tau = 0.50$ (un impuesto *ad valorem* del $50\%$).
