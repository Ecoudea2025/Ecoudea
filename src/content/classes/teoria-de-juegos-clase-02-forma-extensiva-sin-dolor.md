---
title: "Clase 02: Árboles de Decisión (Sin Morir con los Grafos)"
course: "teoria-de-juegos"
order: 2
classType: "clase"
description: "Traducción sin dolor de la forma extensiva: nodos, precedencia, conjuntos de información, azar y el Caballo de Selten."
math: true
unit: "Unidad 1: Estructura Teórica"
bloom: [entender, aplicar, analizar]
conceptos: ["Forma extensiva", "Conjunto de información", "Información perfecta", "Caballo de Selten"]
---

> **Recorderis:** Antes de formalizar árboles, ten claros los dilemas base de la [Clase 01](/cursos/teoria-de-juegos/teoria-de-juegos-clase-01-introduccion-dilemas "Dilema del Prisionero, Batalla de los Sexos y Carta Más Alta"). Con el árbol listo, en la [Clase 03](/cursos/teoria-de-juegos/teoria-de-juegos-clase-03-forma-estrategica-estrategia "Conversión de forma extensiva a matriz estratégica") aprenderás a extraer todas las estrategias puras.

## El Chiste de Escribir un Dibujo en Klingon

En la vida real, si quieres contar en qué orden ocurren las cosas en una partida, dibujas un árbol con flechas y listo. Pero los libros clásicos de Teoría de Juegos sienten una necesidad irresistible de convertir ese dibujo en una sextupla con pinta de conjuro medieval:

$$
\begin{aligned}
\Gamma = \left\{ N, \{K_i\}_{i=0}^n, R, \{H_i\}_{i=1}^n, \{A(x)\}_{x \in K \setminus Z}, \{\pi_i(z)\}_{z \in Z} \right\}
\end{aligned}
$$

Seamos honestos: nadie en la calle dibuja una negoción diciendo *"considere la relación binaria de precedencia estricta $R$ sobre $K$"*. Esa notación existe únicamente para que una computadora o un árbitro matemático pueda verificar sin ambigüedades tres preguntas muy simples: **de quién es el turno, qué sabe cuando le toca mover y cuánto gana al final**. Así que no te asustes cuando veas $\Gamma$ en el parcial; aquí tienes la traducción exacta para que lo leas como si fuera español.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/anatomia-arbol-extensivo-light.svg" alt="Anatomía de un árbol de decisión en forma extensiva" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/anatomia-arbol-extensivo-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## Traductor de Jeroglíficos de la Forma Extensiva

Cada símbolo de esa fórmula gigante corresponde a una pieza visual del árbol que ves arriba. Memoriza la idea visual, no la letra aislada:

| Símbolo del parcial | Traducción callejera | Qué debes mirar en el dibujo |
| :--- | :--- | :--- |
| $N = \{0, 1, \ldots, n\}$ | Los jugadores (el $0$ es la suerte) | Quienes deciden; $0$ tira dados o cartas |
| $K$ y $x_0$ | Todos los puntos del árbol y la raíz | Cada bolita del diagrama; $x_0$ es el inicio |
| $Z$ y $K \setminus Z$ | Las salidas finales vs. turnos activos | Hojas con pagos vs. bolitas con flechas |
| $x R y$ y $P(x)$ | Quién pasó antes y el papá directo | Si $x$ está más a la izquierda en la misma ruta |
| $K_i$ | Los turnos del jugador $i$ | Bolitas etiquetadas con el número del jugador $i$ |
| $H_i$ y $h \in H_i$ | Las "nubes de duda" del jugador $i$ | Bolitas unidas por línea punteada |
| $A(x)$ | Los botones disponibles en $x$ | Etiquetas de las flechas que salen de $x$ |
| $\pi_i(z)$ | La factura final | Los números al extremo derecho de cada rama |

## El Secreto de las Líneas Punteadas: Conjuntos de Información

Si solo te llevas una cosa técnica de esta clase, que sea esta: **la línea punteada (conjunto de información $h$ ) representa la ignorancia de un jugador**. Cuando dos o más bolitas de un mismo jugador están conectadas por una línea punteada (o encerradas en un óvalo), significa que el jugador **sabe que le toca mover**, pero **no sabe en cuál de esas bolitas está parado** porque no vio lo que pasó justo antes.

De aquí nacen dos reglas de sentido común que a los profesores les encanta preguntar en falso y verdadero:
1. Si dos nodos están en la misma nube de duda $h$, deben pertenecer al mismo jugador y tener exactamente **las mismas acciones disponibles** ($A(x) = A(y)$). ¿Por qué? Porque si en la bolita de arriba tuvieras 3 botones y en la de abajo solo 2, mirando los botones ya sabrías en cuál bolita estás y la nube de duda se rompería.
2. En **información perfecta**, cada bolita es su propia nube solitaria ($|h| = 1$). Todo el mundo ve todo el tablero, como en el ajedrez o las damas. En **información imperfecta**, hay al menos una nube con dos o más bolitas ($|h| \ge 2$), como en el póker o en cualquier decisión simultánea.

## Cómo Dibujar Algo Simultáneo en un Árbol

¿Cómo dibujas el juego de Cara o Sello (*Matching Pennies*) si las flechas de un árbol siempre van una después de la otra? Muy fácil: haces trampa visual. Dibujas al Jugador 1 moviendo primero ( $Cara$ o $Sello$), y luego dibujas al Jugador 2 en ambas ramas **conectando sus dos bolitas con una línea punteada**. Al conectarlas, le estás diciendo al modelo: *"el Jugador 2 mueve después en el papel, pero como no vio qué eligió el Jugador 1, estratégicamente es idéntico a mover al mismo tiempo"*.

## El Caballo de Selten (1975): Tres Jugadores y Memoria Corta

Reinhard Selten (Premio Nobel) inventó un árbol famoso de tres jugadores para probar que un mismo jugador puede tener incertidumbre sobre qué pasó antes de su turno. En el **Caballo de Selten**, el Jugador 1 elige $B$ o $C$: si elige $B$, el juego va directamente al Jugador 3; si elige $C$, le pasa el turno al Jugador 2, quien elige entre terminar el juego con $C'$ (pago $(1,1,1)$) o bajar con $B'$ hacia el Jugador 3. Cuando al Jugador 3 le toca elegir entre $I$ y $D$, **sabe que está en su conjunto de información $h \in H_3$, pero no sabe si llegó por la ruta $B$ del Jugador 1 o por la ruta $(C, B')$ pasando por el Jugador 2**.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/caballo-selten-light.svg" alt="Árbol del Caballo de Selten con tres jugadores" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/caballo-selten-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

Mira la elegancia del diagrama: los dos nodos del Jugador 3 están unidos por la línea punteada $h \in H_3$ (uno tras $B$ y el otro tras $(C, B')$), mientras que la rama $(C, C')$ termina antes con $(1,1,1)$. Ese simple dibujo captura la esencia de las organizaciones grandes: muchas veces el gerente (Jugador 3) debe decidir entre $I$ y $D$ sin saber si la situación vino de una decisión directa de ventas (Jugador 1 eligiendo $B$) o de la cadena ventas–producción (Jugador 1 eligiendo $C$ y Jugador 2 eligiendo $B'$).

## Mini-glosario

* **Forma extensiva:** representación gráfica en árbol que detalla el orden cronológico de los movimientos, el azar, la información disponible y los pagos terminales.
* **Conjunto de información:** colección de nodos de decisión indistinguibles entre sí para el jugador que tiene el turno en ese momento.
* **Información perfecta:** propiedad de un juego secuencial en la que todo jugador conoce la historia exacta de jugadas previas cada vez que decide.

## Referencias

* Selten, R. (1975). Reexamination of the perfectness concept for equilibrium points in extensive games. *International Journal of Game Theory*, 4(1), 25-55.
* Vega-Redondo, F. (2003). *Economics and the Theory of Games*. Cambridge University Press.
