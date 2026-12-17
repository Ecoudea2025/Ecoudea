---
title: "Clase 24: Hechos del Crecimiento y Función Neoclásica"
course: "macroeconomia-i"
order: 24
classType: "clase"
unit: "Unidad 6: Crecimiento Económico"
description: "Hechos estilizados del crecimiento (PWT), función de producción neoclásica, condiciones de Inada y contabilidad del crecimiento."
math: true
bloom: [entender, aplicar, analizar]
---

## 1. Punto de partida y motivación

Hasta ahora nuestro recorrido por el curso se ha concentrado en el corto y mediano plazo: vimos cómo los hogares suavizan su consumo, cómo las firmas ajustan su capital ante cambios en la tasa de interés real, cómo la política fiscal enfrenta restricciones intertemporales y cómo el dinero interactúa con los precios en la [Clase 23](/cursos/macroeconomia-i/macroeconomia-i-clase-23 "Recorderis: modelo cash-in-advance, neutralidad monetaria e inflación"). En todas esas unidades tomamos la capacidad productiva de largo plazo como un telón de fondo relativamente estable.

Sin embargo, la pregunta más decisiva para el bienestar material de una sociedad no es si el producto fluctúa un par de puntos porcentuales alrededor de su tendencia este trimestre, sino **por qué la tendencia misma crece a velocidades tan distintas entre países**. Al observar las series históricas de la Penn World Table (PWT) entre 1950 y 2014, emergen cuatro preguntas que estructuran toda la teoría moderna del crecimiento económico:

1. ¿Qué determina el proceso de crecimiento económico sostenido de un país?
2. ¿Cómo se mide rigurosamente el crecimiento del nivel de vida y la contribución de cada factor?
3. ¿Qué diferencia los procesos de crecimiento entre economías y por qué unos países son mucho más ricos que otros?
4. ¿Por qué países que partieron con ingresos por habitante prácticamente idénticos hace medio siglo exhiben hoy brechas abismales?

### Lo que muestran los datos: Colombia frente al mundo

Cuando comparamos la evolución del PIB per cápita real de Colombia entre 1955 y 2014 frente a tres grupos de referencia (pares latinoamericanos de ingreso similar como Bolivia, Brasil, Ecuador, Panamá, Paraguay y Perú; economías tradicionalmente más ricas de la región como Argentina, Chile, Uruguay y Venezuela; y economías de la OCDE junto con los milagros asiáticos como Estados Unidos, Reino Unido, Francia, Alemania, Japón y Corea del Sur), aparece un patrón revelador.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-hechos-estilizados-pib-light.svg" alt="Trayectorias estilizadas del PIB per cápita real entre 1955 y 2014 para Estados Unidos, Corea del Sur, Chile, Colombia y Bolivia según datos de la Penn World Table" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-hechos-estilizados-pib-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: trayectorias del PIB per cápita real (PWT) y el cruce de Corea del Sur con Colombia a mediados de los ochenta.</figcaption>
</figure>

A mediados de la década de 1950, Colombia tenía un PIB per cápita cercano al de Corea del Sur (de hecho, ligeramente superior según las series de paridad de poder adquisitivo de PWT) y muy próximo al de Brasil, Ecuador, Perú o Panamá. Sesenta años después, el mapa cambió por completo: Corea del Sur multiplicó su ingreso por habitante hasta acercarse al bloque europeo occidental, Chile se despegó del promedio suramericano desde mediados de los ochenta, Colombia mantuvo una senda de crecimiento positivo pero moderado, y países como Venezuela o Bolivia sufrieron largos episodios de estancamiento o volatilidad severa.

¿Qué fuerzas explican esa divergencia? En las series empíricas de la Penn World Table destacan dos candidatas inmediatas: el **esfuerzo de ahorro e inversión** (fracción del producto destinada a ampliar la capacidad productiva) y la **dinámica demográfica** (tasa de crecimiento de la población, $n$).

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-ahorro-poblacion-inversion-light.svg" alt="Comparación de la transición demográfica y las tasas de ahorro e inversión como porcentaje del PIB en economías latinoamericanas seleccionadas" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-ahorro-poblacion-inversion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: transición demográfica y ahorro en América Latina: $n$ cae, la tasa de ahorro se mantiene y la inversión repunta desde 1990.</figcaption>
</figure>

Mientras Colombia experimentó una caída sostenida de su tasa de crecimiento poblacional desde niveles cercanos al $3{,}2\%$ anual en los años cincuenta hasta alrededor del $1{,}6\%$ al iniciar el siglo XXI (una transición demográfica compartida con Brasil y Chile, aunque más tardía que la de Uruguay), su tasa de ahorro se mantuvo relativamente estable entre el $17\%$ y el $22\%$ del PIB, con un repunte marcado de la tasa de inversión recién en la década de 1990. Estos hechos estilizados motivaron la búsqueda de un marco formal capaz de conectar ahorro, demografía y tecnología.

---

## 2. Intuición antes del formalismo

Tras la Segunda Guerra Mundial, el estudio del crecimiento dejó de ser un asunto puramente descriptivo para convertirse en una prioridad de política económica por cuatro razones históricas señaladas por Amartya Sen (1974): los países devastados por la guerra necesitaban acelerar su reconstrucción; las economías industrializadas buscaban sostener tasas elevadas de expansión a largo plazo; las economías en vías de desarrollo necesitaban rutas para superar la pobreza estructural; y los países socialistas aspiraban a superar a las economías capitalistas mediante una acumulación acelerada de capital.

La intuición central del enfoque neoclásico propuesto de manera independiente por Robert Solow (1956) y Trevor Swan (1956) es sorprendentemente transparente. Imagina una economía como una gran planta productiva nacional donde trabajan $L_t$ personas equipadas con un acervo de máquinas, infraestructura y edificaciones llamado capital físico $K_t$, bajo un estado de conocimiento técnico $A_t$.

Si duplicas exactamente la cantidad de trabajadores y de máquinas manteniendo la misma receta tecnológica, obtendrás el doble de producción: una fábrica idéntica al lado de la primera produce lo mismo. Pero si mantienes fija la cantidad de trabajadores y solo agregas más máquinas una y otra vez, cada máquina adicional aporta menos producto extra que la anterior porque hay menos manos disponibles para operarla con eficiencia. Ese principio de <Def title="Rendimientos marginales decrecientes" text="Propiedad según la cual incrementar un factor productivo manteniendo los demás constantes genera aumentos cada vez menores en la producción total.">rendimientos marginales decrecientes</Def> será el corazón mecánico que impide el crecimiento infinito por mera acumulación de máquinas y explica por qué el crecimiento de largo plazo depende de algo más profundo.

---

## 3. Teoría rigurosa: la función de producción neoclásica

Para formalizar la relación entre insumos y producto agregado en el período $t \ge 0$, representamos la tecnología agregada mediante una función de producción neoclásica:

$$
Y_t = F(K_t, L_t, A_t) \tag{24.1}
$$

donde cada símbolo pertenece a su respectivo dominio económico:

- $Y_t > 0$ es el producto agregado real (PIB) en el período $t$ (variable de flujo).
- $K_t > 0$ es el acervo o stock de capital físico en el período $t$ (variable de stock).
- $L_t > 0$ representa el trabajo o población ocupada en el período $t$. Bajo el supuesto neoclásico de pleno empleo, $L_t$ coincide con la población total.
- $A_t > 0$ mide el nivel de tecnología o <Def title="Productividad Total de los Factores (PTF)" text="Componente de la producción que no se explica por el volumen de capital ni de trabajo, sino por la eficiencia organizacional, institucional y tecnológica.">productividad total de los factores (PTF)</Def>.

:::definicion Propiedades de la función de producción neoclásica

Una función de producción $F: \R_{++}^3 \to \R_{++}$, dos veces continuamente diferenciable en $(K_t, L_t)$, es **neoclásica** si satisface simultáneamente tres propiedades:

1. **Rendimientos constantes a escala (homogeneidad de grado 1 en $K_t$ y $L_t$):** Para todo escalar $\lambda > 0$,
   $$
   F(\lambda K_t, \lambda L_t, A_t) = \lambda F(K_t, L_t, A_t) \tag{24.2}
   $$

2. **Productos marginales positivos y decrecientes:**
   $$
   \frac{\partial F}{\partial K_t} > 0, \quad \frac{\partial^2 F}{\partial K_t^2} < 0, \qquad \frac{\partial F}{\partial L_t} > 0, \quad \frac{\partial^2 F}{\partial L_t^2} < 0 \tag{24.3}
   $$

3. **Condiciones de Inada:** El producto marginal de cada factor tiende a infinito cuando el factor es extremadamente escaso y tiende a cero cuando abunda indefinidamente:
   $$
   \lim_{K_t \to 0} \frac{\partial F}{\partial K_t} = \infty, \qquad \lim_{K_t \to \infty} \frac{\partial F}{\partial K_t} = 0 \tag{24.4}
   $$
   $$
   \lim_{L_t \to 0} \frac{\partial F}{\partial L_t} = \infty, \qquad \lim_{L_t \to \infty} \frac{\partial F}{\partial L_t} = 0 \tag{24.5}
   $$

:::

### Forma funcional Cobb-Douglas y su versión intensiva (per cápita)

En la teoría del crecimiento económico no basta con analizar variables agregadas como el PIB total: un país muy poblado puede tener un PIB gigante y, sin embargo, un nivel de vida modesto. Para saber si una economía se hace más rica o más pobre y comparar países de distinto tamaño, debemos normalizar dividiendo por la población ocupada $L_t$.

Elegimos en la ecuación $(24.1)$ la especificación Cobb-Douglas:

$$
Y_t = A_t K_t^{\alpha} L_t^{1-\alpha}, \qquad \alpha \in (0, 1) \tag{24.6}
$$

donde $\alpha$ representa la elasticidad producto del capital (y, bajo competencia perfecta, la participación del capital en el ingreso total), mientras que $1-\alpha$ es la participación del trabajo. Gracias a la homogeneidad de grado 1, podemos elegir $\lambda = \frac{1}{L_t}$ en la propiedad $(24.2)$:

$$
y_t \equiv \frac{Y_t}{L_t} = F\left(\frac{K_t}{L_t}, 1, A_t\right) = A_t \left(\frac{K_t}{L_t}\right)^{\alpha} (1)^{1-\alpha} = A_t k_t^{\alpha} \tag{24.7}
$$

donde $y_t \equiv Y_t / L_t$ es el **PIB per cápita** (o producto por trabajador) y $k_t \equiv K_t / L_t$ es la **razón capital-trabajo** (o capital per cápita). A la expresión $f(k_t) \equiv A k_t^\alpha$ la llamamos <Def title="Función de producción intensiva" text="Expresión de la tecnología en términos por trabajador que relaciona el capital per cápita con el producto per cápita.">función de producción intensiva</Def>.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/solow-funcion-produccion-inada-light.svg" alt="Función de producción intensiva y = A k^alpha ilustrando rendimientos marginales decrecientes en dos puntos y las condiciones de Inada" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/solow-funcion-produccion-inada-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: la función intensiva $y=Ak^{\alpha}$, su producto marginal decreciente y las condiciones de Inada en $0$ y en $\infty$.</figcaption>
</figure>

> **Intuición económica:** Las condiciones de Inada garantizan matemáticamente que la economía nunca se estanque en $k_t = 0$ (porque la primera unidad de capital es infinitamente productiva) ni explote hacia $k_t \to \infty$ (porque, a partir de cierto punto, el aporte marginal de cada máquina adicional se vuelve tan pequeño que ni siquiera alcanza a cubrir su propio desgaste).

### Dinámica de la población: tiempo discreto vs. tiempo continuo

Para estudiar el crecimiento necesitamos especificar cómo evolucionan los factores productivos. Suponemos que la población está plenamente ocupada y crece de manera exógena a una tasa constante $n > -1$ (habitualmente $n \ge 0$):

- **En tiempo discreto**, entre el período $t$ y $t+1$ la población aumenta en una proporción $n$, de modo que $L_{t+1} = (1+n) L_t$. Iterando desde $t=0$:
  $$
  L_t = (1+n)^t L_0 \tag{24.8}
  $$
- **En tiempo continuo**, la tasa instantánea de crecimiento poblacional se define como la derivada temporal dividida por el nivel:
  $$
  \frac{\dot{L}_t}{L_t} = n, \qquad \dot{L}_t \equiv \frac{d L_t}{dt} \tag{24.9}
  $$
  Integrando esta ecuación diferencial ordinaria separable con condición inicial $L(0) = L_0$, obtenemos la trayectoria exponencial:
  $$
  L_t = L_0 e^{nt} \tag{24.10}
  $$

En cuanto a la tecnología, en la versión básica del modelo suponemos que $A_t = A$ es constante, por lo que su tasa de crecimiento instantánea es $\gamma_A \equiv \frac{\dot{A}_t}{A_t} = 0$.

---

## 4. Derivación paso a paso: contabilidad del crecimiento del PIB

¿Cómo se traduce el crecimiento de los factores productivos en la tasa de crecimiento del PIB agregado $Y_t$? Vamos a deducir la ecuación fundamental de la **contabilidad del crecimiento** a partir de la función Cobb-Douglas $(24.6)$.

### Paso 1: Linealización mediante logaritmos naturales

Partimos de $Y_t = A_t K_t^{\alpha} L_t^{1-\alpha}$ y aplicamos logaritmos naturales a ambos lados (lo cual es válido porque $Y_t, A_t, K_t, L_t > 0$):

$$
\ln Y_t = \ln A_t + \alpha \ln K_t + (1 - \alpha) \ln L_t \tag{24.11}
$$

### Paso 2: Derivación respecto al tiempo $t$

Aplicamos la regla de la cadena a cada término con respecto al tiempo $t$, recordando que $\frac{d}{dt}(\ln X_t) = \frac{1}{X_t}\frac{d X_t}{dt} = \frac{\dot{X}_t}{X_t}$:

$$
\frac{\dot{Y}_t}{Y_t} = \frac{\dot{A}_t}{A_t} + \alpha \frac{\dot{K}_t}{K_t} + (1 - \alpha) \frac{\dot{L}_t}{L_t} \tag{24.12}
$$

Denotando con $\gamma_X \equiv \frac{\dot{X}_t}{X_t}$ la tasa de crecimiento de cualquier variable $X_t$ y sustituyendo $\frac{\dot{L}_t}{L_t} = n$:

$$
\gamma_Y = \gamma_A + \alpha \gamma_K + (1 - \alpha) n \tag{24.13}
$$

Y cuando la tecnología es constante ($\gamma_A = 0$), la expresión se simplifica a:

$$
\gamma_Y = \alpha \gamma_K + (1 - \alpha) n \tag{24.14}
$$

> **Advertencia metodológica:** En las ecuaciones $(24.13)$ y $(24.14)$ los pesos $\alpha$ y $(1-\alpha)$ suman exactamente $1$ gracias al supuesto de rendimientos constantes a escala. Si además queremos la tasa de crecimiento del **PIB per cápita** $\gamma_y$, basta recordar que $\ln y_t = \ln Y_t - \ln L_t$, de modo que $\gamma_y = \gamma_Y - n = \gamma_A + \alpha (\gamma_K - n)$.

> **Error común:** Muchos estudiantes confunden $\gamma_Y$ (tasa de crecimiento del PIB agregado) con $\gamma_y$ (tasa de crecimiento del PIB per cápita). Si el PIB agregado crece al $2\%$ anual y la población crece también al $2\%$ anual, el PIB per cápita crece al $0\%$: la economía es más grande en volumen, pero sus habitantes no son más ricos en promedio.

---

## 5. Ejemplos resueltos y ejercicio tipo parcial

### Ejemplo 1: Verificación de propiedades neoclásicas en una Cobb-Douglas

Suponga la función de producción $Y_t = 4 K_t^{0{,}3} L_t^{0{,}7}$. Demuestre algebraicamente que cumple las tres propiedades neoclásicas y obtenga su forma intensiva.

**Solución paso a paso:**

1. **Rendimientos constantes a escala:** Multiplicamos $K_t$ y $L_t$ por $\lambda > 0$:
   $$
   F(\lambda K_t, \lambda L_t, 4) = 4 (\lambda K_t)^{0{,}3} (\lambda L_t)^{0{,}7} = 4 \lambda^{0{,}3 + 0{,}7} K_t^{0{,}3} L_t^{0{,}7} = \lambda \left(4 K_t^{0{,}3} L_t^{0{,}7}\right) = \lambda Y_t
   $$

2. **Productos marginales positivos y decrecientes:** Calculamos la primera y segunda derivada respecto a $K_t$:
   $$
   \frac{\partial Y_t}{\partial K_t} = 4 (0{,}3) K_t^{-0{,}7} L_t^{0{,}7} = 1{,}2 \left(\frac{L_t}{K_t}\right)^{0{,}7} > 0
   $$
   $$
   \frac{\partial^2 Y_t}{\partial K_t^2} = 1{,}2 (-0{,}7) K_t^{-1{,}7} L_t^{0{,}7} = -0{,}84 K_t^{-1{,}7} L_t^{0{,}7} < 0
   $$
   De forma análoga para el trabajo: $\frac{\partial Y_t}{\partial L_t} = 2{,}8 (K_t / L_t)^{0{,}3} > 0$ y $\frac{\partial^2 Y_t}{\partial L_t^2} = -0{,}84 K_t^{0{,}3} L_t^{-1{,}3} < 0$.
3. **Condiciones de Inada:** Evaluamos los límites sobre el producto marginal del capital (para $L_t > 0$ fijo):
   $$
   \lim_{K_t \to 0^+} 1{,}2 \left(\frac{L_t}{K_t}\right)^{0{,}7} = \infty, \qquad \lim_{K_t \to \infty} 1{,}2 \left(\frac{L_t}{K_t}\right)^{0{,}7} = 0
   $$

4. **Forma intensiva:** Dividiendo por $L_t$, resulta $y_t = 4 k_t^{0{,}3}$.

### Ejemplo 2: Contabilidad del crecimiento y residuo de Solow

Una economía pequeña tiene una participación del capital en el ingreso $\alpha = 0{,}35$. Entre 2010 y 2020, su PIB real creció en promedio al $4{,}8\%$ anual ($\gamma_Y = 0{,}048$), su stock de capital físico creció al $6{,}0\%$ anual ($\gamma_K = 0{,}060$) y la población ocupada creció al $1{,}6\%$ anual ($n = 0{,}016$). Calcule: (a) la contribución porcentual de cada factor al crecimiento del PIB, (b) el residuo de Solow $\gamma_A$ y (c) la tasa de crecimiento del PIB per cápita $\gamma_y$.

**Solución paso a paso:**

1. **Contribución de los factores observables:**
   - Contribución del capital: $\alpha \gamma_K = 0{,}35 \times 0{,}060 = 0{,}0210$ ($2{,}10$ puntos porcentuales).
   - Contribución del trabajo: $(1 - \alpha) n = 0{,}65 \times 0{,}016 = 0{,}0104$ ($1{,}04$ puntos porcentuales).
   - Suma explicada por factores físicos: $0{,}0210 + 0{,}0104 = 0{,}0314$ ($3{,}14\%$).
2. **Residuo de Solow ($\gamma_A$):** Despejamos de la ecuación $(24.13)$:
   $$
   \gamma_A = \gamma_Y - \alpha \gamma_K - (1 - \alpha) n = 0{,}0480 - 0{,}0314 = 0{,}0166
   $$
   La PTF creció al $1{,}66\%$ anual, explicando $\frac{1{,}66}{4{,}80} \approx 34{,}6\%$ del crecimiento total del PIB.
3. **Crecimiento del PIB per cápita ($\gamma_y$):**
   $$
   \gamma_y = \gamma_Y - n = 0{,}0480 - 0{,}0160 = 0{,}0320 \quad (3{,}20\% \text{ anual})
   $$

### Ejercicio tipo parcial (estilo Wilman Gómez)

Considere una función de producción agregada $Y_t = A_t K_t^{\alpha} L_t^{1-\alpha}$ con $\alpha \in (0,1)$, donde el capital se acumula a tasa $\gamma_K$ y la población crece a tasa $n$.
1. Demuestre si una economía donde el capital y el trabajo crecen exactamente a la misma tasa ($\gamma_K = n$) puede sostener un crecimiento positivo del PIB per cápita cuando la tecnología es constante ($\gamma_A = 0$).
2. Suponga ahora que el gobierno logra reducir el crecimiento poblacional $n$ manteniendo constante $\gamma_K$ y $\gamma_A = 0$. Calcule el signo de $\frac{\partial \gamma_Y}{\partial n}$ y de $\frac{\partial \gamma_y}{\partial n}$, y explique económicamente por qué tienen signos opuestos.

<button id="Show1" class="btn-solucion">Ver solución</button>
<main id="botoncito1" style="display:none;">

**1. Crecimiento per cápita con $\gamma_K = n$ y $\gamma_A = 0$:**

Partimos de la tasa de crecimiento del producto per cápita:

$$
\gamma_y = \gamma_Y - n = \gamma_A + \alpha \gamma_K + (1 - \alpha) n - n = \gamma_A + \alpha (\gamma_K - n)
$$

Si $\gamma_K = n$ y $\gamma_A = 0$, entonces $\gamma_y = 0 + \alpha(n - n) = 0$. **No es posible sostener crecimiento positivo del PIB per cápita**: el capital agregado crece exactamente al ritmo suficiente para equipar a los nuevos trabajadores manteniendo constante $k_t = K_t/L_t$, por lo que el ingreso por habitante permanece estancado.

**2. Derivadas parciales respecto a $n$ e interpretación económica:**

Para el PIB agregado:

$$
\frac{\partial \gamma_Y}{\partial n} = 1 - \alpha > 0 \qquad \text{porque } \alpha \in (0, 1)
$$

Para el PIB per cápita:

$$
\frac{\partial \gamma_y}{\partial n} = \frac{\partial}{\partial n}\big[\alpha(\gamma_K - n)\big] = -\alpha < 0 \qquad \text{porque } \alpha > 0
$$

**Interpretación económica:** Una caída en $n$ reduce el número de nuevos trabajadores que ingresan a producir, lo que desacelera la expansión del producto **agregado** ($\gamma_Y$ cae en proporción $1-\alpha$). Sin embargo, al haber menos trabajadores repartiéndose el crecimiento del capital $\gamma_K$, la relación capital-trabajo $k_t$ se profundiza más rápido, elevando la tasa de crecimiento del producto **por trabajador** ($\gamma_y$ aumenta en proporción $\alpha$).

</main>

> **Errores frecuentes:** Al calcular $\frac{\partial \gamma_y}{\partial n}$, no olvides restar el $n$ del denominador de $y_t = Y_t/L_t$. Quien deriva solo $\gamma_Y$ concluye erróneamente que un menor crecimiento poblacional perjudica el crecimiento del nivel de vida.

---

## 6. Cierre y vocabulario clave

En esta primera entrega sobre crecimiento económico conectamos la evidencia empírica de la Penn World Table con la anatomía formal de la función de producción neoclásica. Tres ideas deben quedar firmemente ancladas antes de pasar a la dinámica del capital:

- **Evidencia comparada:** Las series históricas muestran divergencias profundas entre países que partieron con niveles de ingreso similares en 1955, asociadas a diferencias persistentes en tasas de ahorro, inversión y transición demográfica.
- **Función de producción intensiva:** Gracias a los rendimientos constantes a escala, podemos normalizar las variables agregadas por el trabajo ocupado $L_t$ y trabajar directamente con $y_t = A k_t^{\alpha}$, donde los rendimientos marginales decrecientes y las condiciones de Inada garantizan un comportamiento económico bien definido en los extremos.
- **Contabilidad del crecimiento:** La tasa de expansión del PIB agregado se descompone aditivamente en el residuo de Solow ($\gamma_A$), la contribución ponderada del capital ($\alpha \gamma_K$) y el aporte demográfico ($(1-\alpha)n$). Por su parte, la mejora efectiva del nivel de vida ($\gamma_y = \gamma_Y - n$) solo ocurre cuando el capital o la tecnología crecen más rápido que la población.

## Referencias

- De Gregorio, J. (2007). *Macroeconomía: Teoría y Políticas*. Pearson Educación.
- Gómez Muñoz, W. A. (2026). *Notas didácticas de Macroeconomía I: El modelo de Solow-Swan* e *Introducción al crecimiento económico*. Universidad de Antioquia.
- Sen, A. (1974). *Crecimiento económico* (compilación). Fondo de Cultura Económica.
- Solow, R. M. (1956). A Contribution to the Theory of Economic Growth. *The Quarterly Journal of Economics*, 70(1), 65-94.
- Swan, T. W. (1956). Economic Growth and Capital Accumulation. *Economic Record*, 32(2), 334-361.

> **Siguiente paso:** En la [Clase 25](/cursos/macroeconomia-i/macroeconomia-i-clase-25 "Modelo de Solow-Swan: acumulación de capital, estado estacionario y convergencia") introduciremos la tasa de ahorro exógena $s$ y la depreciación $\delta$ para deducir la ecuación fundamental de acumulación de capital per cápita y demostrar por qué las economías convergen a un estado estacionario.
