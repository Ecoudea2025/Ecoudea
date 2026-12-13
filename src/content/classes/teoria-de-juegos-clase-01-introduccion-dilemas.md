---
title: "Clase 01: ¿Qué es Pensar Estratégicamente? Dilemas Reales"
course: "teoria-de-juegos"
order: 1
classType: "clase"
description: "Introducción intuitiva a la Teoría de Juegos: Dilema del Prisionero, Batalla de los Sexos, Entrada al Mercado, Matching Pennies y Carta Más Alta."
math: true
unit: "Unidad 1: Estructura Teórica"
bloom: [recordar, entender, aplicar]
conceptos: ["Interacción estratégica", "Dilema del Prisionero", "Batalla de los Sexos", "Matching Pennies"]
---

> **Ruta del curso:** Esta clase abre la Unidad 1. A continuación pasamos a dibujar estos dilemas como árboles en [Forma Extensiva](/cursos/teoria-de-juegos/teoria-de-juegos-clase-02-forma-extensiva-sin-dolor "Cómo dibujar nodos, ramas y conjuntos de información") y luego a resumirlos en [Forma Estratégica](/cursos/teoria-de-juegos/teoria-de-juegos-clase-03-forma-estrategica-estrategia "Diferencia entre acción y estrategia pura"). Practica estos conceptos en el [Taller 1](/cursos/teoria-de-juegos/teoria-de-juegos-practica-01-taller-1 "Ejercicios resueltos de la Unidad 1 y 2").

## El Problema de No Estar Solo en el Mundo

Imagina que vas caminando por la avenida Oriental en hora pico y otro peatón viene de frente. Si tú te mueves a la derecha y él se mueve a tu derecha (su izquierda), ambos chocan en el baile incómodo de toda la vida. El resultado de tu paso no depende solo de tus piernas: depende de lo que el otro crea que tú vas a hacer. Bienvenido a la Teoría de Juegos. Aquí no existen decisiones en el vacío. Cada jugador tiene **pagos** (utilidad, plata, años de cárcel, goles) que dependen del cruce entre su decisión y la de los demás.

Para arrancar sin una sola letra griega intimidante, vamos a mirar cinco historias clásicas que aparecen en absolutamente todos los parciales, en la vida empresarial y hasta en el fútbol. Si entiendes estas cinco historias, ya tienes medio curso en el bolsillo.

## 1. El Dilema del Prisionero: Cuando Ser Listo Te Arruina

Dos socios caen capturados por un delito grave, pero la fiscalía solo tiene pruebas suficientes para meterlos un año a la cárcel por un delito menor. Los separan en cuartos distintos y a cada uno le ofrecen el mismo trato: si delatas a tu socio ($C$, confesar) y él se queda callado ($NC$, no confesar), tú sales libre ($0$ años) y a él le caen $12$ años. Si ambos se delatan, a cada uno le caen $10$ años. Si ambos aguantan callados, solo les dan $1$ año a cada uno.

| Jugador 1 \ Jugador 2 | Confesar ($C$) | No confesar ($NC$) |
| :--- | :--- | :--- |
| Confesar ($C$) | ($-10, -10$) | ($0, -12$) |
| No confesar ($NC$) | ($-12, 0$) | ($-1, -1$) |

Piénsalo fríamente desde el cuarto del Jugador 1, sin romanticismos de película de mafia:
* Si tu socio confiesa, a ti te conviene confesar ($-10$ es mejor que $-12$).
* Si tu socio NO confiesa, a ti también te conviene confesar ($0$ es mejor que $-1$).

Conclusión brutal: hagas lo que haga tu socio, **confesar siempre te paga más**. Como el juego es simétrico, tu socio piensa exactamente igual. Terminan ambos con $10$ años de cárcel cuando callados habrían pagado apenas $1$ año. Este es el corazón de las guerras de precios, la contaminación ambiental y el dopaje deportivo: la racionalidad individual puede producir un desastre colectivo.

## 2. La Batalla de los Sexos: Querer Estar Juntos Pero en Planes Distintos

Una pareja quiere salir el viernes por la noche, pero se les descargó el celular y deben ir directo al lugar sin poder llamarse. Él prefiere Fútbol ($F$) y ella prefiere Cine ($C$). Pero por encima de todo, ambos detestan quedarse solos. Si van juntos a Fútbol, él recibe $2$ y ella $1$. Si van juntos a Cine, él recibe $1$ y ella $2$. Si cada uno termina por su lado, ambos sacan $0$.

| Él \ Ella | Fútbol ($F$) | Cine ($C$) |
| :--- | :--- | :--- |
| Fútbol ($F$) | ($2, 1$) | ($0, 0$) |
| Cine ($C$) | ($0, 0$) | ($1, 2$) |

Aquí no hay un único ganador obvio ni una jugada que sirva para todo. Si ambos logran coordinarse en $(F, F)$ o en $(C, C)$, ninguno quiere cambiar. Pero ¿qué pasa si uno decide antes que el otro? En la versión secuencial de la figura siguiente, **Ella (Jugador 1)** decide primero entre Estadio ($F$) y Compras ($C$), y luego **Él (Jugador 2)** observa su decisión y elige $F$ o $C$, con pagos $(3, 2)$ si van juntos a $F$, $(1, 1)$ en $(F, C)$, $(0, 0)$ en $(C, F)$ y $(2, 3)$ si van juntos a $C$. Al mover primero, Ella elige $F$ sabiendo que Él preferirá acompañarla al estadio ($2 > 1$), asegurando el Equilibrio Perfecto en Subjuegos en $(3, 2)$: quien mueve primero fija el terreno y captura la ventaja estratégica.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/batalla-sexos-secuencial-light.svg" alt="Árbol secuencial de la Batalla de los Sexos" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/batalla-sexos-secuencial-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## 3. Entrada al Mercado, Matching Pennies y Carta Más Alta

Estos tres mini-juegos completan el menú básico de la Unidad 1:

* **Juego simple de entrada:** Una aerolínea pequeña evalúa entrar a una ruta dominada por un monopolista que gana $2$ millones. Si entra y el monopolista acepta compartir ($C$), ganan ($1, 1$). Si entra y el monopolista desata una guerra predatoria ($P$), ambos pierden ($-1, -1$). Si no entra, quedan ($0, 2$). ¿Le crees al monopolista cuando grita por prensa que va a pelear si entras?
* **Matching Pennies (Cara o Sello):** Dos jugadores muestran una moneda al tiempo. Si coinciden (($Cara, Cara$) o ($Sello, Sello$) ), gana el Jugador 1 ($+1$ contra $-1$). Si salen distintas, gana el Jugador 2. Aquí no existe ninguna jugada fija estable: si el otro adivina tu patrón, estás frito. Es exactamente igual que patear un penalti o servir en tenis de mesa.
* **Carta Más Alta:** La Naturaleza reparte una carta alta ($A$) o baja ($B$) con probabilidad $1/2$ cada una al Jugador 1. El Jugador 1 ve su carta y decide si apostar ($Ap$) o retirarse ($R$). Si apuesta, el Jugador 2 (que **no vio la carta**) decide si igualar ($Ig$) o retirarse ($R$). Aquí aparece por primera vez el **farol** (*bluff*): apostar con carta baja para asustar al rival.

## Traductor de Jeroglíficos de la Clase 01

Antes de cerrar, mira cómo los manuales llaman a cosas obvias que acabas de entender:

| Lo que dice la lógica normal | Lo que escribe el libro | Qué significa en realidad |
| :--- | :--- | :--- |
| Personas en el conflicto | Conjunto $N$ | Lista de jugadores, incluyendo el azar |
| Lo que te toca al final | Pago $\pi_i$ o $u_i$ | El puntaje o plata de cada jugador |
| Juego con conflicto puro | Suma cero ($\pi_1 + \pi_2 = 0$) | Todo lo que uno gana, el otro lo pierde |
| No poder ver al otro | Decisión simultánea | Jugar sin saber qué eligió el rival |

## Mini-glosario

* **Utilidad:** medida numérica que resume qué tan deseable es un resultado final para un jugador, incorporando dinero, tiempo o riesgo.
* **Equilibrio:** situación estable en la que ningún jugador mejora cambiando su propia decisión de manera aislada.
* **Información asimétrica:** escenario en el que un jugador conoce un dato privado (como su carta o su costo) que el rival ignora.

## Referencias

* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Dixit, A., y Nalebuff, B. (2008). *The Art of Strategy*. W. W. Norton & Company.
