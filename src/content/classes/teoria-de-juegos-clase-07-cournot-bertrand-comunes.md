---
title: "Clase 07: Cournot, Bertrand y la Tragedia de los Comunes"
course: "teoria-de-juegos"
order: 7
classType: "clase"
description: "Aplicaciones económicas del Equilibrio de Nash: duopolio de Cournot en cantidades, paradoja de Bertrand en precios y sobreexplotación de los comunes."
math: true
unit: "Unidad 2: Forma Estratégica y Aplicaciones"
bloom: [entender, aplicar, analizar, evaluar]
conceptos: ["Modelo de Cournot", "Paradoja de Bertrand", "Diferenciación de productos", "Tragedia de los comunes"]
interactive: true
---

> **Recorderis:** Extendemos la búsqueda de mejores respuestas de la [Clase 05](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas "Cruce de correspondencias de mejor respuesta") a estrategias continuas. Compararemos este Cournot simultáneo con el líder secuencial en la [Clase 10](/cursos/teoria-de-juegos/teoria-de-juegos-clase-10-stackelberg-sindicatos-rubinstein "Modelo de Stackelberg y ventaja del primer movimiento") y lo practicaremos en el [Taller 2](/cursos/teoria-de-juegos/teoria-de-juegos-practica-02-taller-2 "Problemas de Cournot, Bertrand y bienes comunes").

## Pasar de Matrices Chiquitas a Mercados Reales

Ya sabemos encontrar Equilibrios de Nash en matrices $2 \times 2$. Ahora viene lo sabroso: usar esa misma idea cuando los jugadores no eligen entre "cara o sello", sino entre **infinitos números reales**, como decidir cuántos barriles de petróleo producir o qué precio ponerle a tu café. El truco algebraico es idéntico al de la Clase 05, solo que en vez de subrayar celdas, **derivamos la función de beneficio, igualamos a cero para hallar la curva de mejor respuesta de cada empresa y cruzamos las dos curvas**.

## 1. Duopolio de Cournot (1838): Competir con Cantidades

Dos empresas idénticas venden agua mineral con demanda inversa $P(Q) = a - Q$, donde $Q = q_1 + q_2$, y costo marginal constante $c < a$. Cada firma elige su cantidad $q_i$ simultáneamente. El beneficio de la firma $1$ es:

$$
\begin{aligned}
\pi_1(q_1, q_2) = (a - q_1 - q_2 - c) q_1
\end{aligned}
$$

Derivando respecto a $q_1$ e igualando a cero (suponiendo $q_1 > 0$ ):

$$
\begin{aligned}
\frac{\partial \pi_1}{\partial q_1} = a - 2q_1 - q_2 - c = 0 \implies R_1(q_2) = \frac{a - c - q_2}{2}
\end{aligned}
$$

Fíjate en el signo negativo de $q_2$: en Cournot las cantidades son **sustitutos estratégicos**. Si tu rival produce más, a ti te conviene producir menos para no hundir tanto el precio. Por simetría, $R_2(q_1) = (a - c - q_1)/2$. Al cruzar ambas rectas obtenemos el equilibrio de Cournot:

$$
\begin{aligned}
q_1^* = q_2^* = \frac{a - c}{3}, \qquad Q^* = \frac{2(a-c)}{3}, \qquad P^* = \frac{a + 2c}{3}, \qquad \pi_i^* = \frac{(a-c)^2}{9}
\end{aligned}
$$

¿Y si fueran $N$ empresas iguales? La fórmula general da $q_i^* = (a-c)/(N+1)$. Con $N=1$ tenemos monopolio; con $N \to \infty$, el precio cae suavemente hacia el costo marginal $c$.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/cournot-mejores-respuestas-light.svg" alt="Curvas de mejor respuesta y equilibrio en el duopolio de Cournot" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/cournot-mejores-respuestas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## 2. Paradoja de Bertrand (1883): Competir con Precios

Cuarenta y cinco años después, Joseph Bertrand criticó a Cournot diciendo: *"en la vida real las tiendas no eligen cantidades, ponen etiquetas de precio"*. Si dos firmas venden un bien **idéntico** con costo $c$ y compiten en precios $p_1, p_2$ simultáneamente, los consumidores le compran **todo** al más barato.

¿Cuál es el único Equilibrio de Nash? **$p_1^* = p_2^* = c$** y ganancias de cero! ¿Por qué? Si ambos cobraran por encima de $c$, cualquiera tendría la tentación de bajar el precio un centavo y robarse el $100\%$ del mercado. Bajar un centavo te vuelve loco hasta que ambos quedan contra el piso en $p = c$. A esto se le llama la **Paradoja de Bertrand**: bastan **solo dos** empresas idénticas para replicar el resultado de competencia perfecta con beneficio nulo.

¿Cómo escapan las empresas reales de esa trampa mortal? **Diferenciando sus productos** (marca, ubicación, diseño). Con demandas diferenciadas $q_i(p_i, p_j) = a - p_i + b p_j$ (donde $0 < b < 1$ mide qué tanto se parecen), las mejores respuestas tienen pendiente **positiva** ($p_i^*(p_j) = (a + c + b p_j)/2$): si tu rival sube el precio, tú también puedes subirlo. Los precios son **complementos estratégicos** y el equilibrio queda cómodamente por encima del costo marginal en $p^* = (a+c)/(2-b)$. Juega con los dos simuladores interactivos de abajo para ver cómo cambia el equilibrio en vivo.

<eco-lab model="tj-cournot-stackelberg" layout="3"></eco-lab>

<eco-lab model="tj-bertrand-diferenciado" layout="3"></eco-lab>

## 3. La Tragedia de los Comunes (Hardin, 1968)

Imagina $n$ campesinos que comparten un potrero comunal para pastar cabras. Cada cabra cuesta $c$ y produce leche que vale $v(G)$, donde $G = g_1 + \cdots + g_n$ es el total de cabras en el potrero. Mientras más cabras hay, menos pasto alcanza para cada una ($v'(G) < 0$). Cuando el campesino $i$ mete una cabra adicional, **él se queda con todo el beneficio de esa cabra, pero reparte el desgaste del potrero entre todos los $n$ vecinos**. Por eso, en Equilibrio de Nash cada quien mete demasiadas cabras ( $G^* > G^{**}$ óptimo social), replicando un Dilema del Prisionero multipersonal que explica desde la sobrepesca hasta los trancones vehiculares.

## Mini-glosario

* **Sustitutos estratégicos:** variables de decisión cuyas funciones de mejor respuesta tienen pendiente negativa, de modo que una acción agresiva del rival induce al jugador a retraerse.
* **Complementos estratégicos:** variables cuyas funciones de mejor respuesta tienen pendiente positiva, de modo que un alza del rival incentiva un alza propia.
* **Paradoja de Bertrand:** resultado según el cual dos empresas con bienes homogéneos y costos marginales idénticos fijan el precio igual al costo marginal en equilibrio.

## Referencias

* Cournot, A. A. (1838). *Recherches sur les principes mathématiques de la théorie des richesses*. Hachette.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
