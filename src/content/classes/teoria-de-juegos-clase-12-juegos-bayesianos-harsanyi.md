---
title: "Clase 12: ¿Y Si No Sé Quién Eres? Juegos Bayesianos y Harsanyi"
course: "teoria-de-juegos"
order: 16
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

Cuando no conoces los pagos o características del rival (**información incompleta**), parece imposible analizar el juego porque ni siquiera sabes qué tabla de pagos escribir! Aquí **John Harsanyi (1967-1968)** ganó el Premio Nobel con uno de los trucos más ingeniosos de la historia: **inventar que el azar (la Naturaleza, jugador $0$) sorteó en secreto el "tipo" $\theta_i$ de cada jugador antes de empezar**. Cada jugador mira su propia tarjeta de identidad (su tipo), pero solo conoce la **distribución de probabilidad** sobre la tarjeta del otro. Así, un misterio sobre reglas se transforma en un juego normal con azar!

## Traductor de Jeroglíficos: El Equilibrio de Bayes-Nash (EBN)

En los apuntes verás un montón de subíndices ($\theta_i \in \Theta_i$, $p(\theta_{-i} \mid \theta_i)$, evaluación *ex ante*, *interim* y *ex post*). Traduzcámoslo a lógica limpia:
* **Tu estrategia ya no es una sola acción, sino una regla para cada personalidad que te pudo tocar**: *"si soy tipo costos bajos hago $X$; si soy tipo costos altos hago $Y$"*.
* **Equilibrio de Bayes-Nash:** sabiendo cuál es **tu** tipo $\theta_i$, eliges la acción que maximiza tu **pago esperado** frente a las probabilidades de los posibles tipos del rival y sus respectivas estrategias.

## Ejemplo 1: Batalla de los Sexos con Preferencia Privada

Retomemos la Batalla de los Sexos de la Clase 01, pero con información incompleta: **Ella (Jugador 1)** conoce su propio tipo privado —puede ser **fan del fútbol** ($t_{11}$, con probabilidad $p$) o **fan de compras/cine** ($t_{12}$, con probabilidad $1-p$)— y juega la estrategia separadora $s_1^* = (F \text{ si } t_{11},\; C \text{ si } t_{12})$. **Él (Jugador 2)** ignora el tipo de Ella y solo conoce la creencia $p = \Prob(\text{Ella es fan del fútbol})$.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/bayes-nash-batalla-umbral-light.svg" alt="Umbral de probabilidad p mayor a 3/4 en la Batalla de los Sexos bayesiana" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/bayes-nash-batalla-umbral-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

Calculemos el pago esperado de Él (Jugador 2) frente a la estrategia $s_1^*$ de Ella, tal como muestra la figura:
* Si Él elige **Fútbol ($F$)**: se coordina cuando Ella es $t_{11}$ (gana $2$) y queda solo si es $t_{12}$ (gana $0$), por lo que $\E[\pi_2(F)] = 2p + 0(1-p) = 2p$.
* Si Él elige **Compras/Cine ($C$)**: gana $1$ si Ella es $t_{11}$ y $3$ si Ella es $t_{12}$, por lo que $\E[\pi_2(C)] = 1p + 3(1-p) = 3 - 2p$.
* **Umbral crítico $p^*$:** igualando ambos pagos esperados, $2p = 3 - 2p \implies 4p = 3 \implies p^* = 3/4$ (donde ambos dan $1.5$). Si $p > 3/4$, la mejor respuesta de Él es elegir **$F$**; si $p < 3/4$, elige **$C$**. Si la probabilidad de que Ella sea fan del fútbol cae por debajo de $3/4$, Él prefiere asegurar $C$ y el equilibrio cambia.

## Ejemplo 2: Cournot con Costos Privados y Subastas

En el duopolio de Cournot ($P = a - Q$), la Firma 1 tiene costo conocido $c$, pero la Firma 2 tiene costo privado: puede ser eficiente ($c_B$) con probabilidad $\theta$ o ineficiente ($c_A$) con probabilidad $1 - \theta$.
* La Firma 2 sabe su propio costo, así que tiene **dos** mejores respuestas: $q_2^*(c_B)$ y $q_2^*(c_A)$.
* La Firma 1 no sabe con quién compite, así que maximiza su ganancia frente al **promedio esperado** de lo que producirá la Firma 2: $\theta q_2^*(c_B) + (1-\theta) q_2^*(c_A)$.

En una **subasta de primer precio en sobre cerrado**, cada postor conoce su valoración privada $v_i \sim U[0, 1]$ y puja $b_i(v_i)$. Si pujas justo tu valor ($b = v$), aunque ganes obtienes ganancia cero! Por eso todos **recortan su puja por debajo de su valoración** ($b^*(v) = \frac{n-1}{n} v$; con dos postores, $b^*(v) = v/2$), balanceando el margen ganado si triunfas contra el riesgo de perder la subasta. En una **subasta doble** (comprador y vendedor envían precios simultáneos), el equilibrio lineal clásico de Chatterjee-Samuelson da $p_b = \frac{2}{3} v_b + \frac{1}{12}$ y $p_s = \frac{2}{3} v_s + \frac{1}{4}$, y por el **Principio de Revelación** de Myerson cualquier mecanismo complejo puede replicarse pidiendo que todos digan la verdad con incentivos bien diseñados.

## Mini-glosario

* **Transformación de Harsanyi:** método que convierte un juego de información incompleta en uno de información imperfecta introduciendo un movimiento inicial de la Naturaleza que asigna los tipos privados.
* **Tipo:** conjunto de características privadas de un jugador (como su costo marginal o valoración) relevantes para sus pagos.
* **Equilibrio de Bayes-Nash:** perfil de estrategias dependientes del tipo donde cada jugador maximiza su pago esperado condicional a su información privada y a sus creencias sobre los tipos rivales.

## Referencias

* Harsanyi, J. C. (1967). Games with incomplete information played by "Bayesian" players, Part I. *Management Science*, 14(3), 159-182.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
