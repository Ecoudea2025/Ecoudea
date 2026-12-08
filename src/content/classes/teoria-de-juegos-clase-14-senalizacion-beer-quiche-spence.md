---
title: "Clase 14: Señalización, Beer & Quiche, Spence y Reputación"
course: "teoria-de-juegos"
order: 17
classType: "clase"
description: "Juegos de señalización: Desayuno en el Lejano Oeste (Beer & Quiche), modelo educativo de Spence (1973), Cheap Talk de Crawford-Sobel y reputación."
math: true
unit: "Unidad 4: Información Incompleta y Señalización"
bloom: [entender, aplicar, analizar, evaluar]
conceptos: ["Juego de señalización", "Equilibrio separador", "Equilibrio agrupador", "Cheap Talk"]
---

> **Recorderis:** Aquí aplicamos directamente el sistema de creencias y la racionalidad secuencial del [Equilibrio Bayesiano Perfecto (Clase 13)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-13-equilibrio-bayesiano-perfecto "Consistencia de Bayes y racionalidad secuencial") y los [Juegos Bayesianos (Clase 12)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-12-juegos-bayesianos-harsanyi "Tipos privados sorteados por la Naturaleza"). Cierra la unidad resolviendo el [Taller 4](/cursos/teoria-de-juegos/teoria-de-juegos-practica-04-taller-4 "Práctica 4: Bayes-Nash y señalización").

## Dime Qué Desayunas y Te Diré Si Me Retas a Duelo

En la vida real, quien tiene una cualidad oculta (ser un trabajador brillante, una empresa sólida o un tipo rudo del Lejano Oeste) no puede simplemente gritar *"créanme que soy buenísimo"*, porque cualquier charlatán diría lo mismo. Necesita enviar una **señal costosa** que sea más fácil de pagar para los buenos que para los impostores.

La estructura de todo **juego de señalización** tiene tres pasos exactos:
1. La **Naturaleza** sortea el tipo del **Emisor** (por ejemplo, Fuerte con $0.9$ o Débil con $0.1$ ).
2. El Emisor ve su tipo y envía un mensaje o señal (desayuna **Cerveza** o **Leche/Quiche**, o saca un **diploma universitario**).
3. El **Receptor** ve la señal (pero **no** el tipo original), actualiza sus sospechas $\mu$ usando el PBE (Clase 13) y decide si **retar a duelo** o **contratar**.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/desayuno-lejano-oeste-light.svg" alt="Árbol del juego de señalización Desayuno en el Lejano Oeste (Beer & Quiche)" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/desayuno-lejano-oeste-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>
## 1. Desayuno en el Lejano Oeste (*Beer & Quiche*, Cho y Kreps, 1987)

Un matón entra a un bar donde ya está sentado el Cliente 1. El Cliente 1 puede ser **Fuerte ($0.9$)** —a quien le encanta desayunar **Cerveza**— o **Débil ($0.1$)** —quien prefiere **Leche** (o *Quiche*)—. Ambos detestan pelear en un duelo, y el matón solo quiere pelear si sabe que el cliente es Débil (probabilidad de ser Débil mayor a $0.5$ ).

* **¿Hay equilibrio agrupador en Cerveza?** Sí! Si tanto el Fuerte como el Débil piden **Cerveza**, el matón al ver Cerveza no aprende nada nuevo ($\mu(\text{Débil} \mid \text{Cerveza}) = 0.1 < 0.5$) y decide **no pelear**. Para el Débil, sacrificar su leche favorita vale la pena si evita que le den una paliza. ¿Y qué pasaría si alguien pidiera Leche? Si el matón sospecha que quien pide Leche es Débil ($\mu \ge 0.5$), peleará contra él, cerrando el equilibrio agrupador en Cerveza.
* **¿Por qué el equilibrio agrupador en Leche falla el Criterio Intuitivo?** Si todos pidieran Leche, un tipo **Fuerte** podría pedir Cerveza: al Débil jamás le convendría pedir Cerveza ni aunque evitara el duelo? No, al Fuerte le gusta la cerveza y no teme el duelo tanto como perder su desayuno frente a un desviador, mientras al Débil pedir Cerveza si provoca duelo lo destruye. El Criterio Intuitivo limpia el juego y deja únicamente el agrupador en Cerveza!

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/senalizacion-ejemplo1-arbol-light.svg" alt="Ejemplo general de árbol de señalización con dos tipos y dos mensajes" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/senalizacion-ejemplo1-arbol-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>
## 2. El Mercado Laboral de Spence (1973): El Cartón como Filtro

Michael Spence (Premio Nobel) planteó la pregunta más incómoda de la universidad: *¿y si estudiar cálculo avanzado no te hiciera ni un poquito más productivo en una oficina, sino que solo sirviera para demostrarle a tu jefe que eres disciplinado y listo?*

Supón trabajadores de productividad Alta ($\theta_A$) o Baja ($\theta_B$). Sacar $e$ años de educación cuesta $c(e, \theta_A) = e / \theta_A$ para el listo y $c(e, \theta_B) = e / \theta_B$ para el menos hábil (**condición de cruce único**: estudiar cuesta **menos** al tipo alto). Así aparecen tres tipos de PBE:
* **Equilibrio separador:** los tipos altos estudian un nivel alto $e^*$ (donde el tipo bajo prefiere no estudiar y ganar poco antes que matarse estudiando) y el mercado los distingue perfectamente pagando $w_A = \theta_A$ y $w_B = \theta_B$.
* **Equilibrio agrupador (*pooling*):** todos eligen el mismo nivel de educación $e_p$ y todos cobran el salario promedio.
* **Equilibrio híbrido:** uno de los tipos mezcla entre dos señales mientras el otro mantiene una señal fija.

## 3. Cheap Talk (Crawford-Sobel) y Reputación (KMRW)

¿Qué pasa cuando hablar es **gratis** (no cuesta nada como sacar un título o tomar cerveza fea)? Eso es ***Cheap Talk*** (Crawford y Sobel, 1982). Si los intereses del Emisor y el Receptor están alineados, la palabra vale; mientras más conflicto de intereses exista entre ambos, más vaga y ruidosa se vuelve la comunicación (hasta colapsar en ruido puro donde nadie cree nada).

Por último, en el modelo **KMRW** (Kreps, Milgrom, Roberts y Wilson, 1982), basta una minúscula sospecha inicial ($\varepsilon > 0$) de que tu rival fuera un "tipo terco que siempre devuelve golpes (*Tit-for-Tat*)" para que incluso un jugador racional en un Dilema del Prisionero **finito** finja ser buena gente y coopere durante casi todas las rondas para cuidar su **reputación** hasta el último instante!

## Mini-glosario

* **Equilibrio separador:** equilibrio de señalización en el que cada tipo de emisor elige una señal distinta, revelando su identidad privada al receptor.
* **Equilibrio agrupador:** equilibrio de señalización en el que todos los tipos de emisor eligen la misma señal, manteniendo oculta la información privada.
* **Condición de cruce único:** supuesto según el cual el costo marginal de emitir una señal es estrictamente menor para el tipo más productivo.

## Referencias

* Spence, M. (1973). Job market signaling. *The Quarterly Journal of Economics*, 87(3), 355-374.
* Cho, I. K., y Kreps, D. M. (1987). Signaling games and stable equilibria. *The Quarterly Journal of Economics*, 102(2), 179-221.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
