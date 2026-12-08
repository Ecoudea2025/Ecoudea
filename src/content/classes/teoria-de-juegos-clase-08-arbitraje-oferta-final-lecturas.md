---
title: "Clase 08: Arbitraje de Oferta Final y Lecturas Clave"
course: "teoria-de-juegos"
order: 8
classType: "clase"
description: "Modelo de Farber (1980) de arbitraje de oferta final, análisis estratégico de Myerson (1999) y guerras comerciales en Harrison y Rutström (1991)."
math: true
unit: "Unidad 2: Forma Estratégica y Aplicaciones"
bloom: [entender, aplicar, analizar, evaluar]
conceptos: ["Arbitraje de oferta final", "Equilibrio de Nash", "Guerras comerciales", "Diseño institucional"]
---

> **Recorderis:** El arbitraje de oferta final usa el mismo cruce de mejores respuestas continuas visto en la [Clase 07](/cursos/teoria-de-juegos/teoria-de-juegos-clase-07-cournot-bertrand-comunes "Optimización continua y mejores respuestas") y el concepto de [Equilibrio de Nash](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas "Estabilidad sin incentivos al desvío"). Resuelve los ejercicios aplicados en el [Taller 2](/cursos/teoria-de-juegos/teoria-de-juegos-practica-02-taller-2 "Problemas 6 a 13 sobre arbitraje y negociación").

## Cómo Obligar a Dos Terco-Negociadores a Ponerse Serios

Imagina un conflicto salarial entre un sindicato y una empresa (o entre un jugador de béisbol y su club). Si usan **arbitraje convencional**—donde el árbitro simplemente parte la diferencia por la mitad—, el sindicato pide la luna y la empresa ofrece migajas para jalar el promedio hacia su lado. Las ofertas se polarizan y jamás negocian de verdad.

Henry Farber (1980) analizó una regla brillante llamada **Arbitraje de Oferta Final** (*Final-Offer Arbitration*): el sindicato presenta una oferta $w_s$, la empresa presenta su oferta $w_e$, y el árbitro **no puede promediar**; está obligado por ley a escoger **exactamente una** de las dos cifras, la que quede más cerca de su propio salario ideal $x$.

## La Matemática del Equilibrio en Farber (1980)

Ninguno de los dos sabe con exactitud qué número $x$ tiene el árbitro en la cabeza antes de la audiencia, pero ambos saben que $x$ sigue una distribución normal con media $m$ y varianza $\sigma^2$ (función de distribución $F(x)$ y densidad $f(x)$ ). Como el árbitro elige la oferta más cercana a $x$, la empresa gana si $x$ cae por debajo del punto medio ( $w_e + w_s)/2$ y el sindicato gana si cae por encima:

$$
\begin{aligned}
\Pr(\text{gana empresa}) &= F\left(\frac{w_e + w_s}{2}\right) \\
\Pr(\text{gana sindicato}) &= 1 - F\left(\frac{w_e + w_s}{2}\right)
\end{aligned}
$$

El salario esperado que la empresa busca minimizar y el sindicato busca maximizar es:

$$
\begin{aligned}
E[w] = w_e \cdot F\left(\frac{w_e + w_s}{2}\right) + w_s \cdot \left[1 - F\left(\frac{w_e + w_s}{2}\right)\right]
\end{aligned}
$$

Al derivar respecto a $w_e$ y $w_s$ e igualar a cero, aparece una tensión fascinante. Si la empresa baja mucho su $w_e$, ahorra plata si gana, pero **aumenta la probabilidad de perder** y quedarse clavada con la oferta alta del sindicato! En el equilibrio simétrico centrado en $m$, usando la densidad normal en la media $f(m) = 1/\sqrt{2\pi\sigma^2}$, las ofertas óptimas quedan exactamente equidistantes:

$$
\begin{aligned}
w_e^* = m - \frac{1}{2 f(m)} = m - \sqrt{\frac{\pi \sigma^2}{2}}, \qquad w_s^* = m + \frac{1}{2 f(m)} = m + \sqrt{\frac{\pi \sigma^2}{2}}
\end{aligned}
$$

Mira la intuición poderosa de esta fórmula: **mientras más predecible sea el árbitro (menor $\sigma$ ), más cerca convergen las dos ofertas hacia $m$** porque ninguno se atreve a pasarse de listo y perder el fallo completo.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/arbitraje-oferta-final-light.svg" alt="Equilibrio en el arbitraje de oferta final de Farber" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/arbitraje-oferta-final-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## Dos Lecturas Obligatorias de la Unidad 2

El programa oficial cierra la Unidad 2 con dos artículos fundamentales que muestran por qué la Teoría de Juegos cambió la economía:

* **Roger Myerson (1999) sobre el legado de Nash:** explica por qué el Equilibrio de Nash no fue solo una nota técnica de 27 páginas, sino una revolución metodológica comparable a la biología evolutiva. Antes de Nash, la economía solo entendía mercados con millones de agentes anónimos (competencia perfecta) o monopolios solitarios. Nash entregó el lenguaje unificado para analizar oligopolios, subastas, bancos centrales, guerras de precios y diseño de instituciones políticas bajo una misma regla de consistencia mutua.
* **Harrison y Rutström (1991) sobre Guerras Comerciales:** aplican el Equilibrio de Nash al comercio internacional. Si un país grande sube un arancel (impuesto a importaciones), mejora sus términos de intercambio a costa del vecino (arancel óptimo unilateral). Pero como el vecino también sabe jugar, responde con otro arancel de represalia. El resultado es un **Dilema del Prisionero arancelario**: ambos países terminan con menos comercio y menor bienestar que bajo libre comercio, lo cual explica por qué existen tratados como la OMC para atarse las manos mutuamente.

## Mini-glosario

* **Arbitraje de oferta final:** mecanismo de resolución de disputas en el que un árbitro debe elegir íntegramente una de las propuestas finales presentadas por las partes sin poder promediarlas.
* **Términos de intercambio:** relación entre el precio de las exportaciones de un país y el precio de sus importaciones.
* **Dilema del Prisionero arancelario:** situación de equilibrio en la que dos países imponen aranceles óptimos unilaterales que destruyen ganancias mutuas del comercio.

## Referencias

* Farber, H. S. (1980). An analysis of final-offer arbitration. *Journal of Conflict Resolution*, 24(4), 683-705.
* Harrison, G. W., y Rutström, E. E. (1991). Trade wars, trade negotiations and applied game theory. *The Economic Journal*, 101(406), 420-435.
* Myerson, R. B. (1999). Nash equilibrium and the history of economic theory. *Journal of Economic Literature*, 37(3), 1067-1082.
