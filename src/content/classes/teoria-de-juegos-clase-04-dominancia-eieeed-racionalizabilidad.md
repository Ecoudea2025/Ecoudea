---
title: "Clase 04: Eliminar Jugadas Bobas (Dominancia, EIEED y Racionalidad)"
course: "teoria-de-juegos"
order: 4
classType: "clase"
description: "Cómo resolver juegos descartando estrategias estrictamente dominadas (EIEED), conocimiento común de racionalidad y estrategias racionalizables."
math: true
unit: "Unidad 2: Forma Estratégica y Aplicaciones"
bloom: [entender, aplicar, analizar]
conceptos: ["Dominancia estricta", "EIEED", "Conocimiento común de racionalidad", "Racionalizabilidad"]
---

> **Recorderis:** Aplicamos el primer filtro de racionalidad sobre las matrices construidas en la [Clase 03](/cursos/teoria-de-juegos/teoria-de-juegos-clase-03-forma-estrategica-estrategia "Forma estratégica G(Γ) y espacio de estrategias"). Cuando la EIEED no baste para encontrar una solución única, pasaremos al [Equilibrio de Nash](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas "Equilibrio de Nash en estrategias puras y mixtas").

## La Regla Más Sensata del Mundo: No Seas Bobo

Antes de buscar equilibrios sofisticados, hay un filtro de sentido común que resuelve un montón de juegos en diez segundos: **si tienes una jugada que siempre te da menos plata que otra alternativa, haga lo que haga tu rival, bótala a la basura**. Ninguna persona con dos dedos de frente va a elegir voluntariamente una opción que pierde bajo todos los escenarios posibles.

En lenguaje formal, decimos que la estrategia $s_i$ está **estrictamente dominada** por $s_i'$ si para **cualquier** combinación posible de jugadas rivales $s_{-i}$, se cumple que $u_i(s_i', s_{-i}) > u_i(s_i, s_{-i})$. Ojo con el detalle del signo estricto ($>$): debe ganar siempre, sin ni siquiera un empate.

## Eliminación Iterativa de Estrategias Estrictamente Dominadas (EIEED)

Lo bonito empieza cuando el descarte se vuelve un efecto dominó. Supón que tú descartas una jugada boba tuya. Tu rival, que no es tonto, sabe que tú jamás harás esa jugada boba, así que la tacha de su mente. Con esa columna o fila borrada, de repente una jugada suya que antes parecía decente ahora se vuelve estrictamente dominada, así que él también la tacha. Y al tacharla él, tú puedes tachar otra tuya. Este proceso paso a paso se llama **EIEED** (sigla que parece nombre de ministerio, pero es solo *"tachar por turnos las jugadas que nunca convienen"*).

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/eieeed-ejemplo1-reduccion-light.svg" alt="Reducción paso a paso de una matriz 3x3 por EIEED" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/eieeed-ejemplo1-reduccion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

Veámoslo en acción con el ejemplo $3 \times 3$ mostrado en el diagrama:

| J1 \ J2 | $A$ | $B$ | $C$ |
| :--- | :--- | :--- | :--- |
| $X$ | $(2, 2)$ | $(1, 0)$ | $(0, 3)$ |
| $Y$ | $(4, 4)$ | $(7, 2)$ | $(6, 1)$ |
| $Z$ | $(3, 5)$ | $(2, 6)$ | $(8, 3)$ |

1. **Ronda 1 (mira al Jugador 1):** compara la fila $X$ con la fila $Y$. Frente a $A$, $4 > 2$; frente a $B$, $7 > 1$; frente a $C$, $6 > 0$. Por tanto, **$Y$ domina estrictamente a $X$** y tachamos la fila $X$.
2. **Ronda 2 (sin la fila $X$, mira al Jugador 2):** en las filas restantes ($Y$ y $Z$), compara las columnas para J2: frente a $Y$, $A$ paga $4 > 1$ (de $C$) y $B$ paga $2 > 1$; frente a $Z$, $A$ paga $5 > 3$ y $B$ paga $6 > 3$. Así, tanto $A$ como $B$ dominan estrictamente a $C$. Tachamos la columna $C$.
3. **Ronda 3 (quedan $Y, Z$ para J1 y $A, B$ para J2):** ahora para J1, en $A$ se cumple $4 > 3$ y en $B$ se cumple $7 > 2$. Por tanto, **$Y$ domina estrictamente a $Z$**. Tachamos la fila $Z$.
4. **Ronda 4 (solo queda la fila $Y$ con columnas $A$ y $B$):** para J2, $4 > 2$, así que **$A$ domina estrictamente a $B$**. Queda un único perfil sobreviviente: **$(Y, A)$** con pagos $(4, 4)$, que coincide exactamente con el resultado resaltado en el cuarto panel de la figura.

Lo clave aquí es una regla matemática brutal: **el orden en que taches estrategias estrictamente dominadas jamás cambia el resultado final**. Puedes empezar por J1 o por J2, y siempre llegarás al mismo conjunto sobreviviente. (Ojo: esto **no** es cierto si tachas estrategias *débilmente* dominadas, donde sí importa el orden).

## El Chiste del Conocimiento Común de Racionalidad

¿Qué supone la EIEED para funcionar en $k$ rondas? Supone **conocimiento común de racionalidad**: no solo que eres racional, sino que sabes que tu rival es racional, sabes que él sabe que tú eres racional, y así hasta el infinito. ¿Funciona siempre en la vida real? Pensemos en el juego de *"adivina dos tercios del promedio"* en clase: si todos eligen entre $0$ y $100$, por EIEED todo número arriba de $66.7$ es dominado, luego arriba de $44.4$, hasta colapsar en $0$. En la teoría gana $0$; en un salón con gente real que sabe que algunos compañeros no hacen cinco rondas de álgebra mental, suele ganar $20$ o $25$. La teoría te da el límite lógico limpio; la psicología te recuerda cuántas rondas aguanta la gente real.

## Estrategias Racionalizables: La Otra Cara de la Moneda

Para no enredarte con el término **racionalizabilidad** (Bernheim, 1984; Pearce, 1984): una estrategia es **racionalizable** si puedes inventarte una historia coherente sobre qué va a hacer el rival bajo la cual esa estrategia sea tu mejor respuesta, asumiendo que esa historia también es racionalizable para el rival. En juegos de dos jugadores, el conjunto de estrategias racionalizables coincide casi siempre con lo que sobrevive a la EIEED usando estrategias mixtas. En resumen: si no puedes justificar una jugada bajo ninguna creencia razonable, tampoco sirve.

## Mini-glosario

* **Dominancia estricta:** relación en la que una estrategia produce un pago estrictamente mayor que otra frente a cada posible perfil de estrategias de los rivales.
* **EIEED:** procedimiento de solución consistente en eliminar sucesivamente las estrategias estrictamente dominadas de cada jugador hasta que no queden más por descartar.
* **Conocimiento común:** propiedad de un hecho que todos los jugadores conocen, todos saben que todos lo conocen, y así de manera iterativa.

## Referencias

* Bernheim, B. D. (1984). Rationalizable strategic behavior. *Econometrica*, 52(4), 1007-1028.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
