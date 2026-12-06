---
title: "Clase 18: La Empresa Competitiva y la Oferta de la Industria"
course: "microeconomia-i"
order: 20
classType: "clase"
description: "Supuestos de competencia perfecta, condición de cierre a corto plazo, oferta de la empresa y de la industria a largo plazo, libre entrada y renta ricardiana."
unit: "Unidad 4: Equilibrio del Mercado Competitivo"
math: true
conceptos: ["Filtro de segundo orden", "Condición de cierre a corto plazo", "Industria de costos constantes", "Industria de costos crecientes", "Industria de costos decrecientes"]
---

En la Unidad 4 acoplamos la demanda agregada del mercado con la oferta de las empresas bajo el modelo de **competencia perfecta**, el referente fundamental de eficiencia asignativa en microeconomía (Pindyck y Rubinfeld, 2013; Varian, 2014).

## Supuestos de la competencia perfecta y oferta a corto plazo

Un mercado es perfectamente competitivo cuando satisface cinco condiciones estructurales:
1. **Atomicidad:** Existen numerosos compradores y vendedores pequeños respecto al tamaño total del mercado, por lo que todos actúan como **precio-aceptantes**.
2. **Homogeneidad del producto:** Todas las empresas ofrecen un bien idéntico y los consumidores no perciben diferenciación.
3. **Información perfecta:** Todos los participantes conocen los precios, la calidad y las tecnologías disponibles sin costos de búsqueda.
4. **Libre entrada y salida:** No existen barreras legales, tecnológicas o financieras que impidan a nuevas empresas ingresar o retirarse en el largo plazo.
5. **Movilidad perfecta de factores:** Los insumos fluyen libremente hacia los usos mejor remunerados.

Para una empresa precio-aceptante, el ingreso marginal es constante e igual al precio de mercado , `$IMg = P$`. Por tanto, maximizar beneficios exige elegir `$q^*$` donde `$P = CMg_{CP}(q)$`, sujeto a dos filtros críticos:
- **Filtro de segundo orden:** La curva de costo marginal debe ser **creciente** en el punto de corte , `$d CMg / dq > 0$`, descartando la porción descendente de `$CMg$`.
- **Condición de cierre a corto plazo:** Si la empresa produce cero , `$q = 0$`, pierde exactamente su costo fijo , `$\Pi(0) = -CF$`. Le conviene producir `$q^* > 0$` únicamente si los ingresos cubren al menos los costos variables , `$P q \ge CV(q)$`, es decir, si `$P \ge \min CVMe(q)$`. En la región `$\min CVMe \le P < \min CMe$`, la empresa incurre en pérdidas económicas, pero sigue operando porque cubre sus costos variables y amortiza parte del costo fijo.

> **Intuición económica:** En el corto plazo el costo fijo es un costo hundido; cerrar no lo elimina. Por ello la empresa solo baja la santamaría cuando el precio no alcanza siquiera para pagar los insumos variables de cada unidad producida , `$P < \min CVMe$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-23-oferta-empresa-cierre-light.svg" alt="Curva de oferta a corto plazo de la empresa competitiva y punto de cierre" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-23-oferta-empresa-cierre-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: curva de oferta a corto plazo de la empresa competitiva y punto de cierre.</figcaption>
</figure>

## Oferta de la industria a corto y largo plazo

En el **corto plazo**, el número de empresas `$n$` en la industria es fijo y la oferta agregada `$S_{CP}(P) = \sum_{i=1}^n s_i(P)$` es la suma horizontal de las curvas individuales por encima de sus respectivos puntos de cierre. Si en el equilibrio de corto plazo las empresas obtienen beneficios económicos positivos , `$P > \min CMe$`, la ausencia de barreras atrae a nuevas firmas en el **largo plazo**.

Al ingresar nuevas empresas, la oferta de la industria se desplaza hacia la derecha y el precio de mercado desciende hasta alcanzar el equilibrio de largo plazo con **beneficio económico nulo , `$\Pi = 0$`,**:

$$
\begin{align*}
P^* &= CMg_{LP}(q^*) = CMe_{LP}(q^*) = \min CMe_{LP}
\end{align*}
$$

El número de empresas activas de equilibrio se ajusta a `$n^* = Q^*(P^*) / q^*$` (Varian, 2014). La forma de la **curva de oferta de la industria a largo plazo , `$S_{LP}$`,** depende de cómo respondan los precios de los insumos cuando la industria entera se expande (Pindyck y Rubinfeld, 2013):
- **Industria de costos constantes:** Los precios de los factores no cambian al expandirse la producción, por lo que `$S_{LP}$` es perfectamente horizontal en `$P^* = \min CMe_{LP}$`.
- **Industria de costos crecientes:** La expansión de la industria encarece insumos escasos (por ejemplo, tierra fértil o ingenieros especializados), elevando el mínimo de `$CMe$` y generando una `$S_{LP}$` con pendiente positiva.
- **Industria de costos decrecientes:** Las economías externas de red o aglomeración abaratan los insumos conforme crece el sector, produciendo una `$S_{LP}$` con pendiente negativa.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-24-industria-lp-costos-light.svg" alt="Equilibrio de largo plazo con libre entrada y pendientes de la oferta de la industria" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-24-industria-lp-costos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio de largo plazo con libre entrada y pendientes de la oferta de la industria.</figcaption>
</figure>

## Renta económica y renta ricardiana

Aunque en el largo plazo las empresas marginales obtienen beneficio económico cero, un recurso cuya oferta es fija o inelástica (como tierra de alta fertilidad o un número limitado de licencias de taxi) genera una **renta económica** (o **renta ricardiana**), definida como el exceso de pago que recibe un factor por encima del monto mínimo necesario para mantenerlo en su uso actual (Ricardo, 1817; Varian, 2014). Cuando el gobierno limita licencias de operación, esa renta se capitaliza en el valor de la licencia y da lugar a actividades de **búsqueda de renta**. Asimismo, en política ambiental, tanto un impuesto pigouviano sobre las emisiones de carbono como un sistema de permisos negociables permiten internalizar costos sociales al mismo precio sombra de equilibrio cuando hay certidumbre.

> **Error común:** Interpretar un beneficio económico nulo , `$\Pi = 0$`, en competencia perfecta como que los empresarios "trabajan gratis". El beneficio económico nulo significa que los propietarios obtienen exactamente el retorno normal de mercado por su capital y su tiempo (su costo de oportunidad), sin ganancias extraordinarias por encima de la mejor alternativa.

## Mini-glosario

- **Competencia perfecta:** Estructura de mercado caracterizada por atomicidad de agentes, producto homogéneo, información perfecta y libre entrada y salida.
- **Condición de cierre:** Umbral de precio por debajo del cual la empresa minimiza pérdidas suspendiendo la producción a corto plazo , `$P < \min CVMe$`.
- **Renta económica:** Retribución percibida por un factor productivo por encima de su costo de oportunidad mínimo de transferencia.

> **Siguiente clase:** En la Clase 19 integraremos oferta y demanda para analizar el equilibrio parcial, la estática comparativa diferencial, la dinámica del teorema de la telaraña y el Primer Teorema del Bienestar en equilibrio parcial.
