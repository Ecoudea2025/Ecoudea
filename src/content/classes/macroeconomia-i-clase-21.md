---
title: "Clase 21: El Modelo Intertemporal Real (Parte I) — Oferta Agregada (Ys), Demanda Agregada (Yd) y Equilibrio General"
course: "macroeconomia-i"
order: 21
classType: "clase"
unit: "Unidad 4: Modelo Intertemporal Real y Equilibrio General"
description: "Construcción microfundamentada del modelo intertemporal real: mercado de trabajo, derivación simultánea en 3 paneles de Ys, equivalencia ricardiana, línea de 45 grados para Yd y definición de equilibrio general competitivo."
math: true
interactive: true
conceptos: ["Oferta agregada intertemporal", "Demanda agregada intertemporal", "Equilibrio general competitivo", "Cruz de 45 grados"]
---

## Motivación y Puente Conceptual

En los modelos de dos períodos sin producción endógena, el ingreso de cada período se toma como dado y la tasa de interés real ajusta únicamente el ahorro y el consumo. Sin embargo, para entender los ciclos económicos reales (enfoque **RBC**, *Real Business Cycles*) y cómo los choques de productividad, de capital o de política fiscal se transmiten simultáneamente al empleo, los salarios, la producción y la tasa de interés, debemos integrar dos mercados en un mismo marco intertemporal: el **mercado de trabajo** y el **mercado de bienes**.

Siguiendo el desarrollo de Williamson (Capítulo 11) y la formalización de clase, en esta lección construiremos paso a paso las dos grandes curvas del equilibrio macroeconómico en el plano `$(Y_1, r)$`:

1. La **curva de oferta agregada `$(Y^s)$`**, derivada simultáneamente desde el equilibrio del mercado laboral y la función de producción.
2. La **curva de demanda agregada `$(Y^d)$`**, derivada desde la igualdad entre producto y gasto agregado `$(Y = DA)$` en el diagrama de `$45^\circ$`, incorporando la **equivalencia ricardiana** y la decisión óptima de inversión de las firmas.

---

## Definición Formal de Equilibrio General Competitivo

Antes de graficar cada bloque por separado, conviene fijar con precisión qué significa que la economía esté en **equilibrio general competitivo** en este modelo de dos períodos (`$t = 1$` presente, `$t = 2$` futuro).

Dada la política fiscal exógena del gobierno `$(G_1, G_2, T_1, T_2)$`, el stock de capital inicial `$(K_1)$` y las productividades totales de los factores `$(z_1, z_2)$`, un **equilibrio general competitivo** es una asignación óptima de consumo `$(C_1^*, C_2^*)$`, inversión `$(I_1^*)$`, trabajo `$(N_1^*, N_2^*)$` y un vector de precios de mercado competitivos `$(w_1^*, w_2^*, r^*)$` que garantiza simultáneamente:

1. **Maximización de la utilidad del hogar representativo:** El consumidor elige `$(C_1^*, C_2^*, l_1^*, l_2^*)$` (o equivalentemente la oferta de trabajo `$N_1^* = h - l_1^*$`) maximizando su utilidad intertemporal sujeto a su restricción presupuestaria intertemporal, tomando como dados los precios `$(w_1^*, w_2^*, r^*)$` y los impuestos `$(T_1, T_2)$`.
2. **Maximización del valor presente de los beneficios de la firma:** La firma representativa elige la demanda de trabajo `$(N_1^*, N_2^*)$` y la inversión óptima `$(I_1^*)$` maximizando el valor presente de sus beneficios `$\Pi_1 + \frac{\Pi_2}{1+r}$`, tomando como dados los precios de mercado.
3. **Cumplimiento de la restricción presupuestaria intertemporal del gobierno:** El valor presente del gasto público iguala al valor presente de la recaudación tributaria:

$$
G_1 + \frac{G_2}{1+r} = T_1 + \frac{T_2}{1+r}
$$

4. **Vaciado de todos los mercados:** Se igualan oferta y demanda en el mercado de trabajo `$(N^d = N^s)$`, en el mercado de bienes `$(Y_1 = C_1 + I_1 + G_1)$` y, por **Ley de Walras**, queda automáticamente en equilibrio el mercado de crédito `$(S^p + S^g = I_1)$`.

---

## Bloque I: El Mercado de Trabajo y la Curva de Oferta Agregada `$(Y^s)$`

### 1. La Firma Representativa: Función de Producción y Demanda de Trabajo `$(N^d)$`

La firma produce bienes en el período `$1$` combinando capital predeterminado `$K_1$` y trabajo contratado `$N_1$` mediante una tecnología Cobb-Douglas con rendimientos constantes a escala y productividad total de los factores (PTF) `$z_1 > 0$`:

$$
Y_1 = F(K_1, N_1, z_1) = z_1 K_1^\alpha N_1^{1-\alpha}, \qquad \alpha \in (0, 1)
$$

En el período presente, la firma maximiza su beneficio corriente `$\Pi_1 = Y_1 - w_1 N_1 - I_1$`. Respecto al factor trabajo, la condición de primer orden exige igualar el **producto marginal del trabajo** `$(PMgN)$` al **salario real** `$(w_1)$`:

$$
\frac{\partial \Pi_1}{\partial N_1} = 0 \iff PMgN \equiv \frac{\partial Y_1(N_1, K_1, z_1)}{\partial N_1} = (1-\alpha) z_1 K_1^\alpha N_1^{-\alpha} = w_1
$$

Despejando `$N_1$` en función del salario real, obtenemos la **curva de demanda de trabajo** `$N^d$`:

$$
N^d(w_1; z_1, K_1) = \left[ \frac{(1-\alpha) z_1}{w_1} \right]^{\frac{1}{\alpha}} K_1
$$

> **Intuición económica:** Como el capital `$K_1$` está fijo al inicio del período `$1$`, contratar trabajadores adicionales genera rendimientos marginales decrecientes `$(\frac{\partial PMgN}{\partial N_1} < 0)$`. Por eso la curva `$N^d$` tiene pendiente negativa en el plano `$(N_1, w_1)$`: la firma solo contratará más trabajo si el salario real cae. Además, cualquier choque positivo de PTF `$(\Delta z_1 > 0)$` o de capital `$(\Delta K_1 > 0)$` eleva el `$PMgN$` para cada nivel de empleo, desplazando `$N^d$` hacia la derecha y modificando las remuneraciones y asignaciones factoriales de equilibrio.

### 2. El Hogar Representativo: Oferta de Trabajo `$(N^s)$` e Intertemporalidad

El hogar dispone de `$h$` unidades de tiempo por período, divididas entre trabajo `$(N_1)$` y ocio `$(l_1 = h - N_1)$`. Sus condiciones marginales de optimización en el período `$1$` y entre períodos son:

$$
\begin{align*}
RMS_{l_1, C_1} &= w_1 \tag{1} \\
RMS_{C_1, C_2} &= 1 + r \tag{2}
\end{align*}
$$

De aquí se desprenden los **tres determinantes** de la oferta laboral corriente `$N^s(r)$`:

1. **Salario real corriente `$(w_1)$`:** Suponiendo que el efecto sustitución domina al efecto ingreso en el corto plazo, un mayor `$w_1$` encarece el ocio presente y eleva la cantidad de trabajo ofrecida `$(\frac{\partial N^s}{\partial w_1} > 0)$`. La curva `$N^s(r)$` tiene pendiente positiva.
2. **Tasa de interés real `$(r)$`:** El precio relativo del ocio presente frente al ocio futuro es `$\frac{w_1(1+r)}{w_2}$`. Si `$r$` sube, trabajar hoy y ahorrar el salario permite financiar más consumo y más ocio en el futuro (**sustitución intertemporal del ocio**). Por tanto, a mayor `$r$`, el hogar ofrece más trabajo para cualquier `$w_1$` dado: la curva `$N^s(r)$` se desplaza hacia la **derecha**.
3. **Riqueza intertemporal (efecto de `$G_1, G_2$` y `$T_1, T_2$`):** Como el ocio es un bien normal, una caída de la riqueza disponible a lo largo de la vida reduce el consumo de ocio y aumenta la oferta de trabajo, desplazando `$N^s(r)$` hacia la **derecha**.

### 3. Derivación Simultánea de `$Y^s$` en Tres Paneles

Para derivar la curva de oferta agregada `$Y^s = Y(N(r), z_1, K_1) = z_1 K_1^\alpha N_1(r)^{1-\alpha}$` en el plano `$(Y_1, r)$`, debemos seguir el cambio **simultáneo** en tres gráficas alineadas verticalmente:

- **Paso 1 (Panel superior — Mercado de trabajo, plano `$(N_1, w_1)$`):** Partimos de una tasa de interés inicial `$r_1$`. El cruce entre `$N^d$` y `$N^s(r_1)$` determina el empleo de equilibrio `$N_1$` y el salario real `$w_1$`. Si la tasa de interés sube a `$r_2 > r_1$`, la sustitución intertemporal del ocio desplaza la oferta laboral a la derecha hacia `$N^s(r_2)$`. En el nuevo equilibrio laboral, el empleo sube de `$N_1$` a `$N_2$` y el salario real cae de `$w_1$` a `$w_2$`.
- **Paso 2 (Panel medio — Función de producción, plano `$(N_1, Y_1)$`):** Proyectamos verticalmente el empleo de equilibrio hacia la función de producción `$Y_1 = z_1 K_1^\alpha N_1^{1-\alpha}$`. Al pasar de `$N_1$` a `$N_2$`, la producción agregada aumenta de `$Y_1$` a `$Y_2$`.
- **Paso 3 (Panel inferior — Oferta agregada, plano `$(Y_1, r)$`):** Emparejamos cada tasa de interés con el producto de equilibrio laboral que genera: los pares `$(Y_1, r_1)$` y `$(Y_2, r_2)$` trazan la curva **`$Y^s$` con pendiente positiva**.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/derivacion-ys-3paneles-light.svg" alt="Derivación simultánea en tres paneles: mercado laboral (N1, w1) arriba, función de producción (N1, Y1) en medio y curva de oferta agregada Ys (Y1, r) abajo." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/derivacion-ys-3paneles-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: derivación en 3 paneles de la curva de oferta agregada intertemporal $Y^s$ a partir de la sustitución intertemporal del ocio.</figcaption>
</figure>

### Forma Funcional Explícita Cobb-Douglas de `$Y^s(r)$`

Si las preferencias instantáneas son Cobb-Douglas `$U_t = c_t^\phi \ell_t^{1-\phi}$`, entonces `$u_{\ell_t} = (1-\phi) c_t^\phi \ell_t^{-\phi}$`. Sustituyendo en la condición intertemporal del ocio `$\beta \frac{u_{\ell_2}}{u_{\ell_1}} = \frac{w_2}{(1+r) w_1}$`:

$$
\beta \frac{c_2^\phi \ell_2^{-\phi}}{c_1^\phi \ell_1^{-\phi}} = \frac{w_2}{(1+r)w_1} \implies \ell_1^{-\phi} = \beta \frac{c_2^\phi \ell_2^{-\phi} (1+r) w_1}{c_1^\phi w_2}
$$

Despejando `$\ell_1$` y usando `$n_1 = h - \ell_1$`:

$$
n_1^{(s)}(r) = h - \left[ \beta \frac{c_2^\phi \ell_2^{-\phi} (1+r) w_1}{c_1^\phi w_2} \right]^{-\frac{1}{\phi}}
$$

Al reemplazar `$n_1^{(s)}(r)$` en la función de producción del período `$1$`, obtenemos la expresión cerrada de la oferta agregada:

$$
y_1^{(s)}(r) = z_1 K_1^\alpha \left[ h - \left( \beta \frac{c_2^\phi \ell_2^{-\phi} (1+r) w_1}{c_1^\phi w_2} \right)^{-\frac{1}{\phi}} \right]^{1-\alpha}
$$

Se verifica analíticamente que un mayor `$r$` reduce el término restado a `$h$`, elevando `$n_1^{(s)}$` y `$y_1^{(s)}$`.

#### ¿Qué desplaza la curva `$Y^s$`?

| Choque Exógeno | Mecanismo en el Mercado Laboral y Producción | Desplazamiento de `$Y^s$` en `$(Y_1, r)$` |
| :--- | :--- | :--- |
| **Aumento de PTF `$(\Delta z_1 > 0)$`** | Sube `$PMgN$` (`$N^d$` a la derecha) y sube la función de producción `$z_1 K_1^\alpha N_1^{1-\alpha}$`. Para cada `$r$`, hay más empleo y más producto. | **Hacia la derecha** `$(Y_1^s \to Y_2^s)$`. |
| **Aumento de capital inicial `$(\Delta K_1 > 0)$`** | Idéntico cualitativamente a `$\Delta z_1 > 0$`: sube `$PMgN$` y sube la función de producción. (Si `$K_1$` cae, por desastre natural, `$Y^s$` va a la izquierda). | **Hacia la derecha** (o **izquierda** si `$\nabla K_1$`). |
| **Aumento de gasto público (`$\Delta G_1 > 0$` o `$\Delta G_2 > 0$`)** | Aumenta el valor presente de los impuestos, cae la riqueza intertemporal, cae el ocio y sube la oferta de trabajo (`$N^s$` a la derecha) para cada `$r$`. | **Hacia la derecha** `$(Y_1^s \to Y_2^s)$`. |

---

## Bloque II: El Mercado de Bienes, Equivalencia Ricardiana y la Curva de Demanda Agregada `$(Y^d)$`

### 1. Restricción del Gobierno y Equivalencia Ricardiana en el Consumo `$(C_1)$`

El gobierno financia su secuencia de gasto exógeno `$(G_1, G_2)$` mediante impuestos de suma alzada `$(T_1, T_2)$` y emisión de deuda pública `$B_1^g$` que paga la tasa real `$r$`:

$$
\begin{align*}
G_1 &= T_1 + B_1^g \tag{Período 1} \\
G_2 + (1+r) B_1^g &= T_2 \tag{Período 2}
\end{align*}
$$

Despejando `$B_1^g$` de la primera ecuación y sustituyendo en la segunda obtenemos la **restricción presupuestaria intertemporal del gobierno**:

$$
G_1 + \frac{G_2}{1+r} = T_1 + \frac{T_2}{1+r}
$$

Y en términos de cambios o variaciones de política fiscal:

$$
\Delta G_1 + \frac{\Delta G_2}{1+r} = \Delta T_1 + \frac{\Delta T_2}{1+r}
$$

Ahora observemos la función de consumo óptimo derivada de la maximización intertemporal del hogar (por ejemplo, con preferencias Cobb-Douglas `$U = \alpha \ln C_1 + (1-\alpha)\ln C_2$` o equivalente):

$$
C_1 = \alpha \left[ Y_1 + \frac{Y_2}{1+r} - T_1 - \frac{T_2}{1+r} \right]
$$

Al reemplazar la restricción del gobierno en la expresión del consumo óptimo, los impuestos desaparecen y quedan sustituidos por el valor presente del gasto público:

$$
C_1 = \alpha \left[ Y_1 + \frac{Y_2}{1+r} - G_1 - \frac{G_2}{1+r} \right]
$$

> **Intuición económica (Equivalencia Ricardiana):** El consumo presente `$C_1$` depende de `$r$`, `$Y_1$`, `$Y_2$`, `$G_1$` y `$G_2$`, pero es **independiente de la secuencia temporal de impuestos `$(T_1, T_2)$`** siempre que `$G_1$` y `$G_2$` no cambien. Si el gobierno recorta hoy los impuestos `$(\Delta T_1 < 0)$` financiándose con deuda, los agentes racionales anticipan que deberán pagar mayores impuestos mañana `$(\Delta T_2 = -(1+r)\Delta T_1 > 0)$`, por lo que ahorran íntegramente el recorte tributario para pagar la deuda futura. En cambio, un aumento del gasto (`$\Delta G_1 > 0$` o `$\Delta G_2 > 0$`) sí reduce la riqueza privada disponible y contrae `$C_1$` a `$r$` constante.

De esta forma, la función de consumo agregado depende de `$(r, Y_1, G_1, G_2)$`, con:

- **Propensión marginal a consumir `$(PMC)$`:** `$\frac{\partial C_1}{\partial Y_1} = \alpha \in (0, 1)$`.
- **Efecto tasa de interés:** `$\frac{\partial C_1}{\partial r} < 0$` (efecto sustitución intertemporal domina, reduciendo `$C_1$` cuando sube `$r$`).

### 2. La Decisión de Inversión Óptima de la Firma `$(I_1)$`

El capital evoluciona entre períodos según la ley de movimiento con tasa de depreciación `$\delta \in (0, 1)$`:

$$
K_2 = (1 - \delta) K_1 + I_1
$$

Al final del período `$2$`, la firma liquida el capital remanente `$(1-\delta)K_2$`. El beneficio futuro es `$\Pi_2 = z_2 F(K_2, N_2) - w_2 N_2 + (1-\delta)K_2$`. Al maximizar el valor presente `$V = \Pi_1 + \frac{\Pi_2}{1+r}$` respecto a `$I_1$` (recordando que `$\frac{\partial K_2}{\partial I_1} = 1$`):

- **Costo marginal de invertir `$(CMg(I_1))$`:** `$1$` unidad de beneficio presente sacrificada hoy.
- **Beneficio marginal de invertir `$(BMg(I_1))$`:** `$\frac{PMgK_2 + 1 - \delta}{1 + r}$`.

Igualando `$BMg(I_1) = CMg(I_1)$`:

$$
\frac{PMgK_2 + 1 - \delta}{1+r} = 1 \iff PMgK_2(K_2, z_2, N_2) - \delta = r
$$

O equivalentemente, `$PMgK_2 = r + \delta$` (el producto marginal del capital futuro iguala al **costo de uso del capital**). De esta condición óptima se deduce que la demanda de inversión `$I_1(r, K_1, z_2, \delta)$` cumple:

1. **Respecto a `$r$` `$(\frac{\partial I_1}{\partial r} < 0)$`:** Un aumento de la tasa de interés real eleva el costo de oportunidad de invertir frente a prestar en bonos, reduciendo `$I_1$`.
2. **Respecto a `$z_2$` `$(\frac{\partial I_1}{\partial z_2} > 0)$`:** Una mayor PTF futura esperada eleva `$PMgK_2$` para cada nivel de `$K_2$`, estimulando la inversión presente (`$I^d$` se desplaza a la derecha).
3. **Respecto a `$K_1$` `$(\frac{\partial I_1}{\partial K_1} < 0)$`:** Como `$K_2 = (1-\delta)K_1 + I_1$`, un mayor stock inicial `$K_1$` deja más capital sobreviviente para el período `$2$`, reduciendo `$PMgK_2$` y desincentivando la inversión nueva (`$I^d$` se desplaza a la izquierda).
4. **Respecto a `$\delta$` (depreciación):** Tiene dos efectos opuestos sobre `$I_1$`: por un lado, aumenta el costo de uso `$r + \delta$` (desincentiva `$K_2$` deseado); por otro, destruye una mayor fracción del capital inicial `$(1-\delta)K_1$`, exigiendo mayor inversión de reposición para alcanzar un mismo `$K_2$`.

### 3. Derivación Simultánea de `$Y^d$` con la Línea de `$45^\circ$`

La **demanda agregada corriente `$(DA)$`** en economía cerrada es la suma del consumo deseado, la inversión deseada y el gasto público:

$$
DA(Y_1; r, G_1, G_2, K_1, z_2) = C_1(Y_1, r, G_1, G_2) + I_1(r, K_1, z_2, \delta) + G_1
$$

En el diagrama de `$45^\circ$` (Panel superior), graficamos `$DA$` en el eje vertical contra el ingreso/producto corriente `$Y_1$` en el eje horizontal. La pendiente de la recta `$DA$` es la propensión marginal a consumir `$(PMC \in (0, 1))$`, porque ni `$I_1$` ni `$G_1$` dependen de `$Y_1$`. El equilibrio del mercado de bienes para una tasa de interés dada se alcanza donde `$Y_1 = DA$`, es decir, en el cruce con la **recta de `$45^\circ$`**:

- **Paso 1 (Panel superior — Cruz de `$45^\circ$`, plano `$(Y_1, DA)$`):** Para una tasa `$r_1$`, la curva `$DA(r_1)$` corta la línea de `$45^\circ$` en el producto de equilibrio de demanda `$Y_1$`. Si la tasa de interés sube a `$r_2 > r_1$`, caen tanto `$C_1$` como `$I_1$`: la curva `$DA$` se desplaza **paralelamente hacia abajo** hasta `$DA(r_2)$`, y el nuevo cruce con la recta de `$45^\circ$` ocurre en un nivel menor `$Y_2 < Y_1$`.
- **Paso 2 (Panel inferior — Curva `$Y^d$`, plano `$(Y_1, r)$`):** Proyectamos verticalmente `$Y_1$` y `$Y_2$` hacia abajo y los emparejamos con `$r_1$` y `$r_2$`. Los pares `$(Y_1, r_1)$` y `$(Y_2, r_2)$` trazan la **curva de demanda agregada `$Y^d$` con pendiente negativa**.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/derivacion-yd-45grados-light.svg" alt="Panel superior con la línea de 45 grados y desplazamientos descendentes de DA ante un alza de r; panel inferior con la curva Yd decreciente resultante." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/derivacion-yd-45grados-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: derivación de la curva de demanda agregada intertemporal $Y^d$ desde la cruz de $45^\circ$.</figcaption>
</figure>

---

## Síntesis: El Sistema Completo en Equilibrio General

Al superponer las curvas `$Y^s$` y `$Y^d$` en el plano `$(Y_1, r)$` junto con el equilibrio del mercado laboral `$(N_1, w_1)$`, obtenemos el modelo completo:

1. El cruce de `$Y^d$` y `$Y^s$` determina simultáneamente el producto de equilibrio `$Y_1^*$` y la tasa de interés real de equilibrio `$r^*$`.
2. Esa tasa `$r^*$` fija la posición exacta de la oferta laboral `$N^s(r^*)$` en el mercado de trabajo.
3. El cruce de `$N^d$` y `$N^s(r^*)$` determina el **empleo de equilibrio `$N_1^*$`** y el **salario real de equilibrio `$w_1^*$`**.
4. Finalmente, conocidos `$Y_1^*$` y `$r^*$`, quedan determinados el **consumo óptimo `$C_1^*$`** y la **inversión óptima `$I_1^*$`** que vacían el mercado de bienes.

### Explorador Interactivo del Equilibrio General

Interactúa con ambos mercados simultáneamente antes de pasar a la estática comparativa formal de la Clase 22:

<eco-plot model="modelo-intertemporal-real"></eco-plot>

En la siguiente clase aplicaremos este sistema de equilibrio general para resolver la **estática comparativa completa** de los cuatro choques centrales: gasto público `$(\Delta G_1)$`, destrucción de capital `$(\nabla K_1)$`, choque de PTF presente `$(\Delta z_1)$` y expectativas con incertidumbre sobre la PTF futura `$(E[\Delta z_2])$`.
