---
title: "Clase 16: Economía Digital, Redes y Mercados Bilaterales"
course: "microeconomia-ii"
order: 19
classType: "clase"
description: "Externalidades de red, demanda en U invertida, masa crítica y equilibrios múltiples, mercados bilaterales (two-sided) y costos de cambio."
math: true
interactive: true
unit: "Unidad 4: Bienes Públicos y Redes"
bloom: [entender, aplicar, analizar]
conceptos: ["Externalidad de red", "Masa crítica", "Mercado bilateral"]
---

## Bits frente a átomos y externalidades de red

> **Conexión previa:** En las Clases 14 y 15 estudiamos los bienes públicos físicos. Ahora analizamos la economía digital (Athey y Varian), donde los bienes de información ("bits") tienen costos fijos enormes de creación, costos marginales casi nulos de reproducción y fuertes efectos de red.

Un bien presenta **externalidades de red** cuando el valor que obtiene un usuario al consumirlo depende directamente del número de otros usuarios conectados a la misma red (Varian, 2015):

- **Efecto de red directo:** El valor crece al aumentar el tamaño de la misma red (telefonía, WhatsApp, sistemas de mensajería).
- **Efecto de red indirecto:** Más usuarios atraen más complementos o aplicaciones, lo que a su vez eleva el valor para los usuarios iniciales (sistemas operativos, consolas de videojuegos).

## Demanda en U invertida, masa crítica y equilibrios múltiples

Supongamos una población potencial de `$N_{\max} = 1000$` usuarios cuyos valores intrínsecos están ordenados uniformemente de mayor a menor. Si `$n$` personas adoptan la red, el usuario marginal tiene disposición a pagar dada por:

$$
\begin{aligned}
p(n) = \frac{n(1000 - n)}{1000}
\end{aligned}
$$

Esta función tiene forma de **U invertida**: cuando `$n = 0$`, nadie paga nada porque no hay nadie con quien conectarse `$(p(0) = 0)$`; alcanza su pico máximo de `$p(500) = 250$` en la mitad del mercado; y vuelve a cero cuando `$n = 1000$` porque el último usuario potencial tiene valoración nula.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/redes-masa-critica-light.svg" alt="Externalidades de red, masa crítica y equilibrios múltiples" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/redes-masa-critica-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Externalidades de red, masa crítica y equilibrios múltiples.</figcaption>
</figure>
Si el precio o costo marginal de conexión es `$p = 160$`, buscamos los puntos donde `$p(n) = 160$`:

$$
\begin{aligned}
\frac{n(1000 - n)}{1000} &= 160 \\
n^2 - 1000n + 160000 &= 0 \\
(n - 200)(n - 800) &= 0 \implies n_1 = 200, \quad n_2 = 800
\end{aligned}
$$

Estos dos cortes tienen propiedades dinámicas opuestas:
1. **`$n_1 = 200$` es la masa crítica (equilibrio inestable):** Si la red tiene menos de `$200$` usuarios, los beneficios están por debajo de `$160$` y los usuarios abandonan la plataforma hasta colapsar en `$n = 0$`. Si logra superar los `$200$` usuarios, la disposición a pagar supera el precio y la red se retroalimenta sola hacia arriba.
2. **`$n_2 = 800$` es el equilibrio estable:** Si `$n$` está entre `$200$` y `$800$`, entra más gente hasta llegar a `$800$`; si supera `$800$`, los usuarios marginales pagan menos de `$160$` y salen regresando a `$800$`.

> **Espacio para gráfica 1:** Modifica el tamaño potencial de red y el costo marginal `$p$` en el laboratorio interactivo para observar cómo desaparece el equilibrio positivo cuando el precio supera el pico de la U invertida.

<eco-lab model="micro2-redes-demanda" layout="3"></eco-lab>

## Mercados bilaterales (*two-sided markets*) y *lock-in*

Muchas plataformas digitales (tarjetas de crédito, Uber, Mercado Libre, consolas) operan como **mercados bilaterales** que conectan a dos grupos distintos con externalidades cruzadas entre sí (compradores y vendedores, conductores y pasajeros).

La regla óptima de precios de la plataforma suele ser **asimétrica**: subsidia o cobra precio cero (incluso negativo mediante descuentos) al lado más elástico al precio o que genera mayor externalidad hacia el otro lado (por ejemplo, usuarios finales), y cobra un margen positivo al lado que monetiza el acceso (comercios o anunciantes).

Por último, cuando cambiar de plataforma o estándar tecnológico exige aprender un software nuevo, perder historial de datos o reconfigurar equipos, aparecen los **costos de cambio** (*switching costs*) y el **atrapamiento** (*lock-in*). El *lock-in* explica por qué un estándar ligeramente inferior puede dominar el mercado de forma persistente (dependencia de la trayectoria) y por qué las empresas compiten agresivamente "por el mercado" con precios iniciales bajo costo para capturar la masa crítica.

> **Error común:** Pensar que en una red siempre existe equilibrio positivo para cualquier precio. En la función `$p(n) = n(1000 - n)/1000$`, el valor máximo posible es `$250$`. Si el precio supera `$250$`, el discriminante es negativo y el único equilibrio posible es el colapso total en `$n = 0$`.

> **Siguiente paso:** En la [Práctica 04](/cursos/microeconomia-ii/microeconomia-ii-20-practica-04-bienes-publicos-redes "Recorderis: Práctica 04: Taller de Bienes Públicos y Redes") (Taller 4) resolveremos la Guía completa de Bienes Públicos y Economía de Redes, incluyendo los casos aplicados de `$N=27$` y `$N=33$` y el modelo del Bar *Las Ruinas Circulares*.

## Mini-glosario

**Externalidad:** Efecto directo o indirecto que cada nuevo usuario conectado genera sobre la valoración de los demás miembros de la red.

**Equilibrio:** Tamaño de red `$(n^*)$` donde la disposición a pagar del usuario marginal iguala al precio de acceso.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
