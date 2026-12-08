---
title: "Clase 03: De Árbol a Tabla: Qué Es Realmente una Estrategia"
course: "teoria-de-juegos"
order: 3
classType: "clase"
description: "Diferencia vital entre acción y estrategia, paso de forma extensiva a forma estratégica G(Gamma) y por qué las matrices explotan en tamaño."
math: true
unit: "Unidad 1: Estructura Teórica"
bloom: [entender, aplicar, analizar]
conceptos: ["Forma estratégica", "Estrategia pura", "Plan completo de acción", "Representación normal"]
---

> **Recorderis:** Aquí convertimos los árboles y conjuntos de información de la [Clase 02](/cursos/teoria-de-juegos/teoria-de-juegos-clase-02-forma-extensiva-sin-dolor "Nodos, ramas y conjuntos de información en Γ") en matrices estratégicas $G(\Gamma)$. Luego usaremos estas matrices para eliminar jugadas malas en la [Clase 04](/cursos/teoria-de-juegos/teoria-de-juegos-clase-04-dominancia-eieeed-racionalizabilidad "Dominancia estricta y EIEED") y practicar en el [Taller 1](/cursos/teoria-de-juegos/teoria-de-juegos-practica-01-taller-1 "Problemas 1 a 10 de árboles y matrices").

## El Error Número Uno del Primer Parcial

Si hay un error que tumba a la mitad del salón en el primer parcial, es confundir **acción** con **estrategia**. En español cotidiano decimos *"mi estrategia es cobrar barato"* o *"mi estrategia es ir a cine"*. En Teoría de Juegos, eso casi siempre es una **acción**, no una estrategia.

Una **estrategia pura** es como dejarle a tu abogado o a un bot de WhatsApp un manual de instrucciones tan completo que, pase lo que pase en el juego, el bot sepa exactamente qué botón presionar en **cada una** de tus nubes de duda ($h \in H_i$). Incluso si tú mismo planeas cortar el juego en la primera jugada y crees que nunca vas a llegar a la tercera ronda, tu estrategia **igual tiene que decir qué harías si llegaras allí**. ¿Por qué? Porque tu rival necesita saber qué harías en esa rama hipotética para decidir si te empuja hacia allá o no.

## Qué Diablos Significa $G(\Gamma)$

Cuando el profesor escribe $G(\Gamma) = \{N, \{S_i\}_{i=1}^n, \{u_i\}_{i=1}^n\}$, lo único que está haciendo es **aplastar el árbol $\Gamma$ para meterlo en una tabla de Excel** (la **forma estratégica o normal**). En lugar de mirar paso a paso quién mueve después de quién, cada jugador entrega por adelantado su guion completo $s_i \in S_i$ al árbitro, el árbitro simula el árbol de principio a fin y reparte los pagos $u_i(s_1, \ldots, s_n)$.

| Símbolo en $G(\Gamma)$ | Traducción sin anestesia | Ejemplo rápido |
| :--- | :--- | :--- |
| $S_i$ | Catálogo de todos tus guiones posibles | Todas las combinaciones de tus turnos |
| $s_i \in S_i$ | Un guion completo elegido por $i$ | *"Si entro, y si vuelve a tocarme, cedo"* |
| $s_{-i}$ | Los guiones de todo el mundo menos $i$ | Lo que hacen tus rivales |
| $u_i(s_1, \ldots, s_n)$ | Tu pago al cruzar todos los guiones | La celda correspondiente de la matriz |

## Cómo Contar Cuántas Estrategias Tiene un Jugador

La regla combinatoria es directa y te salva la vida al construir matrices: si el jugador $i$ tiene $m$ conjuntos de información distintos ($h_1, h_2, \ldots, h_m$), y en cada uno tiene $|A(h_k)|$ acciones disponibles, entonces su número total de estrategias puras es el producto:

$$
\begin{aligned}
|S_i| = \prod_{h \in H_i} |A(h)|
\end{aligned}
$$

Apliquémoslo a la **Batalla de los Sexos Secuencial** (Clase 01):
* **Jugador 1 (Él):** solo decide una vez en la raíz ( $F$ o $C$ ). Tiene $|S_1| = 2$ estrategias: $S_1 = \{F, C\}$.
* **Jugador 2 (Ella):** tiene **dos** conjuntos de información distintos, porque ve si él fue a Fútbol o a Cine. En cada uno elige $F$ o $C$. Por tanto, tiene $2 \times 2 = 4$ estrategias completas:
  1. $FF$: ir a Fútbol pase lo que pase.
  2. $FC$: imitarlo siempre (ir a $F$ si él va a $F$, ir a $C$ si él va a $C$ ).
  3. $CF$: llevarle la contraria siempre.
  4. $CC$: ir a Cine pase lo que pase.

Al cruzar las $2$ estrategias de Él con las $4$ estrategias de Ella, obtenemos la matriz $2 \times 4$ de la forma normal:

| Él \ Ella | $FF$ | $FC$ | $CF$ | $CC$ |
| :--- | :--- | :--- | :--- | :--- |
| $F$ | ($2, 1$) | ($2, 1$) | ($0, 0$) | ($0, 0$) |
| $C$ | ($0, 0$) | ($1, 2$) | ($0, 0$) | ($1, 2$) |

Fíjate en algo curioso: en la fila $F$, las columnas $FF$ y $FC$ dan exactamente lo mismo ($(2, 1)$) porque la diferencia entre ambas solo se nota si Él hubiera jugado $C$. Cuando aplastes un árbol en matriz, verás filas o columnas con pagos repetidos: eso es completamente normal y es la señal de que hay ramas que no se alcanzan bajo ciertas jugadas.

## ¿Por Qué No Usamos Siempre Matrices Gigantes?

Porque las matrices sufren una **explosión combinatoria**. En un juego tan sencillo como el ajedrez, la forma estratégica tendría más filas que átomos en el universo observable. Además, al aplastar el árbol en una tabla, **se pierde visualmente el orden temporal** de quién movió primero, lo que luego abre la puerta a amenazas vacías (tema estrella de la Unidad 3). Por eso usamos matrices para juegos simultáneos o árboles chiquitos, y guardamos los árboles para juegos dinámicos largos.

## Mini-glosario

* **Forma estratégica:** representación tabular o funcional de un juego que resume a cada jugador, su conjunto completo de estrategias y la función de pagos resultante.
* **Estrategia:** regla contingente completa que asigna una acción válida a cada conjunto de información del jugador.
* **Perfil estratégico:** vector ordenado que reúne exactamente una estrategia elegida por cada uno de los jugadores del juego.

## Referencias

* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Myerson, R. B. (1991). *Game Theory: Analysis of Conflict*. Harvard University Press.
