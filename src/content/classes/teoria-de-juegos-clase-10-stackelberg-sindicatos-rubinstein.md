---
title: "Clase 10: Stackelberg, Sindicatos y Negociación de Rubinstein"
course: "teoria-de-juegos"
order: 12
classType: "clase"
description: "Aplicaciones del ENPS: liderazgo en cantidades de Stackelberg, salarios y empleo con sindicatos (Leontief) y negociación secuencial de Stahl-Rubinstein."
math: true
unit: "Unidad 3: Juegos Dinámicos y Refinamientos"
bloom: [entender, aplicar, analizar, evaluar]
conceptos: ["Modelo de Stackelberg", "Ventaja del primer movedor", "Negociación de Rubinstein", "Factor de descuento"]
interactive: true
---

> **Recorderis:** Aplicamos la inducción hacia atrás y el ENPS de la [Clase 09](/cursos/teoria-de-juegos/teoria-de-juegos-clase-09-amenazas-no-creibles-enps "Equilibrio de Nash Perfecto en Subjuegos") al oligopolio de la [Clase 07](/cursos/teoria-de-juegos/teoria-de-juegos-clase-07-cournot-bertrand-comunes "Comparación con Cournot simultáneo") y a la negociación secuencial. Resuelve más casos en el [Taller 3](/cursos/teoria-de-juegos/teoria-de-juegos-practica-03-taller-3 "Problemas de Stackelberg y Rubinstein").

## El Poder de Madrugar: Stackelberg (1934) vs. Cournot

En el duopolio de Cournot de la Clase 07, las dos firmas decidían su producción a ciegas al mismo tiempo. Ahora supón que la Firma 1 madruga, construye su planta gigantesca y anuncia en prensa su producción $q_1$ **antes** de que la Firma 2 mueva un dedo. Ese es el **modelo de Stackelberg**.

¿Cómo se resuelve? Por pura **inducción hacia atrás** (Clase 09):
1. **Etapa 2 (la seguidora):** la Firma 2 ya vio cuánto produjo la Firma 1, así que simplemente responde sobre su curva de mejor respuesta de Cournot:
   $$
   \begin{aligned}
   R_2(q_1) = \frac{a - c - q_1}{2}
   \end{aligned}
   $$

2. **Etapa 1 (la líder):** la Firma 1 no es ingenua; mete $R_2(q_1)$ dentro de su propia función de beneficios antes de derivar:
   $$
   \begin{aligned}
   \pi_1(q_1, R_2(q_1)) = \left(a - q_1 - \frac{a - c - q_1}{2} - c\right) q_1 = \frac{(a - c - q_1) q_1}{2}
   \end{aligned}
   $$
   Derivando e igualando a cero obtenemos la **ventaja del primer movedor**:
   $$
   \begin{aligned}
   q_1^* = \frac{a - c}{2}, \qquad q_2^* = \frac{a - c}{4}, \qquad \pi_1^* = \frac{(a-c)^2}{8}, \qquad \pi_2^* = \frac{(a-c)^2}{16}
   \end{aligned}
   $$

Al comprometerse primero con una cantidad más agresiva ( ( $a-c)/2$ en lugar de ($a-c)/3$), la Firma 1 obliga a la Firma 2 a achicarse y gana más plata que en Cournot ($1/8 > 1/9$), mientras la Firma 2 se resigna a las sobras ($1/16 < 1/9$). Mueve los parámetros del laboratorio de abajo para comparar ambos equilibrios sobre las mismas rectas.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/stackelberg-vs-cournot-light.svg" alt="Comparación entre el equilibrio de Cournot y el liderazgo de Stackelberg" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/stackelberg-vs-cournot-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

<eco-lab model="tj-cournot-stackelberg" layout="3"></eco-lab>

## Salarios y Empleo: El Modelo de Leontief (1946)

Imagina un sindicato fuerte y una empresa en un juego secuencial de dos pasos: primero el sindicato exige un salario $w$; después la empresa observa $w$ y decide cuánta gente contrata $L$. La empresa maximiza $\pi(w, L) = R(L) - wL$, así que en la etapa 2 contrata hasta igualar el ingreso marginal del trabajo con el salario ($R'(L) = w$), generando una demanda de trabajo decreciente $L^*(w)$.

En la etapa 1, el sindicato escoge el salario $w^*$ que maximiza su utilidad $U(w, L^*(w))$. El resultado clásico (y un poco triste) de Leontief es que este equilibrio **es ineficiente en el sentido de Pareto**: si ambos se sentaran a negociar simultáneamente salario y nivel de empleo mediante contratos repetidos, podrían subir las ganancias de la empresa y el bienestar del sindicato al mismo tiempo.

## Negociación Secuencial de Stahl-Rubinstein: La Paciencia Vale Oro

Dos socios deben repartirse un pastel de tamaño $1$. El tiempo cuesta plata: cada ronda que pasa sin acuerdo, el pastel se encoge por un factor de descuento $\delta \in (0, 1)$. En la ronda 1, el Jugador 1 propone una tajada $s_1$ para él y $1 - s_1$ para el Jugador 2. Si el Jugador 2 acepta, se acaba; si rechaza, pasa a la ronda 2 donde ahora **propone el Jugador 2** sobre un pastel que ya vale $\delta$.

¿Cuánto logra quedarse el Jugador 1 en un juego de horizonte infinito? Ariel Rubinstein (1982) demostró que existe un **único** Equilibrio Perfecto en Subjuegos usando un truco genial de simetría estacionaria: si el juego mañana (desde la ronda 2) es una copia idéntica del juego de hoy pero multiplicado por $\delta$, entonces lo mínimo que el Jugador 2 aceptará hoy es exactamente lo que conseguiría rechazando y siendo él quien propone mañana!

Si llamamos $M$ a la tajada que logra quien propone primero hoy:
* Si el Jugador 2 rechaza hoy, mañana será quien proponga sobre un pastel de tamaño $1$ descontado por $\delta_2$, llevándose $\delta_2 M_2$.
* Por tanto, hoy el Jugador 1 le ofrece justo $\delta_2 M_2$ y el Jugador 2 acepta de inmediato (no hay huelgas ni demoras en equilibrio!).

Con paciencia simétrica ($\delta_1 = \delta_2 = \delta$), la solución estacionaria da:

$$
\begin{aligned}
s^* = \frac{1}{1 + \delta}, \qquad 1 - s^* = \frac{\delta}{1 + \delta}
\end{aligned}
$$

Y cuando tienen paciencias distintas ($\delta_1 \neq \delta_2$):

$$
\begin{aligned}
s_1^* = \frac{1 - \delta_2}{1 - \delta_1 \delta_2}, \qquad s_2^* = \frac{\delta_2(1 - \delta_1)}{1 - \delta_1 \delta_2}
\end{aligned}
$$

La moraleja es pura sabiduría negociadora: **el que tiene más paciencia (mayor $\delta$ ) se lleva la tajada más grande**, y si la negociación es instantánea ($\delta \to 1$), la ventaja de proponer primero desaparece hacia el $50/50$.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/negociacion-rubinstein-pastel-light.svg" alt="Reparto del pastel en función de la paciencia en el modelo de Rubinstein" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/negociacion-rubinstein-pastel-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## Mini-glosario

* **Ventaja del primer movedor:** beneficio estratégico adicional que obtiene un jugador al comprometer su acción antes que su rival en un juego secuencial.
* **Factor de descuento:** parámetro entre cero y uno que mide cuánto valora un jugador el futuro respecto al presente, equivalente a su paciencia en una negociación.
* **Equilibrio estacionario:** equilibrio en juegos de horizonte infinito en el que las estrategias elegidas dependen únicamente de la estructura actual y no del calendario.

## Referencias

* Rubinstein, A. (1982). Perfect equilibrium in a bargaining model. *Econometrica*, 50(1), 97-109.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
