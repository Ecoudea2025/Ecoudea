---
title: "Clase 18: La Empresa Competitiva y la Oferta de la Industria"
course: "microeconomia-i"
order: 20
classType: "clase"
description: "Competencia perfecta, condición de cierre a corto plazo, oferta de la empresa y de la industria a largo plazo, libre entrada y renta ricardiana."
math: true
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
conceptos: ["Competencia perfecta", "Punto de cierre", "Oferta de largo plazo", "Renta ricardiana"]
bibliography: "../../referencias.bib"
bloom: "recordar, entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-17"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con la optimización de la firma cerrada en la [Clase 17](/cursos/microeconomia-i/microeconomia-i-clase-17) (y ejercitada en la [Práctica 02](/cursos/microeconomia-i/microeconomia-i-practica-02)), iniciamos la **Unidad 4** acoplando múltiples empresas en el modelo de **competencia perfecta**.

Este modelo es el punto de referencia central de la microeconomía para evaluar cuándo los mercados asignan recursos eficientemente y cómo la entrada y salida de empresas eliminan las rentas extraordinarias en el largo plazo (Pindyck & Rubinfeld, 2013; Varian, 2014).

## Definición de Variables y Supuestos

- **Cinco supuestos competitivos:** atomicidad (precio-aceptantes), producto homogéneo, información perfecta, libre entrada y salida, y movilidad de factores.
- $P > 0$: precio de mercado tomado como dado ($IMg = P$).
- $n, n^*$: número fijo de empresas en el corto plazo y número endógeno de equilibrio en el largo plazo.
- $S_{CP}(P), S_{LP}(P)$: curvas de oferta de la industria a corto y largo plazo.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Oferta de la Empresa y Punto de Cierre a Corto Plazo

Una empresa competitiva iguala $P = CMg_{CP}(q)$ en el tramo **creciente** de $CMg_{CP}$. Sin embargo, si cerrar ($q = 0$) genera pérdida $\Pi(0) = -CF$, le conviene operar solo si los ingresos cubren al menos los costos variables: $Pq \ge CV(q) \iff P \ge \min CVMe(q)$ (Varian, 2014).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/oferta-empresa-cierre-light.svg" alt="Curvas CMe, CVMe y CMg destacando la curva de oferta activa por encima del punto de cierre P = min CVMe = 7 y el punto de beneficio nulo P = min CMe." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/oferta-empresa-cierre-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: curva de oferta a corto plazo de la empresa competitiva y umbral de cierre.</figcaption>
</figure>

#### Ejemplo resuelto 1: Oferta individual y umbral de cierre

Una firma tiene $CT(q) = 50 + 2q + q^2$.
1. **Costos unitarios:** $CF = 50$, $CV(q) = 2q + q^2$, $CVMe(q) = 2 + q$, $CMg(q) = 2 + 2q$.
2. **Punto de cierre:** $\min CVMe = CVMe(0) = 2$. Para $P \ge 2$, igualamos $P = 2 + 2q \implies s(P) = \frac{P - 2}{2}$; para $P < 2$, $s(P) = 0$.
3. **Beneficio nulo:** $\min CMe$ ocurre donde $CMg = CMe \implies 2 + 2q = \frac{50}{q} + 2 + q \implies q^2 = 50 \implies q \approx 7.07$, con $P_{\text{nulo}} \approx 16.14$.

> **Intuición económica:** En el intervalo $\min CVMe \le P < \min CMe$, la empresa pierde dinero, pero sigue operando en el corto plazo porque cada unidad vendida aporta un margen positivo sobre el costo variable para amortizar parte del costo fijo ya hundido.

### Paso 2: Libre Entrada y Oferta de la Industria a Largo Plazo

En el largo plazo, si $P > \min CMe_{LP}$ entran nuevas firmas desplazando la oferta a la derecha hasta anular el beneficio económico ($\Pi = 0$) en $P^* = \min CMe_{LP}$, con $n^* = Q^*(P^*)/q^*$. La pendiente de $S_{LP}$ depende de los precios de los insumos al expandirse el sector (Pindyck & Rubinfeld, 2013):

| Tipo de industria | Efecto de expansión sectorial sobre costos | Pendiente de $S_{LP}$ |
| :--- | :--- | :--- |
| **Costos constantes** | Precios de insumos inalterados | Horizontal ($P^* = \min CMe_{LP}$) |
| **Costos crecientes** | Encarece factores escasos | Positiva |
| **Costos decrecientes** | Economías externas de aglomeración | Negativa |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/industria-lp-costos-light.svg" alt="Panel doble: ajuste de entrada en industria de costos constantes a la izquierda y comparación de pendientes de SLP según estructura de costos a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/industria-lp-costos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio competitivo de largo plazo con libre entrada y oferta de la industria.</figcaption>
</figure>

#### Ejemplo resuelto 2: Equilibrio de largo plazo con libre entrada

Todas las firmas potenciales tienen $CT_{LP}(q) = q^3 - 8q^2 + 20q$ y la demanda de mercado es $Q_D(P) = 200 - 10P$.
1. **Escala mínima eficiente:** $CMe_{LP}(q) = q^2 - 8q + 20$. Su mínimo ocurre en $\frac{dCMe}{dq} = 2q - 8 = 0 \implies q^* = 4$.
2. **Precio de largo plazo ($\Pi = 0$):** $P^* = CMe_{LP}(4) = 16 - 32 + 20 = 4$.
3. **Número de empresas:** $Q_D(4) = 200 - 40 = 160 \implies n^* = \frac{160}{4} = 40$ empresas.

### Paso 3: Renta Económica y Renta Ricardiana

Cuando un insumo tiene oferta fija o limitada (tierra fértil, licencias de taxi, espectro radioeléctrico), genera una **renta económica** (o **renta ricardiana**): el pago que recibe por encima de su costo de oportunidad mínimo (Ricardo, 1817; Varian, 2014). Si el Estado restringe licencias de operación, las rentas se capitalizan en el precio de la licencia.

> **Intuición económica:** Aunque todas las empresas obtengan beneficio económico nulo en el largo plazo tras pagar la renta de la tierra o la licencia, los propietarios del recurso escaso capturan el excedente inframarginal como renta ricardiana.

> **Error común:** Interpretar el beneficio económico nulo ($\Pi = 0$) en competencia perfecta como que los empresarios no ganan nada. $\Pi = 0$ significa que el capital y el trabajo reciben exactamente su remuneración competitiva de mercado (su costo de oportunidad), sin rentas extraordinarias adicionales.

> **Advertencia metodológica:** Al sumar curvas individuales para hallar la oferta de corto plazo $S_{CP}(P)$, asegúrate de activar cada firma solo para precios por encima de su respectivo $\min CVMe$.

## Mini-glosario

- **Competencia perfecta:** Mercado con muchos agentes precio-aceptantes, bien homogéneo, información perfecta y libre entrada y salida.
- **Equilibrio:** Situación de largo plazo donde el precio iguala al mínimo costo medio ($\Pi = 0$) y cesa la entrada y salida de firmas.
- **Condición de cierre:** Regla de corto plazo por la cual conviene suspender producción si $P < \min CVMe$.
- **Renta económica:** Retribución de un factor por encima de su costo de oportunidad mínimo de transferencia.

> **Siguiente paso:** En la [Clase 19: Equilibrio Parcial, Estática Comparativa y Telaraña](/cursos/microeconomia-i/microeconomia-i-clase-19) acoplamos oferta y demanda en mercados aislados y estudiamos su estabilidad dinámica.
