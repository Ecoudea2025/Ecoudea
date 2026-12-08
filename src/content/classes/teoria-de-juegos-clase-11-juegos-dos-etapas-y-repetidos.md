---
title: "Clase 11: Corridas Bancarias, Torneos y Juegos Repetidos"
course: "teoria-de-juegos"
order: 13
classType: "clase"
description: "Juegos de dos etapas con información imperfecta (Diamond-Dybvig, aranceles, Lazear-Rosen) y Juegos Repetidos: estrategias gatillo y Teorema Folk."
math: true
unit: "Unidad 3: Juegos Dinámicos y Refinamientos"
bloom: [entender, aplicar, analizar, evaluar]
conceptos: ["Corrida bancaria", "Juegos repetidos", "Estrategia gatillo", "Teorema Folk"]
---

> **Recorderis:** Usamos el ENPS de la [Clase 09](/cursos/teoria-de-juegos/teoria-de-juegos-clase-09-amenazas-no-creibles-enps "Inducción hacia atrás en múltiples etapas") para ver cómo el [Dilema del Prisionero de la Clase 01](/cursos/teoria-de-juegos/teoria-de-juegos-clase-01-introduccion-dilemas "Por qué en un solo juego siempre se confiesa") puede sostener cooperación cuando el juego se repite infinitamente. Practícalo en el [Taller 3](/cursos/teoria-de-juegos/teoria-de-juegos-practica-03-taller-3 "Problemas de juegos repetidos y estrategias gatillo").

## Juegos de Dos Etapas con Información Imperfecta

No todo en la vida es ver una jugada y responder de una en una. Muchos problemas económicos mezclan tramos simultáneos en dos fechas distintas (los jugadores mueven al mismo tiempo en la etapa 1, ven qué pasó, y vuelven a mover al mismo tiempo en la etapa 2). Para resolverlos, **primero buscas el Equilibrio de Nash en cada subjuego de la etapa 2** y luego reemplazas esos pagos hacia atrás en la etapa 1.

Tres aplicaciones de Gibbons (1992, cap. 2) muestran el poder de este esquema:
1. **Corridas Bancarias (Diamond y Dybvig, 1983):** dos ahorradores depositan plata en un banco que invierte en un proyecto a largo plazo. Si ambos esperan al periodo 2, el banco paga intereses altos a los dos. Pero si ambos corren a retirar hoy por pánico, el banco liquida el proyecto a pérdida y quiebra. Resultado: hay **dos** ENPS, uno bueno (nadie retira hoy) y otro catastrófico (pánico bancario autocumplido). Por eso existe el seguro de depósitos estatal: para matar el equilibrio malo.
2. **Aranceles y Subsidios Estratégicos:** antes de que dos aerolíneas (Airbus y Boeing) compitan en cantidades en la etapa 2, un gobierno puede subsidiar a su firma nacional en la etapa 1 para convertirla artificialmente en un **líder de Stackelberg** y capturar rentas internacionales.
3. **Torneos Laborales (Lazear y Rosen, 1981):** cuando medir el esfuerzo exacto es caro, la empresa organiza una competencia por un bono de ascenso. El premio no depende del nivel absoluto de producción, sino de ganarle al compañero, filtrando los choques aleatorios comunes de la economía.

## Cómo Romper el Dilema del Prisionero: Juegos Repetidos

En la Clase 01 vimos que si el Dilema del Prisionero se juega **una sola vez**, ambos confiesan (o hacen trampa en un cártel) y pierden. ¿Qué pasa si volvemos a vernos la cara mañana?

Primero, una sorpresa amarga si el juego se repite un número **finito y conocido** de veces (por ejemplo $T = 10$ rondas): por inducción hacia atrás, en la ronda $10$ ya no hay mañana, así que ambos traicionan en la ronda $10$. Sabiendo que la ronda $10$ está perdida, ambos traicionan en la ronda $9$, y así por efecto dominó hasta la ronda $1$! Si sabes exactamente cuándo se acaba la relación, la cooperación colapsa desde el primer día.

La magia ocurre cuando el juego se repite **infinitas veces** (o con una probabilidad $\delta \in (0, 1)$ de continuar cada ronda sin fecha fija de cierre). Ahí aparece la **estrategia gatillo** (*Grim Trigger*): *"hoy coopero contigo (produzco la cuota de monopolio). Si tú también cooperas, sigo cooperando. Pero el día que me traiciones una sola vez, te castigo volviendo al equilibrio de Cournot para toda la eternidad"*.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/juegos-repetidos-colusion-light.svg" alt="Umbral de paciencia para sostener la colusión en Cournot repetido" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/juegos-repetidos-colusion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

Hagamos la cuenta exacta para el duopolio de Cournot ( $P = a - Q$, costo $c$ ). Normalizando $(a-c)^2 = 1$:
* **Cooperar en cártel (monopolio partido en dos):** cada firma produce ( $a-c)/4$ y gana $\pi_M/2 = 1/8$ en cada periodo. El valor presente de cooperar siempre es:
  $$
  \begin{aligned}
  V_{\text{col}} = \frac{1}{8} + \frac{\delta}{8} + \frac{\delta^2}{8} + \cdots = \frac{1}{8(1 - \delta)}
  \end{aligned}
  $$
* **Traicionar hoy:** si la firma $1$ sabe que la $2$ producirá ( $a-c)/4$, su mejor respuesta es producir $3(a-c)/8$, ganando hoy $\pi_{\text{des}} = 9/64$ ($9/64 > 1/8$). Pero desde mañana y para siempre caen al castigo de Cournot ( $\pi_C = 1/9$ por periodo):
  $$
  \begin{aligned}
  V_{\text{des}} = \frac{9}{64} + \frac{\delta}{1 - \delta} \cdot \frac{1}{9}
  \end{aligned}
  $$

Para que la colusión aguante ($V_{\text{col}} \ge V_{\text{des}}$), despejamos $\delta$:

$$
\begin{aligned}
\frac{1}{8(1-\delta)} - \frac{\delta}{9(1-\delta)} &\ge \frac{9}{64} \\
\frac{9 - 8\delta}{72(1-\delta)} &\ge \frac{9}{64} \implies \delta \ge \frac{9}{17} \approx 0.529
\end{aligned}
$$

Si las empresas son suficientemente pacientes ($\delta \ge 9/17$), la amenaza del castigo futuro sostiene la cooperación hoy como un ENPS (**Teorema Folk** de Friedman, 1971). La misma lógica sostiene los salarios de eficiencia (Shapiro-Stiglitz) y la credibilidad anti-inflacionaria de los bancos centrales (Barro-Gordon).

## Mini-glosario

* **Estrategia gatillo:** plan de acción en juegos repetidos que mantiene la cooperación mientras nadie se desvíe y aplica un castigo permanente tras cualquier traición.
* **Teorema Folk:** resultado que establece que cualquier perfil de pagos promedio superior al nivel de castigo puede sostenerse como ENPS en un juego repetido infinitamente si los jugadores son suficientemente pacientes.
* **Inconsistencia temporal:** incentivo de un decisor (como un banco central) a incumplir hoy una promesa anunciada ayer una vez el público ya fijó sus expectativas.

## Referencias

* Friedman, J. W. (1971). A non-cooperative equilibrium for supergames. *The Review of Economic Studies*, 38(1), 1-12.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
