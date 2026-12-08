---
title: "Clase 09: Amenazas Vacías y Subjuegos (Sin Sufrir con el Sombrerito)"
course: "teoria-de-juegos"
order: 11
classType: "clase"
description: "Por qué el Equilibrio de Nash acepta amenazas no creíbles, inducción hacia atrás (Zermelo) y Equilibrio Perfecto en Subjuegos (Selten) sin dolor."
math: true
unit: "Unidad 3: Juegos Dinámicos y Refinamientos"
bloom: [entender, aplicar, analizar]
conceptos: ["Amenaza no creíble", "Subjuego propio", "Inducción hacia atrás", "Equilibrio Perfecto en Subjuegos"]
---

> **Recorderis:** Volvemos a los árboles de la [Clase 02](/cursos/teoria-de-juegos/teoria-de-juegos-clase-02-forma-extensiva-sin-dolor "Conjuntos de información y estructura del árbol") para limpiar los [Equilibrios de Nash](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas "Equilibrios en forma estratégica que esconden amenazas vacías") que dependen de amenazas no creíbles mediante subjuegos e inducción hacia atrás. Practica esto en el [Taller 3](/cursos/teoria-de-juegos/teoria-de-juegos-practica-03-taller-3 "Práctica 3: Subjuegos y ENPS").

## El Detector de Mentiras de la Teoría de Juegos

En el fútbol o en los negocios todo el mundo habla duro antes del partido: *"si entras a mi barrio a vender empanadas, regalo las mías para quebrarte aunque yo pierda plata"*. Suena terrible, ¿cierto? Ahora pregúntate: **si de verdad monto mi carrito de empanadas mañana al frente del tuyo, ¿de verdad vas a botar tu propia plata solo por venganza?**

En la Unidad 2, cuando aplastamos el árbol en una matriz, el **Equilibrio de Nash** cometía un error ingenuo: aceptaba esa amenaza como válida! En el juego de entrada de la Clase 01, ($No\ entrar, Pelear$) es un Equilibrio de Nash porque si el monopolista promete `Pelear`, el entrante se asusta y elige `No entrar`, y como nunca entra, el monopolista jamás tiene que cumplir su amenaza loca.

Reinhard Selten (1965) dijo: *"basta de comer cuento"*. Una estrategia solo es creíble si el jugador **de verdad la ejecutaría en caso de llegar a ese nodo**. A ese filtro anti-humo lo llamó **Equilibrio Perfecto en Subjuegos (ENPS)**.

## Inducción hacia Atrás: Resolver Como los Ajedrecistas

Cuando todo el mundo ve todas las jugadas previas (**información perfecta**), el truco para cazar amenazas falsas es ridículamente fácil: **empieza por el final del árbol y camina hacia atrás** (Teorema de Zermelo, 1913). En el último turno de todos, el jugador no tiene excusa: simplemente agarra el pago más alto. Sabiendo lo que hará ese último jugador, retrocedes un paso y ves qué le conviene al penúltimo, y así hasta llegar a la raíz.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/subjuegos-ejemplo2-enps-light.svg" alt="Descomposición de un árbol de tres etapas en subjuegos propios para hallar el ENPS" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/subjuegos-ejemplo2-enps-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

Mira el ejemplo de la figura de arriba (un clásico de los parciales de UdeA):
1. En el último nodo (derecha arriba), el Jugador 1 compara $C$ ($0$) contra $F$ ($3$). Obvio elige **$F$** ($3 > 0$).
2. Retrocedemos al nodo del Jugador 2: sabe que si baja hacia $B$, el Jugador 1 va a elegir $F$ y le dejará **$0$**. En cambio, si elige $E$ se lleva **$1$** seguro. Así que elige **$E$** ($1 > 0$).
3. Retrocedemos a la raíz (Jugador 1): sabe que si juega $A$, el Jugador 2 jugará $E$ y le dará **$1$**. Pero si juega $D$ se lleva **$2$** de una vez. Así que elige **$D$** ($2 > 1$).

El único equilibrio creíble es **($(D, F), E$)**. Fíjate en el detalle vital del examen: aunque en equilibrio el juego termina en $D$ en el primer paso, **tienes que escribir la $F$ dentro del plan del Jugador 1**, porque $F$ es lo que explica por qué el Jugador 2 eligió $E$, y eso a su vez explica por qué el Jugador 1 eligió $D$. El perfil `((D, C), E)` también es Equilibrio de Nash, pero es basura porque promete jugar $C$ ($0 < 3$).

## Traductor de Jeroglíficos: Qué Es Eso de $\widehat{K}$, $\hat{h}$ y $\widehat{\Gamma}$

Cuando el árbol tiene partes simultáneas (líneas punteadas), ya no puedes ir bolita por bolita desde el final. Necesitas cortar **pedazos autocontenidos del árbol**, llamados **subjuegos propios**. Y aquí es donde los apuntes del curso sacan la artillería pesada de sombreritos sobre las letras ( $\widehat{K} \subset K$, $\hat{h}$, $\widehat{\Gamma}$, condiciones `s.1` y `s.2`). Como si ponerle un sombrero a la `K` hiciera más profunda una regla de sentido común!

Traduzcamos esas dos condiciones técnicas al español sin dolor:
* **Regla `s.1` (Arranca limpio y llévate todo hasta el final):** un subjuego $\widehat{\Gamma}$ empieza en una única bolita solitaria ($|\hat{h}| = 1$) y se lleva **todas** las ramas que cuelgan de ella hasta las hojas finales $Z$.
* **Regla `s.2` (Prohibido serruchar una nube de duda):** si una línea punteada (conjunto de información $h$ ) tiene una bolita dentro de tu pedazo y otra bolita por fuera, **no puedes cortar por ahí**. Un subjuego nunca puede partir en dos una nube de duda, porque destruirías la ignorancia del jugador que está moviendo.

Un perfil de estrategias es **Equilibrio Perfecto en Subjuegos (ENPS)** si y solo si forma un **Equilibrio de Nash dentro de cada uno de los subjuegos del árbol**, incluido el árbol completo. En pocas palabras: *cero amenazas vacías en ningún rincón del árbol, llegues o no llegues allí*.

## Mini-glosario

* **Amenaza no creíble:** promesa de tomar una acción futura que perjudicaría al propio jugador si llegara el momento de ejecutarla.
* **Subjuego:** porción de un árbol en forma extensiva que inicia en un conjunto de información unitario, incluye a todos sus descendientes y no corta ningún conjunto de información.
* **Equilibrio Perfecto en Subjuegos:** perfil estratégico que induce un Equilibrio de Nash en cada subjuego del juego original.

## Referencias

* Selten, R. (1965). Spieltheoretische Behandlung eines Oligopolmodells mit Nachfrageträgheit. *Zeitschrift für die gesamte Staatswissenschaft*, 121(2), 301-324.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
