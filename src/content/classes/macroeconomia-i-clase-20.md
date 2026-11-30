---
title: "Clase 20: El Problema Intertemporal de las Firmas — Demanda Factorial, Inversión y Equilibrio Laboral"
course: "macroeconomia-i"
order: 20
classType: "clase"
unit: "Unidad 4: Modelo Intertemporal Real y Equilibrio General"
description: "Maximización intertemporal de beneficios de la firma competitiva, derivación de las demandas de trabajo Nd e inversión Id, equilibrio del mercado laboral con desempleo voluntario e involuntario y choques factoriales."
math: true
interactive: true
conceptos: ["Demanda de trabajo", "Demanda de inversión", "Desempleo involuntario", "Rigidez salarial"]
---

## Motivación y Puente Conceptual

Una vez determinada la oferta de trabajo de las familias `$(N^s)$` en la Clase 19, necesitamos conocer el otro lado de la moneda: ¿cuánto trabajo y cuánto capital demandan las firmas competitivas? A diferencia de un problema estático de un solo período, la firma representativa del modelo intertemporal real toma decisiones conectadas entre el presente `$(t = 1)$` y el futuro `$(t = 2)$`, porque la inversión realizada hoy `$(I_1)$` determina el stock de capital disponible mañana `$(K_2)$`.

En esta clase —siguiendo a Williamson (Cap. 11) y De Gregorio (Cap. 18)— resolveremos paso a paso la maximización intertemporal de beneficios de la firma, analizaremos el equilibrio en el mercado de trabajo (distinguiendo **desempleo voluntario** de **desempleo involuntario**) y mostraremos cómo los choques de PTF `$(z_1)$`, capital `$(K_1)$` y tasa de interés `$(r)$` alteran simultáneamente el empleo, el salario y el producto.

---

## 1. El Problema Intertemporal de la Firma Representativa

La firma competitiva produce en ambos períodos con tecnología Cobb-Douglas:

$$
Y_1 = z_1 K_1^\alpha N_1^{1-\alpha}, \qquad Y_2 = z_2 K_2^\alpha N_2^{1-\alpha}, \qquad \alpha \in (0, 1)
$$

El capital sigue la ley de acumulación `$K_2 = (1 - \delta) K_1 + I_1$`, de modo que `$I_1 = K_2 - (1-\delta)K_1$`. Como el período `$2$` es el horizonte final, la firma liquida el capital restante `$(1-\delta)K_2$` (es decir, `$I_2 = -(1-\delta)K_2$`). Así, los beneficios en cada período son:

$$
\begin{align*}
\Pi_1 &= Y_1 - w_1 N_1 - I_1 = z_1 K_1^\alpha N_1^{1-\alpha} - w_1 N_1 - \left[ K_2 - (1-\delta)K_1 \right] \\
\Pi_2 &= Y_2 - w_2 N_2 + (1-\delta)K_2 = z_2 K_2^\alpha N_2^{1-\alpha} - w_2 N_2 + (1-\delta)K_2
\end{align*}
$$

El objetivo de la firma es maximizar el **valor presente de la firma `$(V)$`** eligiendo `$\{N_1, N_2, K_2\}$`:

$$
\max_{\{N_1, N_2, K_2\}} V = \Pi_1 + \frac{\Pi_2}{1+r}
$$

---

## 2. Deducción de la Demanda de Trabajo `$(N_1^d, N_2^d)$`

Derivando `$V$` respecto a `$N_1$` (que aparece únicamente en `$\Pi_1$`):

$$
\frac{\partial V}{\partial N_1} = (1-\alpha) z_1 K_1^\alpha N_1^{-\alpha} - w_1 = 0 \implies PMgN_1 = w_1
$$

Despejamos `$N_1$` paso a paso:

$$
\begin{align*}
(1-\alpha) z_1 K_1^\alpha N_1^{-\alpha} &= w_1 \\
\frac{1}{N_1^\alpha} &= \frac{w_1}{(1-\alpha) z_1 K_1^\alpha} \\
\left( \frac{1}{N_1^\alpha} \right)^{\frac{1}{\alpha}} &= \left( \frac{w_1}{(1-\alpha) z_1 K_1^\alpha} \right)^{\frac{1}{\alpha}} \\
\frac{1}{N_1} &= \left( \frac{w_1}{(1-\alpha) z_1} \right)^{\frac{1}{\alpha}} \frac{1}{K_1}
\end{align*}
$$

Invirtiendo ambos lados obtenemos la **curva de demanda de trabajo en `$t = 1$`** (y análogamente en `$t = 2$`):

$$
N_1^d = \left( \frac{(1-\alpha) z_1}{w_1} \right)^{\frac{1}{\alpha}} K_1, \qquad N_2^d = \left( \frac{(1-\alpha) z_2}{w_2} \right)^{\frac{1}{\alpha}} K_2
$$

### Estática Comparativa de la Demanda Laboral

1. **Salario real `$(\frac{\partial N_1^d}{\partial w_1} < 0)$`:** La curva `$N_1^d$` tiene pendiente negativa por rendimientos marginales decrecientes del trabajo.
2. **Productividad total de los factores `$(\frac{\partial N_1^d}{\partial z_1} > 0)$`:** Un choque positivo de PTF eleva `$PMgN_1$` y desplaza `$N_1^d$` a la derecha. *(Nota de precisión: esto se cumple siempre que el cambio técnico sea neutral en el sentido de Hicks o aumentador de trabajo; un cambio técnico fuertemente ahorrador de trabajo podría tener efectos distintos).*
3. **Stock de capital `$(\frac{\partial N_1^d}{\partial K_1} > 0)$`:** Más capital por trabajador aumenta `$PMgN_1$` y desplaza `$N_1^d$` hacia la derecha.

---

## 3. Deducción de la Demanda Óptima de Inversión `$(I_1^d)$`

Derivando `$V$` respecto a `$K_2$` (que aparece en `$-I_1$` dentro de `$\Pi_1$` y en `$\Pi_2$`):

$$
\frac{\partial V}{\partial K_2} = -1 + \frac{\alpha z_2 K_2^{\alpha - 1} N_2^{1-\alpha} + (1-\delta)}{1 + r} = 0
$$

Multiplicando por `$(1 + r)$` y cancelando `$1$` a ambos lados:

$$
\begin{align*}
1 + r &= \alpha z_2 K_2^{\alpha - 1} N_2^{1-\alpha} + 1 - \delta \\
r + \delta &= \alpha z_2 K_2^{\alpha - 1} N_2^{1-\alpha} = PMgK_2
\end{align*}
$$

Despejando el stock de capital óptimo futuro `$K_2$` paso a paso:

$$
\begin{align*}
K_2^{\alpha - 1} &= \frac{r + \delta}{\alpha z_2 N_2^{1-\alpha}} \\
\left( K_2^{\alpha - 1} \right)^{\frac{1}{\alpha - 1}} &= \left( \frac{r + \delta}{\alpha z_2 N_2^{1-\alpha}} \right)^{\frac{1}{\alpha - 1}} = \left( \frac{\alpha z_2 N_2^{1-\alpha}}{r + \delta} \right)^{\frac{1}{1-\alpha}} \\
K_2 &= \left( \frac{\alpha z_2}{r + \delta} \right)^{\frac{1}{1-\alpha}} N_2
\end{align*}
$$

Como `$K_2 = (1-\delta)K_1 + I_1$`, despejamos la **demanda óptima de inversión `$I_1^d$`** (sin costos de ajuste):

$$
I_1^d = \left( \frac{\alpha z_2}{r + \delta} \right)^{\frac{1}{1-\alpha}} N_2 - (1 - \delta) K_1
$$

> **Conexión con la función de inversión con costos de ajuste:** Compare esta expresión con la vista en la Clase 13, `$I_t = \epsilon \left[ \left(\frac{\alpha A}{r+\delta}\right)^{\frac{1}{1-\alpha}} N - K_t \right]$`. Cuando no hay costos de ajuste (`$\epsilon = 1$` en el ajuste del capital deseado), la firma alcanza exactamente su `$K_2$` óptimo en un solo período, descontando únicamente el capital inicial que sobrevive a la depreciación `$(1-\delta)K_1$`.

---

## 4. Equilibrio en el Mercado de Trabajo y Rigideces Reales

En un mercado laboral competitivo, el equilibrio se alcanza donde `$N_1^d = N_1^s$`, determinando el **salario real de equilibrio `$(w^*)$`** y el **nivel de empleo de equilibrio `$(N^*)$`**.

- **Desempleo voluntario `$(h - N^*)$`**: En el equilibrio competitivo, quienes no trabajan `$(h - N^*)$` eligen voluntariamente el ocio porque valoran su hora libre por encima del salario real de mercado `$w^*$`.
- **Desempleo involuntario (rigidez real, De Gregorio Cap. 18):** Si por razones institucionales (como un salario mínimo vinculante) el salario real queda fijado en un nivel rígido `$\bar{w} > w^*$`:
  1. Las firmas solo contratan hasta donde `$N^d(\bar{w}) = \bar{N} < N^*$`.
  2. Los hogares desean ofrecer `$N^s(\bar{w}) > N^*$` horas a ese salario alto.
  3. La brecha **`$N^s(\bar{w}) - \bar{N}$`** constituye **desempleo involuntario** (personas dispuestas a trabajar al salario vigente que no consiguen empleo), mientras que `$h - N^s(\bar{w})$` sigue siendo desempleo voluntario.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/equilibrio-laboral-rigidez-light.svg" alt="Equilibrio del mercado laboral competitivo en (N*, w*) y brecha de desempleo involuntario cuando un salario mínimo rígido w̄ supera w*." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/equilibrio-laboral-rigidez-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio competitivo frente a rigidez salarial ($\bar{w} > w^*$), distinguiendo desempleo involuntario ($\bar{N}$ a $N^s(\bar{w})$) y voluntario ($N^s(\bar{w})$ a $h$).</figcaption>
</figure>

### Simulador Interactivo: Mercado de Trabajo y Rigideces

Explora cómo cambia el equilibrio laboral ante choques de productividad (`$z_1$`), capital (`$K_1$`), tasa de interés (`$r$`) o al introducir un salario mínimo rígido `$\bar{w} > w^*$`:

<eco-plot model="mercado-trabajo"></eco-plot>

---

## 5. Choques Factoriales Simultáneos en `$(N, w)$` y `$(N, Y)$`

Finalmente, conectamos el mercado laboral con la función de producción `$Y_1 = z_1 K_1^\alpha N_1^{1-\alpha}$` mediante dos gráficas apiladas verticalmente:

1. **Choques de demanda laboral `($\Delta z_1$ o $\Delta K_1$)`:** Un aumento en `$z_1$` o `$K_1$` desplaza `$N^d$` hacia la derecha en el panel superior y eleva la función de producción en el panel inferior. En el nuevo equilibrio suben simultáneamente el empleo `$(N^* \to N_1^*)$`, el salario real `$(w^*)$` y el producto `$(Y_1)$`. Si ocurre una caída `($\nabla z_1$ o $\nabla K_1$)`, ambas curvas se contraen y caen `$N, w$` e `$Y$`.
2. **Choques de oferta laboral por tasa de interés `$(\Delta r)$`:** Un alza de `$r$` desplaza `$N^s$` a la derecha sin mover `$N^d$` ni la función de producción: el salario real cae, el empleo aumenta y nos movemos a lo largo de la función de producción hacia un mayor producto. Este mecanismo es precisamente la base para trazar la curva de oferta agregada **`$Y^s$`** estudiada en la Clase 21.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/choques-factoriales-light.svg" alt="Panel superior (N, w) con desplazamientos de demanda y oferta laboral; panel inferior (N, Y) con la función de producción desplazándose ante choques de z1 y K1." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/choques-factoriales-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: transmisión simultánea de choques factoriales desde el mercado laboral $(N, w)$ hacia el producto agregado $(N, Y)$.</figcaption>
</figure>
