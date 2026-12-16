---
title: "Clase 13: Modo Detective (Equilibrio Bayesiano Perfecto)"
course: "teoria-de-juegos"
order: 17
classType: "clase"
description: "Equilibrio Bayesiano Perfecto (PBE): creencias en conjuntos de información, racionalidad secuencial, Regla de Bayes y Criterio Intuitivo de Cho-Kreps."
math: true
unit: "Unidad 4: Información Incompleta y Señalización"
bloom: [entender, aplicar, analizar, evaluar]
conceptos: ["Equilibrio Bayesiano Perfecto", "Conjetura", "Regla de Bayes", "Criterio Intuitivo"]
---

> **Recorderis:** El Equilibrio Bayesiano Perfecto (PBE) combina la credibilidad secuencial del [ENPS de la Clase 09](/cursos/teoria-de-juegos/teoria-de-juegos-clase-09-amenazas-no-creibles-enps "Racionalidad secuencial en subjuegos") con la incertidumbre sobre tipos de la [Clase 12](/cursos/teoria-de-juegos/teoria-de-juegos-clase-12-juegos-bayesianos-harsanyi "Naturaleza, tipos privados y creencias"). En la [Clase 14](/cursos/teoria-de-juegos/teoria-de-juegos-clase-14-senalizacion-beer-quiche-spence "Juegos de señalización") aplicaremos el PBE a Beer-Quiche y Spence.

## Por Qué el ENPS Se Queda Corto Cuando Hay Líneas Punteadas Grandes

En la Clase 09 vimos que el ENPS sirve para cazar amenazas vacías cortando subjuegos. Pero ¿qué pasa si la nube de duda (línea punteada) arranca casi desde arriba y **no hay ningún subjuego propio interno**? Entonces el ENPS no puede cortar nada y deja pasar jugadas absurdas sostenidas por creencias delirantes!

Para resolver juegos dinámicos donde los jugadores observan acciones y **actualizan sus sospechas en tiempo real**, Fudenberg y Tirole (1991) formalizaron el **Equilibrio Bayesiano Perfecto (PBE)**. Suena intimidante, pero es exactamente lo que hace un detective en una serie policial: *tener una hipótesis sobre qué está pasando ($\mu$), actuar de forma sensata según esa hipótesis, y actualizarla con la Regla de Bayes apenas veas una pista nueva*.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/pbe-ejemplo1-creencias-light.svg" alt="Árbol con conjunto de información y actualización de creencias en PBE" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/pbe-ejemplo1-creencias-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## Los 4 Requisitos del PBE Traducidos a Lógica Humana

En los libros aparecen los famosos **Requisitos 1, 2, 3 y 4** del PBE (a veces llamados PBE débil si se relaja algo fuera de ruta). Olvida la jerga pesada y léelos así:

1. **Requisito 1 (Tener una sospecha en cada nube de duda):** cada vez que un jugador llega a un conjunto de información $h$ con varias bolitas, debe asignarle una probabilidad $\mu(x \mid h) \ge 0$ a cada bolita $x \in h$, sumando $1$ entre todas. Traducción: *no vale decir "no sé qué pensar"; tienes que tener una corazonada cuantificada*.
2. **Requisito 2 (No hacer bobadas dado lo que sospechas):** en cada nube $h$, la acción que eliges debe maximizar tu pago esperado **usando tus sospechas $\mu$ de ese momento** y anticipando qué harán los demás después. Traducción: *prohibidas las amenazas no creíbles, incluso dentro de nubes de duda sin subjuego propio*.
3. **Requisito 3 (Si pasa lo que esperabas, usa la Regla de Bayes):** para cualquier nube $h$ que **sí se alcanza con probabilidad positiva** bajo el equilibrio, tus sospechas $\mu$ no pueden ser inventadas: deben calcularse aplicando la **Regla de Bayes** sobre las estrategias reales de los demás.
   $$
   \begin{aligned}
   \mu(x \mid h) = \frac{\Pr(x \mid \sigma^*)}{\sum_{x' \in h} \Pr(x' \mid \sigma^*)}
   \end{aligned}
   $$

4. **Requisito 4 (Qué hacer si el rival hace algo que "nunca" debía hacer):** si alguien se sale de la ruta de equilibrio y llegas a una nube donde la Regla de Bayes daría $0/0$ (porque nadie esperaba llegar allí), la teoría básica te deja poner **cualquier sospecha $\mu$ libremente**, siempre y cuando tu jugada siga siendo óptima bajo esa sospecha (Requisito 2).

## El Ejemplo Clásico de la Figura de Arriba

En el árbol de la figura: el Jugador 1 elige entre **$A$**, **$B$** o **$C$**. Si elige $A$, el juego termina de inmediato en $(0, 2)$. Si elige $B$ o $C$, el Jugador 2 entra a su conjunto de información $h \in H_2$ —con creencia $\mu = \Prob(B \mid h)$ y $1 - \mu = \Prob(C \mid h)$— y elige entre **$a$** o **$b$**:
* Si J2 elige **$a$**, obtiene pago $1$ tras $B$ (resultado $(2, 1)$) y pago $1$ tras $C$ (resultado $(1, 1)$), de modo que $\E[\pi_2(a) \mid \mu] = 1$ para **cualquier** creencia $\mu \in [0, 1]$.
* Si J2 elige **$b$**, obtiene $-1$ tras $B$ (resultado $(-1, -1)$) y $0$ tras $C$ (resultado $(-2, 0)$), de modo que $\E[\pi_2(b) \mid \mu] = -\mu \le 0 < 1$.
* Por racionalidad secuencial (Requisito 2), **$a$ domina estrictamente a $b$** sin importar qué sospeche J2; por tanto, la amenaza de jugar $b$ para forzar a J1 a elegir $A$ no es creíble (aunque $(A, b)$ era Equilibrio de Nash). Anticipando que J2 siempre jugará $a$, J1 elige **$B$** ($2 > 1 > 0$). Por la Regla de Bayes (Requisito 3), la única creencia consistente en trayectoria es $\mu = 1$, obteniendo el único PBE: **$(B, a)$ con $\mu = 1$** y pago $(2, 1)$.

## El Requisito 5 y el Criterio Intuitivo de Cho-Kreps (1987)

¿Cuál es el defecto del Requisito 4? Que a veces permite creencias tan paranoicas fuera de equilibrio que nadie con sentido común se las creería. Por eso Cho y Kreps (1987) agregaron el famoso **Criterio Intuitivo (Requisito 5)**: si un jugador se desvía y hace algo inesperado, **no puedes sospechar que es de un tipo al que esa desviación jamás le convendría ni siquiera en el mejor de los casos**. Si solo un tipo específico podría ganar desviándose, el receptor debe concluir al $100\%$ que el desviador es de ese tipo.

## Mini-glosario

* **Equilibrio Bayesiano Perfecto:** refinamiento del equilibrio en juegos dinámicos con información incompleta o imperfecta que exige racionalidad secuencial y consistencia bayesiana de creencias.
* **Conjetura:** distribución de probabilidad subjetiva que asigna un jugador sobre los nodos dentro de un mismo conjunto de información.
* **Criterio Intuitivo:** regla de refinamiento que descarta creencias fuera de equilibrio que asignan probabilidad positiva a tipos para los cuales el desvío está estrictamente dominado.

## Referencias

* Fudenberg, D., y Tirole, J. (1991). Perfect Bayesian equilibrium and sequential equilibrium. *Journal of Economic Theory*, 53(2), 236-260.
* Cho, I. K., y Kreps, D. M. (1987). Signaling games and stable equilibria. *The Quarterly Journal of Economics*, 102(2), 179-221.
