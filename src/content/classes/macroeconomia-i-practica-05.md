---
title: "Práctica 05: Crecimiento Económico y Solow (Estilo Wilman)"
course: "macroeconomia-i"
order: 31
classType: "practica"
unit: "Práctica y Ejercicios"
description: "Ejercicios analíticos y numéricos estilo Wilman Gómez sobre hechos del crecimiento, ecuación de Solow-Swan, estática comparativa y Regla de Oro."
math: true
bloom: [aplicar, analizar, evaluar, crear]
---

## Problemas Propuestos

Esta guía reúne siete problemas diseñados bajo el enfoque analítico de los parciales del profesor Wilman Gómez Muñoz en la Universidad de Antioquia: no basta con memorizar la fórmula final; en cada numeral debes **calcular el signo exacto mediante derivación, verificar las unidades y explicar con palabras el mecanismo económico**.

> **Consejo de parcial:** Antes de derivar cualquier parámetro ($s, n, \delta, A$), pregúntate qué curva se desplaza en el diagrama fundamental de Solow-Swan ($s A k^\alpha$ o $(n+\delta)k$). Si la curva de ahorro sube o la recta de depreciación ampliada baja, ya sabes de antemano que el signo de $\frac{\partial k^*}{\partial \theta}$ debe ser positivo. Usa el cálculo para confirmar y cuantificar tu intuición, nunca a ciegas.

### Ejercicio 1: Contabilidad del crecimiento y hechos estilizados (Nivel introductorio)

Considere una economía cerrada con función de producción Cobb-Douglas $Y_t = A_t K_t^{\alpha} L_t^{1-\alpha}$, donde $\alpha = 0{,}4$. Entre 1980 y 2010, el PIB real agregado creció en promedio al $3{,}8\%$ anual, la población ocupada creció al $1{,}5\%$ anual y el stock de capital físico creció al $5{,}0\%$ anual.

1. Calcule la tasa de crecimiento de la Productividad Total de los Factores ($\gamma_A$) e indique qué porcentaje del crecimiento del PIB agregado se debe al progreso técnico.
2. Calcule la tasa de crecimiento del PIB per cápita ($\gamma_y$) y explique por qué es menor que $\gamma_Y$.
3. Relacione este resultado con la comparación histórica de la Penn World Table entre Colombia y Corea del Sur: si dos países tienen tasas de crecimiento del capital similares pero uno sostiene $\gamma_A$ mucho mayor, ¿qué ocurre con la brecha de ingresos per cápita en el largo plazo?

### Ejercicio 2: Derivación guiada de la ecuación fundamental de Solow

Suponga una economía cerrada donde $Y_t = C_t + I_t$, $S_t = s Y_t$ con $s \in (0,1)$, la población crece a tasa constante $\frac{\dot{L}_t}{L_t} = n$ y el capital agregado evoluciona según $\dot{K}_t = I_t - \delta K_t$.

1. Demuestre paso a paso por qué $\dot{k}_t \neq \frac{\dot{K}_t}{L_t}$ cuando $n > 0$. Aplique la regla del producto sobre $k_t = K_t L_t^{-1}$.
2. Deduzca la ecuación fundamental $\dot{k}_t = s A k_t^{\alpha} - (n+\delta)k_t$ y la tasa de crecimiento del capital per cápita $\gamma_k$.
3. Verifique qué ocurriría con la existencia de un estado estacionario positivo único si la función de producción violara las condiciones de Inada y tuviera rendimientos constantes únicamente sobre el capital ($Y_t = A K_t$, modelo AK).

### Ejercicio 3: Estática comparativa en cadena (Estilo Wilman Gómez)

Considere el capital por trabajador de estado estacionario del modelo básico de Solow-Swan:

$$
k^* = \left(\frac{s A}{n + \delta}\right)^{\frac{1}{1-\alpha}}, \qquad y^* = A^{\frac{1}{1-\alpha}} \left(\frac{s}{n + \delta}\right)^{\frac{\alpha}{1-\alpha}}
$$

1. Calcule analíticamente las cuatro derivadas parciales $\frac{\partial k^*}{\partial s}$, $\frac{\partial k^*}{\partial A}$, $\frac{\partial k^*}{\partial n}$ y $\frac{\partial k^*}{\partial \delta}$, determinando el signo de cada una.
2. Explique intuitivamente por qué un choque positivo y permanente en $A$ aumenta $y^*$ más que proporcionalmente (es decir, $\frac{\partial y^*}{\partial A} > \frac{\partial Y_t / \partial A}{L_t}$ manteniendo $k$ fijo).
3. Suponga que el país experimenta una transición demográfica abrupta que reduce $n$ de $3{,}0\%$ a $1{,}2\%$ anual. Trace verbalmente la cadena causal desde el impacto inicial sobre $\dot{k}_t$ hasta el nuevo estado estacionario, distinguiendo entre el efecto sobre la **tasa de crecimiento** $\gamma_y$ y el efecto sobre el **nivel** $y^*$.

### Ejercicio 4: Verdadero o Falso analítico con justificación formal

Determine si cada una de las siguientes afirmaciones es **Verdadera** o **Falsa**, demostrando formalmente su respuesta:

1. *"En el modelo de Solow-Swan sin progreso técnico ($\gamma_A = 0$), duplicar la tasa de ahorro $s$ duplica la tasa de crecimiento del PIB per cápita de largo plazo."*
2. *"Si dos países tienen la misma tecnología $A$, la misma tasa de depreciación $\delta$ y la misma participación $\alpha$, el país con mayor tasa de crecimiento poblacional $n$ tendrá una tasa de crecimiento del PIB agregado ($\gamma_Y$) más alta en estado estacionario, pero un PIB per cápita ($y^*$) más bajo."*
3. *"Las condiciones de Inada garantizan que la tasa de crecimiento del capital agregado $\gamma_K = s A k_t^{\alpha - 1} - \delta$ sea siempre positiva para todo $k_t > 0$."*
4. *"Una economía que ahorra $s > \alpha$ está en ineficiencia dinámica porque su producto por trabajador $y^*$ es menor que el de la Regla de Oro $y_{OR}^*$."*

### Ejercicio 5: Choque de destrucción de capital (Desastre natural o conflicto)

Una economía descrita por $Y_t = 4 K_t^{0{,}5} L_t^{0{,}5}$ con $s = 0{,}25$, $\delta = 0{,}06$ y $n = 0{,}04$ se encontraba inicialmente en su estado estacionario. De manera repentina, un terremoto destruye exactamente el $64\%$ del stock de capital físico existente, dejando intacta la población trabajadora $L_t$ y la tecnología $A$.

1. Calcule $k^*$ y $y^*$ antes del terremoto, y el capital per cápita inmediatamente después del desastre ($k_{\text{post}}$).
2. Calcule la tasa de crecimiento instantánea del capital per cápita ($\gamma_k$) y del producto per cápita ($\gamma_y$) justo después del terremoto.
3. ¿Hacia dónde converge la economía en el largo plazo? Explique por qué el modelo predice un "rebote" acelerado de crecimiento tras una destrucción física de capital.

### Ejercicio 6: Regla de Oro e ineficiencia dinámica aplicada

Considere dos economías vecinas, Alfa y Beta, que comparten idéntica tecnología $Y_t = 5 K_t^{0{,}3} L_t^{0{,}7}$, depreciación $\delta = 0{,}07$ y crecimiento poblacional $n = 0{,}03$. Sin embargo, sus tasas de ahorro difieren: $s_{\text{Alfa}} = 0{,}20$ y $s_{\text{Beta}} = 0{,}45$.

1. Calcule $k^*$, $y^*$ y $c^*$ de estado estacionario para Alfa y para Beta.
2. Determine el capital, el producto y el consumo per cápita de la **Regla de Oro** ($k_{OR}$, $y_{OR}^*$, $c_{OR}^*$).
3. ¿Cuál de las dos economías es dinámicamente ineficiente? Si usted fuera asesor económico de Beta y propusiera bajar su tasa de ahorro a $s_{OR} = 0{,}30$, ¿qué ocurriría con el consumo de la generación actual y con el de las generaciones futuras? ¿Ocurre lo mismo si Alfa sube su tasa de ahorro a $0{,}30$?

### Ejercicio 7 (Reto): Modelo de Solow con progreso técnico aumentador de trabajo

Suponga ahora que la tecnología crece de forma exógena a tasa constante $\frac{\dot{A}_t}{A_t} = g > 0$ bajo la especificación **aumentadora de trabajo** (*Harrod-neutral*):

$$
Y_t = K_t^{\alpha} (A_t L_t)^{1-\alpha}, \qquad \alpha \in (0,1)
$$

Defina el capital por unidad de **trabajo efectivo** como $\tilde{k}_t \equiv \frac{K_t}{A_t L_t}$ y el producto por unidad de trabajo efectivo como $\tilde{y}_t \equiv \frac{Y_t}{A_t L_t} = \tilde{k}_t^\alpha$.

1. Derive paso a paso la nueva ecuación fundamental de acumulación para $\tilde{k}_t$: demuestre que $\dot{\tilde{k}}_t = s \tilde{k}_t^\alpha - (n + g + \delta)\tilde{k}_t$.
2. Encuentre el estado estacionario $\tilde{k}^*$ y demuestre que, en la senda de crecimiento balanceado ($\dot{\tilde{k}}_t = 0$), el producto per cápita $y_t = A_t \tilde{y}^*$ crece a tasa constante $\gamma_y = g$, mientras el PIB agregado $Y_t$ crece a tasa $\gamma_Y = n + g$.

---

## Solucionario Paso a Paso

### Solución del Ejercicio 1

<button id="Show1" class="btn-solucion">Ver solución</button>
<main id="botoncito1" style="display:none;">

1. **Tasa de crecimiento de la PTF ($\gamma_A$):**
   De la ecuación de contabilidad del crecimiento $\gamma_Y = \gamma_A + \alpha \gamma_K + (1 - \alpha) n$:
   $$
   \gamma_A = 0{,}038 - 0{,}4(0{,}050) - 0{,}6(0{,}015) = 0{,}038 - 0{,}020 - 0{,}009 = 0{,}009 \quad (0{,}9\% \text{ anual})
   $$
   El progreso técnico explica $\frac{0{,}009}{0{,}038} \approx 23{,}68\%$ del crecimiento total del PIB.
2. **Crecimiento del PIB per cápita ($\gamma_y$):**
   $$
   \gamma_y = \gamma_Y - n = 0{,}038 - 0{,}015 = 0{,}023 \quad (2{,}3\% \text{ anual})
   $$
   Es menor que $\gamma_Y$ porque parte de la expansión del producto agregado simplemente absorbe el crecimiento demográfico sin aumentar el ingreso promedio por habitante.
3. **Implicación empírica (PWT):** Según las propiedades de la función neoclásica, la acumulación de capital por sí sola enfrenta rendimientos decrecientes y eventualmente se frena. Un país capaz de sostener una mayor $\gamma_A$ (mediante innovación, educación y eficiencia institucional) desplaza continuamente hacia arriba su función de producción, generando una brecha creciente en el ingreso per cápita respecto a economías con PTF estancada.

</main>

### Solución del Ejercicio 2

<button id="Show2" class="btn-solucion">Ver solución</button>
<main id="botoncito2" style="display:none;">

1. **Regla del producto sobre $k_t = K_t L_t^{-1}$:**
   $$
   \dot{k}_t = \frac{d}{dt}(K_t L_t^{-1}) = \dot{K}_t L_t^{-1} - K_t L_t^{-2} \dot{L}_t = \frac{\dot{K}_t}{L_t} - \frac{K_t}{L_t}\frac{\dot{L}_t}{L_t} = \frac{\dot{K}_t}{L_t} - n k_t
   $$
   Cuando $n > 0$, el crecimiento poblacional diluye el capital existente en una cuantía $n k_t$ por período, de modo que $\dot{k}_t < \frac{\dot{K}_t}{L_t}$.
2. **Ecuación fundamental y $\gamma_k$:**
   Sustituyendo $\frac{\dot{K}_t}{L_t} = \frac{s Y_t - \delta K_t}{L_t} = s A k_t^\alpha - \delta k_t$ en el resultado anterior:
   $$
   \dot{k}_t = s A k_t^\alpha - \delta k_t - n k_t = s A k_t^\alpha - (n + \delta)k_t
   $$
   Dividiendo por $k_t > 0$:
   $$
   \gamma_k = \frac{\dot{k}_t}{k_t} = s A k_t^{\alpha - 1} - (n + \delta)
   $$

3. **Caso modelo AK ($Y_t = A K_t$, $\alpha = 1$):**
   En este caso $y_t = A k_t$, violando las condiciones de Inada (el producto marginal del capital es constante e igual a $A$, no tiende a cero). La ecuación de crecimiento se vuelve $\gamma_k = s A - (n + \delta)$. Si $s A > n + \delta$, la tasa de crecimiento es positiva y constante para siempre, por lo que **no existe estado estacionario finito** y la economía crece indefinidamente sin convergencia.

</main>

### Solución del Ejercicio 3

<button id="Show3" class="btn-solucion">Ver solución</button>
<main id="botoncito3" style="display:none;">

1. **Cuatro derivadas parciales de $k^*$:**
   $$
   \frac{\partial k^*}{\partial s} = \frac{1}{1-\alpha}\left(\frac{s A}{n+\delta}\right)^{\frac{\alpha}{1-\alpha}} \frac{A}{n+\delta} > 0
   $$
   $$
   \frac{\partial k^*}{\partial A} = \frac{1}{1-\alpha}\left(\frac{s A}{n+\delta}\right)^{\frac{\alpha}{1-\alpha}} \frac{s}{n+\delta} > 0
   $$
   $$
   \frac{\partial k^*}{\partial n} = -\frac{1}{1-\alpha}\left(\frac{s A}{n+\delta}\right)^{\frac{\alpha}{1-\alpha}} \frac{s A}{(n+\delta)^2} < 0
   $$
   $$
   \frac{\partial k^*}{\partial \delta} = -\frac{1}{1-\alpha}\left(\frac{s A}{n+\delta}\right)^{\frac{\alpha}{1-\alpha}} \frac{s A}{(n+\delta)^2} < 0
   $$

2. **Efecto multiplicador de $A$ sobre $y^*$:**
   Manteniendo $k$ fijo, un aumento de $A$ eleva el producto directamente en $k^\alpha$. Pero en el modelo de Solow, ese mayor ingreso también genera mayor ahorro ($s A k^\alpha$), lo que induce acumulación adicional de capital hasta un nuevo $k^*$ más alto. Por eso el exponente total de $A$ en $y^*$ es $\frac{1}{1-\alpha} > 1$ (efecto directo más efecto inducido vía acumulación de capital).
3. **Cadena causal ante caída de $n$:**
   Al caer $n$ de $3{,}0\%$ a $1{,}2\%$, la recta de depreciación ampliada $(n+\delta)k_t$ rota hacia abajo. En el $k_0^*$ inicial se genera un superávit de inversión ($\dot{k}_t > 0$), por lo que $\gamma_k$ y $\gamma_y$ se vuelven positivos temporalmente. Conforme $k_t$ se profundiza hacia el nuevo $k_1^* > k_0^*$, los rendimientos decrecientes reducen gradualmente $\gamma_y$ hasta regresar a $0$. Resultado: **efecto nivel permanente ($y_1^* > y_0^*$) y efecto tasa de crecimiento transitorio**.

</main>

### Solución del Ejercicio 4

<button id="Show4" class="btn-solucion">Ver solución</button>
<main id="botoncito4" style="display:none;">

1. **Falsa.** En el largo plazo (estado estacionario), $\gamma_y = 0$ independientemente del valor de $s$. Duplicar $s$ aumenta el **nivel** $y^*$ en un factor $2^{\frac{\alpha}{1-\alpha}}$ y genera crecimiento positivo solo durante la transición, pero no altera la tasa de crecimiento de largo plazo.
2. **Verdadera.** En estado estacionario, $\gamma_Y = n$, por lo que el país con mayor $n$ expande su PIB agregado más rápido. Sin embargo, como $\frac{\partial y^*}{\partial n} < 0$, una mayor dilución demográfica reduce el capital por trabajador estacionario y, con ello, el PIB per cápita $y^*$.
3. **Falsa.** De $\gamma_K = s A k_t^{\alpha - 1} - \delta$, si la economía parte con un exceso de capital muy elevado ($k_t > \left(\frac{s A}{\delta}\right)^{\frac{1}{1-\alpha}}$), entonces $s A k_t^{\alpha - 1} < \delta$ y la tasa de crecimiento del capital agregado $\gamma_K$ se vuelve **negativa** (el desgaste supera a la inversión bruta). Las condiciones de Inada garantizan que $\lim_{k \to \infty} f'(k) = 0$, justamente permitiendo que $\gamma_K$ se vuelva negativo para $k$ suficientemente grande (con asíntota $-\delta$).
4. **Falsa en la justificación.** Cuando $s > \alpha$, la economía efectivamente está en ineficiencia dinámica, pero su producto per cápita $y^*$ es **mayor** (no menor) que $y_{OR}^*$, porque $k^* > k_{OR}$ y $y(k)$ es estrictamente creciente. Lo que es menor que en la Regla de Oro es el **consumo per cápita** ($c^* < c_{OR}^*$).

</main>

### Solución del Ejercicio 5

<button id="Show5" class="btn-solucion">Ver solución</button>
<main id="botoncito5" style="display:none;">

1. **Estado estacionario inicial y capital tras el terremoto:**
   Con $A = 4, \alpha = 0{,}5, s = 0{,}25, n+\delta = 0{,}10$:
   $$
   k^* = \left(\frac{0{,}25 \times 4}{0{,}10}\right)^2 = 10^2 = 100, \qquad y^* = 4 \sqrt{100} = 40
   $$
   Si se destruye el $64\%$ del capital y $L_t$ permanece intacto, sobrevive el $36\%$ de $k^*$:
   $$
   k_{\text{post}} = 0{,}36 \times 100 = 36
   $$

2. **Tasas de crecimiento instantáneas tras el choque:**
   Evaluamos $\gamma_k = s A k_{\text{post}}^{\alpha - 1} - (n+\delta)$:
   $$
   \gamma_k = 0{,}25 \times 4 \times (36)^{-0{,}5} - 0{,}10 = \frac{1}{6} - \frac{1}{10} = 0{,}1667 - 0{,}10 = 0{,}0667 \quad (+6{,}67\% \text{ anual})
   $$
   Y la tasa de crecimiento del PIB per cápita es:
   $$
   \gamma_y = \alpha \gamma_k = 0{,}5 \times 0{,}0667 = 0{,}0333 \quad (+3{,}33\% \text{ anual})
   $$

3. **Convergencia:** Como el desastre no alteró los parámetros estructurales ($s, A, n, \delta, \alpha$), la economía converge exactamente de vuelta a $k^* = 100$ y $y^* = 40$. El rebote acelerado se explica porque, al caer $k$ de $100$ a $36$, el producto marginal del capital sobreviviente se dispara muy por encima de la depreciación ampliada, generando un fuerte superávit de inversión neta por trabajador.

</main>

### Solución del Ejercicio 6

<button id="Show6" class="btn-solucion">Ver solución</button>
<main id="botoncito6" style="display:none;">

1. **Equilibrios de Alfa y Beta ($A = 5, \alpha = 0{,}3, n+\delta = 0{,}10$):**
   - **Alfa ($s = 0{,}20$):**
     $$
     k_{\text{Alfa}}^* = \left(\frac{0{,}20 \times 5}{0{,}10}\right)^{\frac{1}{0{,}7}} = 10^{\frac{10}{7}} \approx 26{,}83, \qquad y_{\text{Alfa}}^* = 5 (26{,}83)^{0{,}3} \approx 13{,}41
     $$
     $$
     c_{\text{Alfa}}^* = (1 - 0{,}20) \times 13{,}41 \approx 10{,}73
     $$
   - **Beta ($s = 0{,}45$):**
     $$
     k_{\text{Beta}}^* = \left(\frac{0{,}45 \times 5}{0{,}10}\right)^{\frac{1}{0{,}7}} = (22{,}5)^{\frac{10}{7}} \approx 85{,}37, \qquad y_{\text{Beta}}^* = 5 (85{,}37)^{0{,}3} \approx 18{,}97
     $$
     $$
     c_{\text{Beta}}^* = (1 - 0{,}45) \times 18{,}97 \approx 10{,}43
     $$

2. **Regla de Oro ($s_{OR} = \alpha = 0{,}30$):**
   $$
   k_{OR} = \left(\frac{0{,}30 \times 5}{0{,}10}\right)^{\frac{10}{7}} = 15^{\frac{10}{7}} \approx 47{,}87, \qquad y_{OR}^* = 5 (47{,}87)^{0{,}3} \approx 15{,}96
   $$
   $$
   c_{OR}^* = (1 - 0{,}30) \times 15{,}96 \approx 11{,}17
   $$

3. **Evaluación de eficiencia dinámica:** **Beta es dinámicamente ineficiente** porque $s_{\text{Beta}} = 0{,}45 > 0{,}30 = \alpha$ (produce más que Alfa, $18{,}97 > 13{,}41$, pero consume menos, $10{,}43 < 10{,}73$, y menos que la Regla de Oro, $11{,}17$). Si Beta reduce $s$ a $0{,}30$, el consumo de la generación actual **sube de inmediato** (se destina menor fracción del ingreso al ahorro) y el consumo de todas las generaciones futuras converge a $c_{OR}^* = 11{,}17 > 10{,}43$. En cambio, si Alfa ($s = 0{,}20 < \alpha$) sube su ahorro a $0{,}30$, la generación actual **sí debe sacrificar consumo** hoy durante la transición para que las generaciones futuras disfruten de $11{,}17 > 10{,}73$.

</main>

### Solución del Ejercicio 7 (Reto)

<button id="Show7" class="btn-solucion">Ver solución</button>
<main id="botoncito7" style="display:none;">

1. **Ecuación fundamental en unidades de trabajo efectivo:**
   Escribimos $\tilde{k}_t = K_t A_t^{-1} L_t^{-1}$ y tomamos logaritmos: $\ln \tilde{k}_t = \ln K_t - \ln A_t - \ln L_t$. Derivando respecto al tiempo $t$:
   $$
   \frac{\dot{\tilde{k}}_t}{\tilde{k}_t} = \frac{\dot{K}_t}{K_t} - \frac{\dot{A}_t}{A_t} - \frac{\dot{L}_t}{L_t} = \frac{\dot{K}_t}{K_t} - g - n
   $$
   Multiplicando ambos lados por $\tilde{k}_t$ y usando $\frac{\dot{K}_t}{K_t} \tilde{k}_t = \frac{\dot{K}_t}{A_t L_t}$:
   $$
   \dot{\tilde{k}}_t = \frac{\dot{K}_t}{A_t L_t} - (n + g)\tilde{k}_t
   $$
   Como $\dot{K}_t = s Y_t - \delta K_t$, al dividir por $A_t L_t$ resulta $\frac{\dot{K}_t}{A_t L_t} = s \tilde{y}_t - \delta \tilde{k}_t = s \tilde{k}_t^\alpha - \delta \tilde{k}_t$. Sustituyendo:
   $$
   \dot{\tilde{k}}_t = s \tilde{k}_t^{\alpha} - (n + g + \delta)\tilde{k}_t
   $$

2. **Estado estacionario y crecimiento balanceado:**
   Igualando $\dot{\tilde{k}}_t = 0$:
   $$
   \tilde{k}^* = \left(\frac{s}{n + g + \delta}\right)^{\frac{1}{1-\alpha}}, \qquad \tilde{y}^* = \left(\frac{s}{n + g + \delta}\right)^{\frac{\alpha}{1-\alpha}}
   $$
   Como $y_t \equiv \frac{Y_t}{L_t} = A_t \tilde{y}^*$, en estado estacionario $\tilde{y}^*$ es constante, de modo que:
   $$
   \gamma_y = \frac{\dot{A}_t}{A_t} + \frac{\dot{\tilde{y}}^*}{\tilde{y}^*} = g + 0 = g
   $$
   Y como $Y_t = y_t L_t$, el PIB agregado crece a tasa $\gamma_Y = \gamma_y + n = g + n$. Así, el progreso técnico aumentador de trabajo explica el crecimiento sostenido del PIB per cápita observado en los datos de largo plazo.

</main>

> **Errores frecuentes:** Al resolver problemas con progreso técnico aumentador de trabajo, recuerda que la tasa de crecimiento del PIB per cápita en estado estacionario es $g$ (el crecimiento de $A_t$), mientras que las variables por unidad de trabajo efectivo ($\tilde{k}^*, \tilde{y}^*$) son las que permanecen constantes.

## Referencias

- De Gregorio, J. (2007). *Macroeconomía: Teoría y Políticas*. Pearson Educación.
- Gómez Muñoz, W. A. (2026). *Notas didácticas de Macroeconomía I: El modelo de Solow-Swan* e *Introducción al crecimiento económico*. Universidad de Antioquia.
- Solow, R. M. (1956). A Contribution to the Theory of Economic Growth. *The Quarterly Journal of Economics*, 70(1), 65-94.

> **Siguiente paso:** Repasa la teoría completa en las clases [Clase 24](/cursos/macroeconomia-i/macroeconomia-i-clase-24 "Hechos del crecimiento y función neoclásica"), [Clase 25](/cursos/macroeconomia-i/macroeconomia-i-clase-25 "Modelo de Solow-Swan y convergencia") y [Clase 26](/cursos/macroeconomia-i/macroeconomia-i-clase-26 "Regla de Oro e ineficiencia dinámica").
