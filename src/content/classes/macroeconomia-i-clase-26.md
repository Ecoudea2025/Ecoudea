---
title: "Clase 26: Regla de Oro, Ineficiencia Dinámica y Límites"
course: "macroeconomia-i"
order: 26
classType: "clase"
unit: "Unidad 6: Crecimiento Económico"
description: "Maximización del consumo en estado estacionario (Regla de Oro), tasa de ahorro óptima $s=\alpha$, ineficiencia dinámica y límites de Solow."
math: true
bloom: [entender, aplicar, analizar, evaluar]
---

## 1. Punto de partida y motivación

En la [Clase 25](/cursos/macroeconomia-i/macroeconomia-i-clase-25 "Recorderis: ecuación fundamental de Solow-Swan y estado estacionario") demostramos que un aumento en la tasa de ahorro $s$ eleva de forma permanente tanto el capital por trabajador ($k^*$) como el producto por trabajador ($y^*$) en el estado estacionario. A primera vista, esa conclusión parecería recomendar una receta obvia de política económica: ahorrar tanto como sea posible, idealmente acercando $s$ al $100\%$.

Sin embargo, los hogares no obtienen bienestar por acumular máquinas en sí mismas, sino por **consumir bienes y servicios** ($c^*$). Si una sociedad ahorrara el $100\%$ de su ingreso ($s = 1$), tendría el mayor stock de capital y el mayor PIB posible, pero su consumo sería exactamente cero ($c^* = (1-1)y^* = 0$) y la población moriría de hambre. En el extremo opuesto, si no ahorrara nada ($s = 0$), tampoco habría capital, ni producto, ni consumo ($c^* = 0$). Entre ambos extremos existe un punto óptimo que maximiza el bienestar material sostenible de largo plazo: la <Def title="Regla de Oro de la acumulación de capital" text="Nivel de capital por trabajador de estado estacionario (k_OR) que maximiza el consumo per cápita sostenible en el largo plazo, caracterizado por igualar el producto marginal del capital con la tasa de depreciación ampliada.">Regla de Oro</Def>.

---

## 2. Intuición antes del formalismo

Piensa en un agricultor que cada año cosecha trigo ($y^*$), separa una parte para sembrar el año siguiente ($s y^*$) y se come el resto ($c^* = y^* - s y^*$). En el estado estacionario, la cantidad que debe separar para mantener intacta su siembra por habitante es $(n+\delta)k^*$.

- Cuando su parcela tiene pocas herramientas ($k^*$ pequeño), añadir una herramienta extra aumenta la cosecha mucho más que el costo adicional de mantenerla ($\text{PMgK} > n+\delta$). Por lo tanto, vale la pena ahorrar un poco más: el aumento del producto supera al aumento del desgaste y deja **más trigo para comer**.
- Cuando la parcela ya está saturada de herramientas ($k^*$ muy grande), cada herramienta adicional aporta casi nada a la cosecha debido a los rendimientos decrecientes, pero sí exige mucho trigo para reponer su desgaste ($\text{PMgK} < n+\delta$). En ese régimen absurdo, ahorrar más **reduce el consumo presente y también el consumo futuro**.

El consumo de estado estacionario alcanza su cima justo en el punto donde el aporte marginal de la última unidad de capital ($f'(k^*)$) iguala exactamente el costo marginal de mantenerla ($n+\delta$).

---

## 3. Teoría rigurosa: el problema normativo del planificador

En estado estacionario ($\dot{k}_t = 0$), el ahorro por trabajador iguala exactamente la depreciación ampliada:

$$
s A (k^*)^{\alpha} = (n + \delta) k^* \tag{26.1}
$$

Por definición, el consumo per cápita de estado estacionario es la diferencia entre el producto y el ahorro por trabajador:

$$
c^* = y^* - s y^* = A (k^*)^{\alpha} - s A (k^*)^{\alpha} \tag{26.2}
$$

Al sustituir la condición de estado estacionario $(26.1)$ en $(26.2)$, el consumo estacionario queda expresado únicamente como función del capital estacionario $k^*$ elegido implícitamente a través de la tasa de ahorro $s$:

$$
c^*(k^*) = A (k^*)^{\alpha} - (n + \delta) k^* \tag{26.3}
$$

:::definicion Nivel de capital de Regla de Oro ($k_{OR}$)
El **capital por trabajador de la Regla de Oro** ($k_{OR}$) es el nivel de estado estacionario que maximiza el consumo per cápita de largo plazo $c^*(k^*)$:

$$
k_{OR} \equiv \argmax_{k^* > 0} \left\{ A (k^*)^{\alpha} - (n + \delta) k^* \right\} \tag{26.4}
$$

La condición necesaria de primer orden establece que el producto marginal del capital iguala la tasa de depreciación ampliada:

$$
f'(k_{OR}) = \alpha A k_{OR}^{\alpha - 1} = n + \delta \tag{26.5}
$$
:::

---

## 4. Derivación paso a paso: $k_{OR}$, $s_{OR}$ e ineficiencia dinámica

### Paso 1: Condiciones de primer y segundo orden

Derivamos la ecuación $(26.3)$ con respecto a $k^*$ e igualamos a cero:

$$
\frac{\partial c^*}{\partial k^*} = \alpha A (k^*)^{\alpha - 1} - (n + \delta) = 0 \implies \alpha A (k^*)^{\alpha - 1} = n + \delta \tag{26.6}
$$

Comprobamos que se trata de un máximo global calculando la segunda derivada:

$$
\frac{\partial^2 c^*}{\partial (k^*)^2} = \alpha (\alpha - 1) A (k^*)^{\alpha - 2} < 0 \qquad \forall k^* > 0 \tag{26.7}
$$

Como $\alpha \in (0,1)$, entonces $\alpha - 1 < 0$ y la función $c^*(k^*)$ es estrictamente cóncava.

### Paso 2: Despeje de $k_{OR}$ y de la tasa de ahorro óptima ($s_{OR}$)

De la ecuación $(26.6)$ despejamos $(k^*)^{\alpha - 1}$:

$$
(k^*)^{\alpha - 1} = \frac{n + \delta}{\alpha A} \implies k_{OR} = \left(\frac{n + \delta}{\alpha A}\right)^{\frac{1}{\alpha - 1}} = \left(\frac{\alpha A}{n + \delta}\right)^{\frac{1}{1 - \alpha}} \tag{26.8}
$$

Ahora comparamos la fórmula de $k_{OR}$ en $(26.8)$ con el capital de estado estacionario descentralizado $k^*$ hallado en la [Clase 25](/cursos/macroeconomia-i/macroeconomia-i-clase-25 "Recorderis: capital per cápita de estado estacionario"):

$$
k_{OR} = \left(\frac{\alpha A}{n + \delta}\right)^{\frac{1}{1 - \alpha}} \qquad \text{vs.} \qquad k^* = \left(\frac{s A}{n + \delta}\right)^{\frac{1}{1 - \alpha}} \tag{26.9}
$$

La comparación es inmediata y elegante: la economía alcanza la Regla de Oro ($k^* = k_{OR}$) si y solo si la tasa de ahorro coincide con la participación del capital en el ingreso:

$$
s_{OR} = \alpha \tag{26.10}
$$

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-regla-oro-consumo-light.svg" alt="Diagrama de la Regla de Oro mostrando la tangencia f'(k_OR) = n + delta en el panel izquierdo y el máximo de consumo c*(k*) en el panel derecho" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-regla-oro-consumo-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: regla de oro: la tangencia $f'(k_{OR})=n+\delta$ maximiza el consumo de estado estacionario.</figcaption>
</figure>

### Paso 3: Los tres regímenes y la zona de ineficiencia dinámica

Al comparar la tasa de ahorro efectiva $s$ con la participación del capital $\alpha$, aparecen tres escenarios estructurales:

1. **Subacumulación ($s < \alpha \implies k^* < k_{OR}$):** La economía ahorra demasiado poco respecto al óptimo social. En este punto $f'(k^*) > n+\delta$: si la sociedad aumenta su tasa de ahorro hacia $\alpha$, sacrificará consumo *durante la transición*, pero alcanzará un consumo estacionario mayor en el nuevo equilibrio.
2. **Regla de Oro ($s = \alpha \implies k^* = k_{OR}$):** El consumo per cápita de largo plazo alcanza su máximo absoluto $c_{OR}^* = A k_{OR}^\alpha - (n+\delta)k_{OR} = (1-\alpha) A k_{OR}^\alpha$.
3. **Sobreacumulación o <Def title="Ineficiencia dinámica" text="Situación en la que una economía acumula un stock de capital superior al de la Regla de Oro (s > alpha), de modo que reducir el ahorro incrementa el consumo tanto en el presente como en todos los períodos futuros.">ineficiencia dinámica</Def> ($s > \alpha \implies k^* > k_{OR}$):** La economía ahorra en exceso. Mantener un stock de capital tan grande cuesta más en depreciación y dilución de lo que ese capital extra produce ($f'(k^*) < n+\delta$).

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-ineficiencia-dinamica-light.svg" alt="Comparación de tres tasas de ahorro en el diagrama de Solow-Swan: s2 menor que alpha, s3 igual a alpha (Regla de Oro) y s1 mayor que alpha (ineficiencia dinámica)" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-ineficiencia-dinamica-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: tres tasas de ahorro y sus brechas de consumo; con $s>\alpha$ la economía sobreacumula capital (ineficiencia dinámica).</figcaption>
</figure>

> **Intuición económica:** La zona $s > \alpha$ ($k^* > k_{OR}$) se llama **ineficiencia dinámica** porque representa un desperdicio puro de bienestar intertemporal: si el país reduce inmediatamente su tasa de ahorro desde $s_1 > \alpha$ hasta $s_3 = \alpha$, el consumo salta hacia arriba **hoy mismo** (porque se ahorra menos fracción del ingreso actual) y permanece **más alto para siempre** en el nuevo estado estacionario ($c_{OR}^* > c_1^*$). No hay ningún sacrificio intergeneracional para mejorar a todas las generaciones.

> **Advertencia metodológica:** En contraste con la ineficiencia dinámica, pasar de $s_2 < \alpha$ a $s_3 = \alpha$ **sí exige un sacrificio**: la generación presente debe reducir su consumo hoy para acumular más capital y beneficiar a las generaciones futuras. Por eso, en modelos con consumidores optimizadores que descuentan el futuro (como el modelo de Ramsey-Cass-Koopmans), el óptimo dinámico suele ubicarse por debajo de $k_{OR}$, nunca por encima.

### Límites y críticas al modelo de Solow-Swan

A pesar de su potencia pedagógica y empírica para explicar la convergencia condicional y el papel de la acumulación física, el modelo básico de Solow-Swan presenta cinco limitaciones estructurales fundamentales:

1. **Tasa de inversión y ahorro fija ($s$ exógena):** El modelo asume que los hogares ahorran siempre la misma fracción $s$ de su ingreso, sin importar si son pobres o ricos o cuánto rinda el capital.
2. **No explica los determinantes de la tasa de ahorro:** No responde por qué un país como Corea del Sur ahorra cerca del $30\text{--}35\%$ mientras otro ahorra el $15\%$.
3. **Ausencia de decisiones microfundamentadas de consumo:** Los agentes no resuelven un problema de optimización intertemporal ni responden a la tasa de interés real ($r_t$) mediante una ecuación de Euler.
4. **Ausencia del sector público:** No incorpora el problema del Estado (gasto público, impuestos distorsionantes sobre el ahorro o la inversión, deuda pública ni infraestructura pública).
5. **Ausencia de capital humano y progreso técnico endógeno:** Trata la tecnología $A$ como constante o exógena ("maná del cielo") y agrupa a todos los trabajadores como idénticos ($L_t$), ignorando la educación, la salud y la inversión en investigación y desarrollo.

> **Error común:** Creer que el modelo de Solow-Swan "fracasa" porque predice crecimiento cero en estado estacionario. En realidad, su mayor enseñanza es precisamente demostrar que **la mera acumulación de capital físico no puede sostener el crecimiento per cápita indefinidamente**; para explicar el crecimiento secular de las economías modernas es indispensable introducir progreso tecnológico y capital humano.

---

## 5. Ejemplos resueltos y ejercicio tipo parcial

### Ejemplo 1: Diagnóstico de eficiencia dinámica

Una economía descrita por $Y_t = 3 K_t^{0{,}4} L_t^{0{,}6}$ presenta una tasa de depreciación $\delta = 0{,}05$, una tasa de crecimiento poblacional $n = 0{,}05$ y una tasa de ahorro efectiva $s = 0{,}50$. Determine: (a) $k^*$, $y^*$ y $c^*$ actuales; (b) $k_{OR}$, $y_{OR}^*$ y $c_{OR}^*$; y (c) si la economía se encuentra en la zona de ineficiencia dinámica.

**Solución paso a paso:**

1. **Estado estacionario actual ($s = 0{,}50$):** Con $A = 3$, $\alpha = 0{,}4$ y $n+\delta = 0{,}10$:
   $$
   k^* = \left(\frac{0{,}50 \times 3}{0{,}10}\right)^{\frac{1}{1 - 0{,}4}} = (15)^{\frac{5}{3}} \approx 91{,}23
   $$
   $$
   y^* = 3 (91{,}23)^{0{,}4} \approx 18{,}25, \qquad c^* = (1 - 0{,}50) \times 18{,}25 = 9{,}12
   $$

2. **Regla de Oro ($s_{OR} = \alpha = 0{,}40$):**
   $$
   k_{OR} = \left(\frac{0{,}40 \times 3}{0{,}10}\right)^{\frac{1}{0{,}6}} = (12)^{\frac{5}{3}} \approx 62{,}90
   $$
   $$
   y_{OR}^* = 3 (62{,}90)^{0{,}4} \approx 15{,}72, \qquad c_{OR}^* = (1 - 0{,}40) \times 15{,}72 = 9{,}43
   $$

3. **Diagnóstico:** Como $s = 0{,}50 > 0{,}40 = \alpha$, se cumple que $k^* = 91{,}23 > 62{,}90 = k_{OR}$ y, sin embargo, $c^* = 9{,}12 < 9{,}43 = c_{OR}^*$. La economía se encuentra en la **zona de ineficiencia dinámica**: reducir la tasa de ahorro del $50\%$ al $40\%$ elevaría el consumo tanto en el corto plazo como en el estado estacionario.

### Ejemplo 2: Cambio en la tasa de ahorro desde la Regla de Oro

Suponga una economía que inicialmente opera en la Regla de Oro con $A = 2$, $\alpha = 0{,}5$, $n = 0{,}02$ y $\delta = 0{,}08$. Calcule el consumo máximo $c_{OR}^*$ y verifique numéricamente que tanto bajar $s$ a $0{,}30$ como subir $s$ a $0{,}70$ reducen el consumo estacionario por debajo de $c_{OR}^*$.

**Solución paso a paso:**

1. Aquí $n + \delta = 0{,}10$ y $s_{OR} = \alpha = 0{,}50$:
   $$
   k_{OR} = \left(\frac{0{,}50 \times 2}{0{,}10}\right)^2 = 10^2 = 100, \qquad y_{OR}^* = 2\sqrt{100} = 20, \qquad c_{OR}^* = 0{,}50 \times 20 = 10
   $$

2. **Si $s = 0{,}30 < \alpha$:**
   $$
   k_A^* = \left(\frac{0{,}30 \times 2}{0{,}10}\right)^2 = 6^2 = 36, \qquad y_A^* = 2\sqrt{36} = 12, \qquad c_A^* = 0{,}70 \times 12 = 8{,}4 < 10
   $$

3. **Si $s = 0{,}70 > \alpha$:**
   $$
   k_B^* = \left(\frac{0{,}70 \times 2}{0{,}10}\right)^2 = 14^2 = 196, \qquad y_B^* = 2\sqrt{196} = 28, \qquad c_B^* = 0{,}30 \times 28 = 8{,}4 < 10
   $$
   Nótese que, aunque la economía $B$ produce más del doble que la economía $A$ ($28$ vs. $12$), ambas terminan con el mismo consumo per cápita ($8{,}4$), inferior al de la Regla de Oro ($10$).

### Ejercicio tipo parcial (estilo Wilman Gómez)

Considere una economía de Solow-Swan con función de producción $Y_t = A K_t^{\alpha} L_t^{1-\alpha}$ donde $\alpha \in (0,1)$, tasa de depreciación $\delta$ y crecimiento poblacional $n$.
1. Demuestre analíticamente cómo cambia la relación de capital de la Regla de Oro ($k_{OR}$) cuando ocurre un choque demográfico que reduce $n$. Calcule $\frac{\partial k_{OR}}{\partial n}$ e interprete su signo.
2. Un ministro de hacienda propone elevar la tasa de ahorro $s$ por encima de $\alpha$ argumentando que "así el país tendrá un PIB per cápita $y^*$ más alto y, por ende, mayor bienestar". Evalúe rigurosamente la validez de esa afirmación usando la derivada $\frac{\partial c^*}{\partial k^*}$ evaluada en $k^* > k_{OR}$.

<button id="Show1" class="btn-solucion">Ver solución</button>
<main id="botoncito1" style="display:none;">

**1. Efecto de la caída poblacional sobre $k_{OR}$:**

Derivamos $k_{OR} = \left(\frac{\alpha A}{n + \delta}\right)^{\frac{1}{1-\alpha}}$ respecto a $n$:

$$
\frac{\partial k_{OR}}{\partial n} = \frac{1}{1-\alpha} \left(\frac{\alpha A}{n + \delta}\right)^{\frac{\alpha}{1-\alpha}} \left(-\frac{\alpha A}{(n + \delta)^2}\right) < 0
$$

**Interpretación:** Como la derivada es negativa, una caída en $n$ (como la transición demográfica observada en Colombia) **aumenta** $k_{OR}$. Al haber menos nuevos trabajadores que equipar cada período, el costo marginal de mantener el capital $(n+\delta)$ disminuye, haciendo rentable acumular un nivel más profundo de capital por trabajador antes de que el producto marginal iguale al costo de reposición.

**2. Evaluación de la propuesta del ministro:**

La afirmación del ministro confunde **producto per cápita ($y^*$)** con **bienestar material ($c^*$)**. Es cierto que si $s > \alpha$, entonces $k^* > k_{OR}$ y $y^* > y_{OR}^*$. Sin embargo, al evaluar la derivada del consumo estacionario en cualquier punto $k^* > k_{OR}$:

$$
\left.\frac{\partial c^*}{\partial k^*}\right|_{k^* > k_{OR}} = \alpha A (k^*)^{\alpha - 1} - (n + \delta) < \alpha A (k_{OR})^{\alpha - 1} - (n + \delta) = 0
$$

La desigualdad se cumple porque $\alpha - 1 < 0$ implica que $\alpha A (k^*)^{\alpha - 1}$ es estrictamente decreciente. Por lo tanto, aumentar $s$ por encima de $\alpha$ empuja a la economía a la **zona de ineficiencia dinámica**: el costo marginal de reponer y diluir el capital adicional supera lo que ese capital produce, de modo que el consumo per cápita de largo plazo cae ($\frac{\partial c^*}{\partial s} < 0$) y el bienestar empeora en todos los períodos.

</main>

> **Errores frecuentes:** Nunca igualar $s_{OR}$ a $1-\alpha$. La fracción óptima de ahorro es igual a la participación del **capital** ($\alpha$), mientras que la fracción óptima de consumo es $1-\alpha$ (la participación del trabajo).

---

## 6. Cierre y vocabulario clave

Con esta tercera clase cerramos el estudio del modelo básico de Solow-Swan conectando el análisis positivo de acumulación con la evaluación normativa del bienestar:

- **Regla de Oro:** Maximizar el PIB per cápita $y^*$ no equivale a maximizar el bienestar material. El máximo consumo sostenible de **estado estacionario:** $c_{OR}^*$ se alcanza cuando el producto marginal del capital iguala la tasa de depreciación ampliada ($f'(k_{OR}) = n+\delta$), lo que ocurre exactamente cuando la tasa de ahorro iguala la participación del capital en el ingreso ($s_{OR} = \alpha$).
- **Ineficiencia dinámica:** Ahorrar por encima de $\alpha$ ($s > \alpha$) ubica a la economía a la derecha de $k_{OR}$, donde el costo de mantener capital excede su productividad marginal. Reducir el ahorro hacia $\alpha$ eleva el consumo presente y futuro sin sacrificio intergeneracional.
- **Agenda futura:** Las cinco limitaciones del modelo (tasa de inversión fija, ausencia de determinantes del ahorro, falta de decisiones intertemporales de consumo, omisión del Estado y ausencia de capital humano) motivan los modelos de crecimiento óptimo y crecimiento endógeno.

## Referencias

- De Gregorio, J. (2007). *Macroeconomía: Teoría y Políticas*. Pearson Educación.
- Gómez Muñoz, W. A. (2026). *Notas didácticas de Macroeconomía I: El modelo de Solow-Swan* e *Introducción al crecimiento económico*. Universidad de Antioquia.
- Phelps, E. S. (1961). The Golden Rule of Accumulation: A Fable for Growthmen. *The American Economic Review*, 51(4), 638-643.
- Solow, R. M. (1956). A Contribution to the Theory of Economic Growth. *The Quarterly Journal of Economics*, 70(1), 65-94.

> **Siguiente paso:** Pon a prueba todo lo aprendido resolviendo la [Práctica 05: Crecimiento Económico y Solow-Swan](/cursos/macroeconomia-i/macroeconomia-i-practica-05 "Práctica intensiva estilo Wilman Gómez sobre Solow-Swan, Regla de Oro y progreso técnico") con ejercicios analíticos y de parcial paso a paso.
