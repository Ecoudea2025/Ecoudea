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

Un matón entra a un bar donde ya está sentado el Cliente 1. La Naturaleza sortea al Cliente 1 como **Débil ($D$)** con probabilidad $0.1$ o **Fuerte ($F$)** con probabilidad $0.9$. El Cliente 1 elige su desayuno: **Cerveza ($C$)** o **Leche ($L$)**; el matón observa el desayuno (con creencias $\mu = \Prob(D \mid C)$ y $\mu' = \Prob(D \mid L)$) y decide si **Pelear ($P$)** o **No pelear ($N$)**.

En la figura de arriba se leen los pagos exactos $(u_1, u_2)$:
* Al **Fuerte** le encanta la cerveza ($+1$ extra) y al **Débil** la leche ($+1$ extra), mientras que pelear les quita $2$ a ambos.
* El matón recibe $+1$ si pelea contra un Débil, $-1$ si pelea contra un Fuerte y $0$ si no pelea.

### Análisis operativo paso a paso

1. **Regla de decisión óptima del matón (Jugador 2):**
   Tras observar cualquier desayuno, el pago esperado de pelear es $\E[u_2(P)] = \mu(1) + (1-\mu)(-1) = 2\mu - 1$, frente a $\E[u_2(N)] = 0$. Por tanto:
   $$
   \begin{aligned}
   \text{El matón elige } P \iff 2\mu - 1 > 0 \iff \mu > \frac{1}{2}
   \end{aligned}
   $$
   Si $\mu < 1/2$ elige $N$, y si $\mu = 1/2$ es indiferente.

2. **PBE Agrupador en Cerveza ($(C, C)$):**
   * *Trayectoria:* ambos tipos piden $C$. Por la Regla de Bayes, $\mu = \Prob(D \mid C) = 0.1 < 1/2$, así que tras $C$ el matón elige **$N$**. Los pagos son $u_1(D) = 2$ y $u_1(F) = 3$.
   * *Fuera de trayectoria ($L$):* para que ni $D$ ni $F$ se desvíen a $L$, el matón debe elegir **$P$** tras $L$, lo cual es secuencialmente racional siempre que $\mu' \ge 1/2$.
   * *Chequeo de desvíos:* si $D$ se desvía a $L$ recibe $1 < 2$; si $F$ se desvía a $L$ recibe $0 < 3$. **Confirmado:** $((C, C), (N, P), \mu = 0.1, \mu' \ge 1/2)$ es PBE.

3. **PBE Agrupador en Leche ($(L, L)$) y por qué cae con el Criterio Intuitivo:**
   * *Trayectoria:* ambos piden $L \implies \mu' = 0.1 < 1/2 \implies$ el matón elige **$N$** tras $L$, pagando $u_1(D) = 3$ y $u_1(F) = 2$.
   * *Fuera de trayectoria ($C$):* si $\mu \ge 1/2$, el matón elige **$P$** tras $C$; así $D$ desviado gana $0 < 3$ y $F$ desviado gana $1 < 2$. Matemáticamente $((L, L), (P, N), \mu \ge 1/2, \mu' = 0.1)$ es PBE.
   * *Filtro del Criterio Intuitivo:* bajo $(L, L)$, el tipo $D$ ya obtiene su pago máximo global ($3$). Ni siquiera si el matón respondiera $N$ tras $C$ ($2 < 3$) le convendría desviarse. En cambio, si el matón respondiera $N$ tras $C$, el tipo $F$ ganaría $3 > 2$. Así, el desvío a $C$ **solo** puede venir de $F$: la única creencia razonable es $\mu = 0 < 1/2 \implies N$ tras $C \implies F$ se desvía. **El Criterio Intuitivo elimina $(L, L)$ y deja únicamente el agrupador en Cerveza.**

4. **¿Existen equilibrios separadores en puras?**
   * Si $(D \to C, F \to L)$: $\mu = 1 \implies P$ tras $C$ ($D$ gana $0$), y $\mu' = 0 \implies N$ tras $L$ ($F$ gana $2$). Pero $D$ desviándose a $L$ ganaría $3 > 0$. No es PBE.
   * Si $(D \to L, F \to C)$: $\mu' = 1 \implies P$ tras $L$ ($D$ gana $1$), y $\mu = 0 \implies N$ tras $C$ ($F$ gana $3$). Pero $D$ desviándose a $C$ ganaría $2 > 1$. Tampoco es PBE.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/senalizacion-ejemplo1-arbol-light.svg" alt="Ejemplo general de árbol de señalización con dos tipos y dos mensajes" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/senalizacion-ejemplo1-arbol-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## 2. Ejemplo Operativo Completo: Cómo Resolver Cualquier Árbol de Señalización

En la figura anterior, la Naturaleza sortea $t_1$ ($0.5$) y $t_2$ ($0.5$). El Emisor envía mensaje $I$ o $D$, y el Receptor responde $a$ o $b$. Apliquemos el protocolo estándar de parcial:

1. **Mejores respuestas del Receptor en cada conjunto de información:**
   * *Tras observar $I$:* $\E[u_2(a \mid I)] = 3\mu + 4(1-\mu) = 4 - \mu$, mientras que $\E[u_2(b \mid I)] = 0\mu + 1(1-\mu) = 1 - \mu$. Como $4 - \mu > 1 - \mu$ para **todo** $\mu \in [0, 1]$, tras $I$ el Receptor **siempre elige $a$**.
   * *Tras observar $D$:* $\E[u_2(a \mid D)] = 1\mu' + 0(1-\mu') = \mu'$, mientras que $\E[u_2(b \mid D)] = 0\mu' + 2(1-\mu') = 2 - 2\mu'$. Por tanto, tras $D$ elige **$a$** si $\mu' > 2/3$ y elige **$b$** si $\mu' < 2/3$.

2. **Evaluación de los 4 candidatos puros del Emisor:**
   * **Agrupador $(I, I)$:** por Bayes $\mu = 0.5 \implies 2$ juega $a$ tras $I$, dando $u_1(t_1) = 1$ y $u_1(t_2) = 2$. Si fuera de trayectoria ($D$) el Receptor juega $b$ ($\mu' \le 2/3$), $t_1$ desviado a $D$ obtiene $0 < 1$ y $t_2$ desviado obtiene $1 < 2$. **Es PBE:** $((I, I), (a, b), \mu = 0.5, \mu' \le 2/3)$.
   * **Agrupador $(D, D)$:** por Bayes $\mu' = 0.5 < 2/3 \implies 2$ juega $b$ tras $D$, dando $u_1(t_1) = 0$ y $u_1(t_2) = 1$. Pero tras $I$ el Receptor siempre juega $a$, donde $t_1$ gana $1 > 0$ y $t_2$ gana $2 > 1$. Ambos se desvían. **No es PBE.**
   * **Separador $(D, I)$ ($t_1 \to D, t_2 \to I$):** por Bayes $\mu' = 1 > 2/3 \implies 2$ juega $a$ tras $D$ ($u_1(t_1) = 2$), y $\mu = 0 \implies 2$ juega $a$ tras $I$ ($u_1(t_2) = 2$). Si $t_1$ imita a $t_2$ en $I$ gana $1 < 2$; si $t_2$ imita a $t_1$ en $D$ gana $1 < 2$. **Es PBE:** $((D, I), (a, a), \mu = 0, \mu' = 1)$.
   * **Separador $(I, D)$ ($t_1 \to I, t_2 \to D$):** $\mu = 1 \implies a$ tras $I$ ($t_1$ gana $1$), $\mu' = 0 \implies b$ tras $D$ ($t_2$ gana $1$). Pero $t_2$ desviándose a $I$ gana $2 > 1$. **No es PBE.**

## 3. El Mercado Laboral de Spence (1973): Cálculo Numérico de la Señal

Michael Spence (Premio Nobel) planteó la pregunta más incómoda de la universidad: *¿y si estudiar cálculo avanzado no te hiciera más productivo en una oficina, sino que solo sirviera para demostrarle a tu jefe que eres disciplinado y listo?*

Supón trabajadores de productividad **Alta** ($\theta_A = 2$) o **Baja** ($\theta_B = 1$) en proporciones iguales ($0.5$ cada uno). Sacar $e \ge 0$ años de educación cuesta $c(e, \theta_i) = e / \theta_i$:
$$
\begin{aligned}
c(e, \theta_A) = \frac{e}{2} \quad < \quad c(e, \theta_B) = e \qquad \text{(condición de cruce único)}
\end{aligned}
$$
Las empresas compiten a la Bertrand y pagan un salario igual a la productividad esperada $w(e) = \E[\theta \mid e]$.

* **Equilibrio separador con umbral $e^*$:** el tipo bajo elige $e_B = 0$ y cobra $w(0) = 1$; el tipo alto elige $e_A = e^*$ y cobra $w(e^*) = 2$ (y cualquier $e < e^*$ es interpretado como $\theta_B$, pagando $1$). Para que nadie se desvíe:
  1. *El tipo bajo no imita:* $w(e^*) - c(e^*, \theta_B) \le w(0) \implies 2 - e^* \le 1 \implies e^* \ge 1$.
  2. *El tipo alto prefiere estudiar $e^*$:* $w(e^*) - c(e^*, \theta_A) \ge w(0) \implies 2 - \frac{e^*}{2} \ge 1 \implies e^* \le 2$.

  Por tanto, **cualquier $e^* \in [1, 2]$ sostiene un PBE separador**. Bajo el Criterio Intuitivo (equilibrio de Riley), sobrevive únicamente el nivel mínimo eficiente $e^* = 1$: el tipo alto sacrifica $1/2$ de costo para ganar $2$ (neto $1.5 > 1$) y el tipo bajo queda indiferente en $0$ (neto $1$).
* **Equilibrio agrupador (*pooling*):** si ambos eligen $e_p = 0$, cobran el salario promedio $w(0) = 0.5(2) + 0.5(1) = 1.5$, siempre que las empresas crean que cualquier $e > 0$ proviene de $\theta_B$ ($w(e) = 1$).
* **Equilibrio híbrido:** uno de los tipos mezcla entre dos niveles de señal mientras el otro mantiene una señal fija.

## 4. Cheap Talk (Crawford-Sobel) y Reputación (KMRW)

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
