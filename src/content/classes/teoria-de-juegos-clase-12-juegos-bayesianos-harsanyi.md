---
title: "Clase 12: ¿Y Si No Sé Quién Eres? Juegos Bayesianos y Harsanyi"
course: "teoria-de-juegos"
order: 15
classType: "clase"
description: "Información incompleta, transformación de Harsanyi con tipos y Naturaleza, Equilibrio de Bayes-Nash en Batalla de los Sexos, Cournot y subastas."
math: true
unit: "Unidad 4: Información Incompleta y Señalización"
bloom: [entender, aplicar, analizar]
conceptos: ["Información incompleta", "Transformación de Harsanyi", "Equilibrio de Bayes-Nash", "Subasta de primer precio"]
---

> **Recorderis:** Cuando los pagos o tipos son privados, extendemos el [Equilibrio de Nash](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas "Mejores respuestas simultáneas") y modelos como [Cournot de la Clase 07](/cursos/teoria-de-juegos/teoria-de-juegos-clase-07-cournot-bertrand-comunes "Duopolio con costos simétricos") usando la transformación de Harsanyi. Si además el juego es dinámico, pasaremos a la [Clase 13](/cursos/teoria-de-juegos/teoria-de-juegos-clase-13-equilibrio-bayesiano-perfecto "Equilibrio Bayesiano Perfecto").

## El Problema de Jugar Contra un Desconocido

Hasta la Clase 11 todos sabíamos las reglas y los pagos de todo el mundo (**información completa**). Pero en la vida real casi nunca conoces el bolsillo ni el carácter exacto de tu rival: ¿tu competidor tiene costos bajos o altos?, ¿el comprador valora tu carro en \$40 millones o en \$55 millones?, ¿tu pareja hoy amaneció con ganas de verte o con ganas de quedarse sola en casa?

Cuando no conoces los pagos o características del rival (**información incompleta**), parece imposible analizar el juego porque ni siquiera sabes qué tabla de pagos escribir! Aquí **John Harsanyi (1967-1968)** ganó el Premio Nobel con uno de los trucos más ingeniosos de la historia: **inventar que el azar (la Naturaleza, jugador $0$ ) sorteó en secreto el "tipo" $\theta_i$ de cada jugador antes de empezar**. Cada jugador mira su propia tarjeta de identidad (su tipo), pero solo conoce la **distribución de probabilidad** sobre la tarjeta del otro. Así, un misterio sobre reglas se transforma en un juego normal con azar!

## Traductor de Jeroglíficos: El Equilibrio de Bayes-Nash (EBN)

En los apuntes verás un montón de subíndices ( $\theta_i \in \Theta_i$, $p(\theta_{-i} \mid \theta_i)$, evaluación *ex ante*, *interim* y *ex post*). Traduzcámoslo a lógica limpia:
* **Tu estrategia ya no es una sola acción, sino una regla para cada personalidad que te pudo tocar**: *"si soy tipo costos bajos hago $X$; si soy tipo costos altos hago $Y$"*.
* **Equilibrio de Bayes-Nash:** sabiendo cuál es **tu** tipo $\theta_i$, eliges la acción que maximiza tu **pago esperado** frente a las probabilidades de los posibles tipos del rival y sus respectivas estrategias.

## Ejemplo 1: Batalla de los Sexos con Pareja de Humor Incierto

Retomemos la Batalla de los Sexos de la Clase 01, pero con un giro realista: el Jugador 1 siempre quiere salir con el Jugador 2, mientras que el Jugador 2 puede haber amanecido de buen humor (**tipo $A$**, con probabilidad $p$, donde quiere verse con J1) o de mal humor (**tipo $E$**, con probabilidad $1-p$, donde gana $+1$ extra si logra **evitar** a J1!).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/bayes-nash-batalla-umbral-light.svg" alt="Umbral de probabilidad p mayor a 3/4 en la Batalla de los Sexos bayesiana" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/bayes-nash-batalla-umbral-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

Probemos cuándo existe un equilibrio donde J1 va a Fútbol ($F$), J2 tipo $A$ va a $F$ (para estar juntos) y J2 tipo $E$ va a Cine ( $C$, para evitarlo):
* Para J2 tipo $A$ frente a $F$: gana $1$ yendo a $F$ contra $0$ yendo a $C$. Cumple!
* Para J2 tipo $E$ frente a $F$: gana $0$ yendo a $F$ contra $1$ (o $2$ según la matriz) evitando en $C$. Cumple!
* Para J1: si elige $F$, se encuentra con tipo $A$ (probabilidad $p$ ) ganando $2p$. Si se cambia a $C$, se encuentra con tipo $E$ (probabilidad $1-p$ ) ganando $1(1-p)$ (o según los pagos exactos ($2,1$) vs ($1,2$), $2p > 1 - p$ ). En la versión del programa donde $C$ con $E$ le da $1$ y quedarse solo $0$, si J1 exige $3p > 1$ o $2p > 1-p$, obtenemos un umbral crítico de probabilidad (por ejemplo $p > 3/4$ cuando los pagos en $C$ suman $2(1-p)$ frente a $2p$, ajustando las utilidades de coordinación). Si la probabilidad de que amanezca sociable es muy baja, J1 prefiere no arriesgarse y el equilibrio cambia!

## Ejemplo 2: Cournot con Costos Privados y Subastas

En el duopolio de Cournot ($P = a - Q$), la Firma 1 tiene costo conocido $c$, pero la Firma 2 tiene costo privado: puede ser eficiente ($c_B$) con probabilidad $\theta$ o ineficiente ($c_A$) con probabilidad $1 - \theta$.
* La Firma 2 sabe su propio costo, así que tiene **dos** mejores respuestas: $q_2^*(c_B)$ y $q_2^*(c_A)$.
* La Firma 1 no sabe con quién compite, así que maximiza su ganancia frente al **promedio esperado** de lo que producirá la Firma 2: $\theta q_2^*(c_B) + (1-\theta) q_2^*(c_A)$.

En una **subasta de primer precio en sobre cerrado**, cada postor conoce su valoración privada $v_i \sim U[0, 1]$ y puja $b_i(v_i)$. Si pujas justo tu valor ($b = v$), aunque ganes obtienes ganancia cero! Por eso todos **recortan su puja por debajo de su valoración** ( $b^*(v) = \frac{n-1}{n} v$; con dos postores, $b^*(v) = v/2$ ), balanceando el margen ganado si triunfas contra el riesgo de perder la subasta. En una **subasta doble** (comprador y vendedor envían precios simultáneos), el equilibrio lineal clásico de Chatterjee-Samuelson da $p_b = \frac{2}{3} v_b + \frac{1}{12}$ y $p_s = \frac{2}{3} v_s + \frac{1}{4}$, y por el **Principio de Revelación** de Myerson cualquier mecanismo complejo puede replicarse pidiendo que todos digan la verdad con incentivos bien diseñados.

## Mini-glosario

* **Transformación de Harsanyi:** método que convierte un juego de información incompleta en uno de información imperfecta introduciendo un movimiento inicial de la Naturaleza que asigna los tipos privados.
* **Tipo:** conjunto de características privadas de un jugador (como su costo marginal o valoración) relevantes para sus pagos.
* **Equilibrio de Bayes-Nash:** perfil de estrategias dependientes del tipo donde cada jugador maximiza su pago esperado condicional a su información privada y a sus creencias sobre los tipos rivales.

## Referencias

* Harsanyi, J. C. (1967). Games with incomplete information played by "Bayesian" players, Part I. *Management Science*, 14(3), 159-182.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
