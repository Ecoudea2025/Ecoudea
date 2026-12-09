---
title: "Clase 19"
course: "estadistica-ii"
order: 23
classType: "clase"
description: "Análisis de Regresión Lineal Simple - Prueba de hipótesis - Intervalos de confianza Análisis de Regresión Lineal Múltiple - Prueba de hipótesis - Intervalos de confianza Revisión de supuestos del modelo - Linealidad - Normalidad - Homocedasticidad - Independencia - Multicolinealidad"
math: true
---

## Análisis de Regresión Lineal Simple

### Prueba de hipótesis

Note que `$\hat{\beta}_0$` y `$\hat{\beta}_1$` son combinaciones
lineales de `$y_i$`, que son normales e independientes, entonces por
propiedades de la distribución normal se obtiene que

$$
\begin{align*}\hat{\beta}_0 &\sim N\left(\beta_0, \left[\frac{1}{n} + \frac{\bar{X}^2}{S_{xx}}\right]\sigma^2\right)  \\  \hat{\beta}_1 &\sim N\left(\beta_1, \frac{\sigma^2}{S_{xx}}\right)\end{align*}
$$


en donde, dado que la varianza `$\sigma^2$` es desconocida, se reemplaza
por su estimador insesgado `$\sigma^2_e$`, y por tanto los estadísticos
asociados dejarán de seguir una distribución normal para seguir una
distribución t-student con `$n-2$` grados de libertad.

Entonces, para realizar el contraste de hipótesis `$\beta_0$` y
`$\beta_1$` de la forma

$$
\begin{align*}H_0: \beta_0 = \beta_{00} \quad & \quad H_0: \beta_1 = \beta_{10}\\  H_1: \beta_0 \neq \beta_{00} \quad & \quad H_1: \beta_1 \neq \beta_{10}\\\end{align*}
$$


se tendrá que los estadísticos de prueba serían de la forma

$$
\begin{align*}t_{\hat{\beta}_{0}}= \frac{\hat{\beta}_0 - \beta_{00}}{\sqrt{\left[\frac{1}{n} + \frac{\bar{X}^2}{S_{xx}}\right]\sigma^2_e}} \quad & \quad t_{\hat{\beta}_{1}}= \frac{\hat{\beta}_1 - \beta_{10}}{\sqrt{\frac{\sigma^2_e}{S_{xx}}}}\end{align*}
$$


y para tomar la decisión si se rechaza o no la hipótesis se emplea la
región crítica la cual está dada por

$$
\begin{align*}RC:\{t|t < -t_{\frac{\alpha}{2}, n-2} \quad ó \quad t > t_{\frac{\alpha}{2}, n-2}\}\end{align*}
$$

en donde si `$t_{\hat{\beta}_{i}} \in RC$` para `$i=0,1$`, se rechaza
`$H_0$`. Mientras que el P-valor está dado por

$$
\begin{align*}\text{P-valor}= 2\mathbb{P}(t_{n-2}\geq |t_{\hat{\beta}_i}|) \quad \text{ para } i = 0,1\end{align*}
$$


en donde si P-valor es menor al nivel de significancia `$\alpha$`,
entonces se rechaza `$H_0$`.

**Nota**

- Usualmente se quiere probar si `$\beta_{0}=0$` y `$\beta_{1}=0$`, ya
  que se quiere probar la significancia de los parámetros.
- Observe que rechazar `$H_0:\beta_{1}=0$`, en la prueba de
  significancia, permite afirmar que la relación entre las variables
  `$Y$` y `$X$` se pueden aproximar mediante una linea recta.
- Si no se rechaza `$H_0:\beta_{1}=0$`, significa que independiente del
  valor de `$X$`, el valor de `$Y$` será el mismo, y por tanto, no habrá
  una relación lineal entre `$Y$` y `$X$`.
- Estas pruebas son las que reporta la función <tt>summary()</tt> de
  <tt>R</tt> en las columnas <tt>t value</tt> y <tt>Pr(&gt;|t|)</tt>
  para cada uno de los coeficientes del modelo ajustado mediante la
  función <tt>lm()</tt>.

### Intervalo de confianza

El intervalo de confianza para `$\beta_0$` está dado por

$$
\begin{align*}\hat{\beta}_0 - t_{\frac{\alpha}{2}, n-2} \sqrt{\left(\frac{1}{n}+\frac{\bar{X}^2}{S_{xx}}\right)\sigma^2_{e}} < \beta_0 < \hat{\beta}_0 + t_{\frac{\alpha}{2}, n-2} \sqrt{\left(\frac{1}{n}+\frac{\bar{X}^2}{S_{xx}}\right)\sigma^2_{e}}\end{align*}
$$


para el caso de `$\beta_1$`, el intervalo de confianza está dado por

$$
\begin{align*}\hat{\beta}_1 - t_{\frac{\alpha}{2}, n-2} \sqrt{\frac{\sigma^2_{e}}{S_{xx}}} < \beta_1 < \hat{\beta}_1 + t_{\frac{\alpha}{2}, n-2} \sqrt{\frac{\sigma^2_{e}}{S_{xx}}}\end{align*}
$$


**Nota**

- Si el Intervalo de Confianza de `$\beta_1$` no contiene el cero, se
  puede afirmar que la variable `$Y$` está relacionada linealmente con
  la variable independiente `$X$`. En caso contrario, no existe relación
  lineal entre `$X$` y `$Y$`, es decir, la variable `$X$` no es adecuada
  para predecir el comportamiento de `$Y$`.
- En <tt>R</tt>, los intervalos de confianza del $(1-\alpha)\times 100\%$ para todos los coeficientes
  del modelo pueden obtenerse mediante la función <tt>confint(modelo,
  level = 1 - alpha)</tt> (por ejemplo, <tt>level = 0.95</tt>).

<button id="Show1" class="btn btn-secondary">
Mostrar Ejercicio
</button>
<button id="Hide1" class="btn btn-info">
Ocultar Ejercicio
</button>
<main id="botoncito1">
<h3 data-toc-skip>
Ejercicio
</h3>
<p>
Retome los resultados obtenidos en el <strong>Caso 1 de la Clase 17</strong> (espacio asignado $X$ en estanterías y ventas semanales $Y$, con $n=15$), donde se encontró que:

$$
\begin{align*}
  \bar{X} = 5, \qquad S_{xx} = 40, \qquad \hat{\beta}_0 = 443.6833, \qquad \hat{\beta}_1 = 12.25, \qquad \hat{\sigma}^2_e = 159.2641
\end{align*}
$$

Con un nivel de significancia $\alpha = 0.05$:
<ol>
<li>Pruebe si el espacio asignado $X$ tiene una relación lineal significativa con las ventas semanales $Y$ ($H_0: \beta_1 = 0$ vs. $H_1: \beta_1 \neq 0$) usando región crítica y P-valor.</li>
<li>Calcule los intervalos de confianza del $95\%$ para $\beta_0$ y $\beta_1$, e interprételos.</li>
</ol>
</p>
<h3 data-toc-skip>
Solución
</h3>
<p>

<strong>1. Prueba de hipótesis para $\beta_1$:</strong><br>
Se plantea el juego de hipótesis para evaluar la significancia de la pendiente:

$$
\begin{align*}
  H_0 &: \beta_1 = 0 \\
  H_1 &: \beta_1 \neq 0
\end{align*}
$$

El error estándar y el estadístico de prueba para $\hat{\beta}_1$ están dados por:

$$
\begin{align*}
  t_{\hat{\beta}_1} = \frac{\hat{\beta}_1 - 0}{\sqrt{\frac{\hat{\sigma}^2_e}{S_{xx}}}} = \frac{12.25}{\sqrt{\frac{159.2641}{40}}} = \frac{12.25}{1.9954} = 6.1391 \sim t_{13}
\end{align*}
$$

Con $\alpha = 0.05$ y $n - 2 = 13$ grados de libertad, el valor crítico bilateral es $t_{0.025, 13} = 2.1604$, por lo que la región crítica está dada por:

$$
\begin{align*}
  RC: \{t \mid t < -2.1604 \quad \text{o} \quad t > 2.1604\}
\end{align*}
$$

Dado que $t_{\hat{\beta}_1} = 6.1391 \in RC$ (y el $\text{P-valor} = 2\mathbb{P}(t_{13} \geq 6.1391) = 3.56 \times 10^{-5} < 0.05$), se rechaza $H_0$. Por tanto, existe evidencia estadística suficiente para afirmar que el espacio asignado en estanterías aporta significativamente a explicar las ventas semanales.<br><br>

<strong>2. Intervalos de confianza del $95\%$ para $\beta_0$ y $\beta_1$:</strong><br>
Para $\beta_0$, se calcula primero su error estándar:

$$
\begin{align*}
  \sqrt{\hat{\sigma}^2_e\left(\frac{1}{n} + \frac{\bar{X}^2}{S_{xx}}\right)} = \sqrt{159.2641\left(\frac{1}{15} + \frac{5^2}{40}\right)} = 10.4956
\end{align*}
$$

y luego se construye el intervalo del $95\%$:

$$
\begin{align*}
  443.6833 \pm 2.1604(10.4956) \quad \Longrightarrow \quad 421.0090 < \beta_0 < 466.3577
\end{align*}
$$

Para $\beta_1$, el intervalo de confianza del $95\%$ está dado por:

$$
\begin{align*}
  12.25 \pm 2.1604(1.9954) \quad \Longrightarrow \quad 7.9392 < \beta_1 < 16.5608
\end{align*}
$$

Como el intervalo de confianza para $\beta_1$ no contiene al cero, se confirma con un $95\%$ de confianza que existe una relación lineal positiva y significativa entre el espacio asignado y las ventas semanales.<br><br>

<strong>Verificación en <code>R</code>:</strong>

<pre><code class="language-r">summary(modelo)         # Reporta t value = 6.139 y Pr(&gt;|t|) = 3.56e-05 para espacio
confint(modelo, level = 0.95)
#                  2.5 %    97.5 %
# (Intercept) 421.008983 466.35768
# espacio       7.939214  16.56079
</code></pre>
</p>
</main>

## Análisis de Regresión Lineal Múltiple

### Prueba de hipótesis

Para el caso del modelo de regresión lineal múltiple estudiado en la
<a href="https://jiperezga.github.io/EstadisticaII/EstIIClase18.html" target="\_blank">Clase
18</a>, se presentan a continuación las **pruebas de significancia
individual**, las cuales evalúan el aporte de cada una de las variables
explicativas por separado. Adicional a estas pruebas, existe la prueba
de significancia global de la regresión, la cual evalúa el aporte
conjunto de todas las variables explicativas del modelo mediante el
análisis de varianza, y la cual será estudiada en la siguiente clase.

#### Prueba de significancia individual

Recordando de la
<a href="https://jiperezga.github.io/EstadisticaII/EstIIClase18.html" target="\_blank">Clase
18</a> que si
`$\boldsymbol{\varepsilon} \sim N_n(\mathbf{0},\sigma^2\mathbf{I}_n)$`,
entonces
`$\hat{\boldsymbol{\beta}} \sim N_{k+1}(\boldsymbol{\beta}, \sigma^2(\mathbf{X}^\top\mathbf{X})^{-1})$`,
se tendrá que cada coeficiente estimado de forma individual se
distribuye

$$
\begin{align*}\hat{\beta}_j \sim N\left(\beta_j, \sigma^2 C_{jj}\right) \quad \text{ para } j = 0,1,\ldots,k\end{align*}
$$


donde `$C_{jj}$` es el j-ésimo elemento de la diagonal de la matriz
`$(\mathbf{X}^\top\mathbf{X})^{-1}$`. Nuevamente, dado que la varianza
`$\sigma^2$` es desconocida, se reemplaza por su estimador insesgado
`$\hat{\sigma}^2_e = \frac{SCE}{n-k-1}$`, y los estadísticos asociados
seguirán una distribución t-student, ahora con `$n-k-1$` grados de
libertad.

Entonces, para realizar el contraste de hipótesis sobre el coeficiente
`$\beta_j$` de la forma

$$
\begin{align*}H_0&: \beta_j = \beta_{j0}\\  H_1&: \beta_j \neq \beta_{j0}\end{align*}
$$


se tendrá que el estadístico de prueba será de la forma

$$
\begin{align*}t_{\hat{\beta}_{j}}= \frac{\hat{\beta}_j - \beta_{j0}}{\sqrt{\hat{\sigma}^2_e C_{jj}}}\end{align*}
$$


y para tomar la decisión si se rechaza o no la hipótesis se emplea la
región crítica la cual está dada por

$$
\begin{align*}RC:\{t|t < -t_{\frac{\alpha}{2}, n-k-1} \quad ó \quad t > t_{\frac{\alpha}{2}, n-k-1}\}\end{align*}
$$


en donde si `$t_{\hat{\beta}_{j}} \in RC$`, se rechaza `$H_0$`. Mientras
que el P-valor está dado por

$$
\begin{align*}\text{P-valor}= 2\mathbb{P}(t_{n-k-1}\geq |t_{\hat{\beta}_j}|)\end{align*}
$$


en donde si P-valor es menor al nivel de significancia `$\alpha$`,
entonces se rechaza `$H_0$`.

**Nota**

- Usualmente se quiere probar si `$\beta_{j}=0$`, es decir, la
  significancia individual del parámetro. Rechazar `$H_0:\beta_{j}=0$`
  permite afirmar que la variable `$X_j$` aporta significativamente a la
  explicación de `$Y$`, **dado que las demás variables ya se encuentran
  incluidas en el modelo**.
- Lo anterior implica que la prueba de significancia individual es una
  **prueba de aporte marginal o parcial**, ya que evalúa la contribución
  de `$X_j$` en presencia de las demás variables explicativas. Por
  tanto, si no se rechaza `$H_0:\beta_{j}=0$`, no significa
  necesariamente que `$X_j$` no esté relacionada con `$Y$`, sino que
  dicha variable no aporta información adicional una vez las demás
  variables se encuentran en el modelo.
- Estas pruebas son las que reporta la función <tt>summary()</tt> de
  <tt>R</tt> en las columnas <tt>t value</tt> y <tt>Pr(&gt;|t|)</tt>
  para cada uno de los coeficientes del modelo ajustado mediante la
  función <tt>lm()</tt>.

### Intervalos de confianza

De forma análoga al caso de la regresión lineal simple, y empleando la
distribución t-student con `$n-k-1$` grados de libertad, el intervalo de
confianza del `$(1-\alpha)100\%$` para el coeficiente `$\beta_j$` está
dado por

$$
\begin{align*}\hat{\beta}_j - t_{\frac{\alpha}{2}, n-k-1} \sqrt{\hat{\sigma}^2_{e} C_{jj}} < \beta_j < \hat{\beta}_j + t_{\frac{\alpha}{2}, n-k-1} \sqrt{\hat{\sigma}^2_{e} C_{jj}} \quad \text{ para } j = 0,1,\ldots,k\end{align*}
$$


donde `$C_{jj}$` es el j-ésimo elemento de la diagonal de la matriz
`$(\mathbf{X}^\top\mathbf{X})^{-1}$`.

**Nota**

- Si el intervalo de confianza de `$\beta_j$` no contiene el cero, se
  puede afirmar que la variable `$X_j$` aporta significativamente a la
  explicación de `$Y$`, dado que las demás variables se encuentran en el
  modelo. En caso contrario, la variable `$X_j$` no aporta información
  adicional en presencia de las demás variables explicativas.
- En <tt>R</tt>, los intervalos de confianza para todos los coeficientes
  del modelo pueden obtenerse mediante la función <tt>confint(modelo,
  level = 0.95)</tt>.

## Revisión de supuestos del modelo

Existe una serie de supuestos que deben ser corroborados para asegurar
que el modelo de regresión lineal esté correctamente desarrollado. Es de
anotar que estos supuestos aplican **tanto para el modelo de regresión
lineal simple como para el modelo de regresión lineal múltiple**, y su
verificación se realiza de la misma forma en ambos casos, ya que ésta se
efectúa sobre los residuales del modelo ajustado.

<figure class="eco-figure">
  <img src="/assets/figures/estadistica/supuestos-residuales-light.svg" alt="Tres gráficos de residuales contra valores ajustados comparando modelo válido, no linealidad parabólica y heterocedasticidad en abanico." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/estadistica/supuestos-residuales-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: diagnóstico visual de residuales ($e_i$ vs. $\hat{y}_i$): (A) dispersión aleatoria constante en un modelo válido, (B) patrón sistemático por falta de linealidad y (C) abanico creciente por heterocedasticidad.</figcaption>
</figure>

Entre los supuestos a
verificar tenemos:

### Linealidad

Uno de los primeros supuestos que se debe probar es que haya una
relación lineal entre la variable dependiente y las independientes, y
para ello se debe examinar la relación entre los términos de error
(residuales) y los valores ajustados, en donde:

<ol>
<li>
Se verifica que la media de los residuales tenga media 0, y se
distribuya de forma aleatoria a lo largo de la línea horizontal.
</li>
<li>
No debe exhibirse en el diagrama de dispersión una tendencia clara o
forma sistemática.
</li>
<li>
La dispersión de los residuos debe ser aproximadamente constante a lo
largo de los valores ajustados.
</li>
</ol>

Para probar en <tt>R</tt> el supuesto de linealidad, es posible
calcularle la relación entre los residuales y los valores ajustados
mediante la función <tt>plot(modelo,1)</tt>.

Una forma alternativa sería generando el gráfico entre la variable
dependiente e independiente con la función <tt>plot(x,y)</tt> (útil
únicamente en el caso de la regresión lineal simple), o usando la prueba
RESET de Ramsey que permite validar si un modelo lineal tiene la forma
funcional correcta o si se han omitido términos no lineales o
interacciones entre las variables.

El juego de hipótesis de la prueba RESET de Ramsey está dada por


$$
\begin{align*}&H_0: \text{El modelo lineal está bien especificado}\\  &H_1: \text{El modelo lineal está mal especificado}\end{align*}
$$


Esta prueba puede realizarse en <tt>R</tt> mediante la función
<tt>resettest(modelo)</tt> de la librería <tt>lmtest</tt>.

### Normalidad

El segundo supuesto que se debe considerar es que los términos de error
(residuales) de la regresión se distribuyan normalmente, debido a que si
éstos se distribuyen normalmente, se tendrá que la variable respuesta
`$Y$` también se distribuya normalmente, habilitando que las ecuaciones
del cálculo de los estimadores sean correctas.

Para probar la normalidad del los residuales es cuestión de usar alguna
de las pruebas de normalidad vistas en pruebas de bondad de ajuste,
tales como la Shapiro-Wilk, Anderson Darling, Cramer-Von Mises
(<a href="https://jiperezga.github.io/EstadisticaII/EstIIClase16.html#prueba-de-bondad-de-ajuste" target="\_blank">Ver
Clase 16</a>), donde el juego de hipótesis a probar está dada por


$$
\begin{align*}&H_0: \text{Los errores de estimación de la regresión se distribuyen normalmente}\\  &H_1: \text{Los errores de estimación de la regresión NO se distribuyen normalmente}\end{align*}
$$


Una alternativa, es hacer una validación de forma gráfica mediante la
construcción de un QQ-Plot que puede generarse con la función
<tt>plot(modelo, 2)</tt>.

### Homocedasticidad

El tercer supuesto busca probar que la variabilidad de los residuales
estudentizados sea constante a lo largo de las observaciones, es decir,
que no vaya aumentando (disminuyendo) a medida que aumentan (disminuyen)
los valores ajustados.

Para probar este supuesto, es posible plantearse un gráfico de diagrama
de dispersión de los residuos estudentizados frente a los valores
ajustados usando la función <tt>plot(modelo, 3)</tt>.

Otra alternativa es mediante el uso de la prueba Breusch-Pagan, la cual
busca probar la hipótesis de que los términos de error son
homocedásticos, contra la alternativa, de que los términos de error son
heterocedásticos.

El juego de hipótesis de la prueba Breusch-Pagan está dada por


$$
\begin{align*}&H_0: \text{La varianza de los errores es constante para todas las observaciones (Existe homocedasticidad)}\\  &H_1: \text{La varianza de los errores no es constante y depende de una o más variables independientes (Existe heterocedasticidad)}\end{align*}
$$


Esta prueba puede realizarse en <tt>R</tt> con la función
<tt>bptest(modelo)</tt> de la librería <tt>lmtest</tt>.

### Independencia

El cuarto supuesto del modelo de regresión lineal lo que busca es
verificar si los residuales están incorrelacionados, y por tanto, se
tendrá que la covarianza de los términos de error será igual a `$0$`.

Para probar este supuesto, es posible plantear una gráfica entre los
residuos contra el orden de las observaciones, para verificar que si los
residuos están distribuidos de manera aleatoria sin mostrar ningún
patrón o tendencia sistemática a lo largo del orden de las
observaciones, lo cual indicaría que el supuesto de independencia se
cumple. Lo anterior puede realizarse en <tt>R</tt> mediante la función
<tt>plot(residuals(modelo), type = ‘o’)</tt>.

Alternativamente, se suele utilizar la prueba Durbin-Watson, la cual
verifica la hipótesis de que hay independencia para los términos de
error contra la alternativa de que hay dependencia.

El juego de hipótesis de la prueba Durbin-Watson está dada por


$$
\begin{align*}&H_0: \text{Los errores de estimación de la regresión son independientes}\\  &H_1: \text{Los errores de estimación de la regresión NO son independientes}\end{align*}
$$


Para realizar esta prueba en <tt>R</tt> se puede utilizar la prueba
Durbin-Watson con la función <tt>dwtest(modelo)</tt> de la librería
<tt>lmtest</tt>.

### Multicolinealidad

Finalmente, para el caso **exclusivo del modelo de regresión lineal
múltiple**, se debe verificar adicionalmente que no exista una relación
lineal fuerte entre las variables explicativas del modelo, fenómeno
conocido como **multicolinealidad**.

La presencia de multicolinealidad, aunque no afecta el insesgamiento de
los estimadores, infla las varianzas
`$Var(\hat{\beta}_j)=\sigma^2 C_{jj}$` de los coeficientes estimados,
generando estimaciones inestables, intervalos de confianza muy amplios y
pruebas de significancia individual poco confiables.

Para detectar la multicolinealidad se emplea el **factor de inflación de
la varianza** (VIF por sus siglas en inglés), el cual se calcula para
cada variable explicativa como

$$
\begin{align*}VIF_j = \frac{1}{1-R^2_j} \quad \text{ para } j = 1,2,\ldots,k\end{align*}
$$


donde `$R^2_j$` es el coeficiente de determinación obtenido al ajustar
una regresión de la variable `$X_j$` en función de las demás variables
explicativas del modelo.

**Umbrales de Decisión**

- `$VIF = 1$`: Ausencia total de colinealidad. Las variables
  independientes no están correlacionadas en absoluto. Es el escenario
  ideal.
- `$1 < VIF < 5$`: Multicolinealidad baja/moderada. Es el rango normal y
  aceptable. No afecta la confiabilidad de los resultados de tu
  regresión.
- `$VIF ≥ 5$`: Multicolinealidad preocupante. Sugiere que los errores
  estándar están empezando a inflarse y los coeficientes se vuelven
  inestables.
- `$VIF ≥ 10$`: Multicolinealidad grave. Indica que la colinealidad está
  sesgando severamente el modelo, inflando los errores estándar y
  ocultando variables que podrían ser significativas.

Para calcular el VIF de cada una de las variables explicativas del
modelo en <tt>R</tt>, se emplea la función <tt>vif(modelo)</tt> de la
librería <tt>car</tt>.

<button id="Show2" class="btn btn-secondary">
Mostrar Ejercicio
</button>
<button id="Hide2" class="btn btn-info">
Ocultar Ejercicio
</button>
<main id="botoncito2">
<h3 data-toc-skip>
Ejercicio
</h3>
<p>
Retome el modelo de regresión lineal múltiple ajustado en el <strong>Ejercicio de la Clase 18</strong> ($n=8$, $k=2$, donaciones $Y$ en función del gasto en publicidad $X_1$ y número de eventos $X_2$), donde se obtuvo:

$$
\begin{align*}
  \hat{\boldsymbol{\beta}} = \begin{bmatrix} 7.5095 \\ 2.9924 \\ 4.3130 \end{bmatrix}, \qquad
  \hat{\sigma}^2_e = 0.1198, \qquad
  (\mathbf{X}^\top\mathbf{X})^{-1} = \begin{bmatrix}
    0.869275 & -0.095420 & -0.087786 \\
    -0.095420 & 0.076336 & -0.129771 \\
    -0.087786 & -0.129771 & 0.320611
  \end{bmatrix}
\end{align*}
$$

Con un nivel de significancia $\alpha = 0.05$:
<ol>
<li>Realice las pruebas de significancia individual $H_0: \beta_j = 0$ vs. $H_1: \beta_j \neq 0$ para $j=0,1,2$ y calcule los intervalos de confianza del $95\%$ para $\beta_1$ y $\beta_2$.</li>
<li>Evalúe la multicolinealidad mediante el $VIF$ e indique cómo verificar los cinco supuestos del modelo en <code>R</code>.</li>
</ol>
</p>
<h3 data-toc-skip>
Solución
</h3>
<p>

<strong>1. Pruebas de significancia individual e intervalos de confianza:</strong><br>
De la diagonal de $(\mathbf{X}^\top\mathbf{X})^{-1}$ se extraen los valores $C_{00} = 0.869275$, $C_{11} = 0.076336$ y $C_{22} = 0.320611$. Con $n - k - 1 = 8 - 2 - 1 = 5$ grados de libertad y $\alpha = 0.05$, el valor crítico bilateral es $t_{0.025, 5} = 2.5706$, por lo que la región crítica es:

$$
\begin{align*}
  RC: \{t \mid t < -2.5706 \quad \text{o} \quad t > 2.5706\}
\end{align*}
$$

Calculando los estadísticos de prueba $t_{\hat{\beta}_j} = \frac{\hat{\beta}_j - 0}{\sqrt{\hat{\sigma}^2_e C_{jj}}}$ para cada parámetro:

$$
\begin{align*}
  t_{\hat{\beta}_0} &= \frac{7.5095}{\sqrt{0.1198(0.869275)}} = \frac{7.5095}{0.3228} = 23.2659 \\
  t_{\hat{\beta}_1} &= \frac{2.9924}{\sqrt{0.1198(0.076336)}} = \frac{2.9924}{0.0956} = 31.2850 \\
  t_{\hat{\beta}_2} &= \frac{4.3130}{\sqrt{0.1198(0.320611)}} = \frac{4.3130}{0.1960} = 22.0026
\end{align*}
$$

Como todos los estadísticos de prueba caen dentro de la región crítica ($|t_{\hat{\beta}_j}| > 2.5706$), se rechaza $H_0$ en los tres casos. Por tanto, tanto el gasto en publicidad ($X_1$) como el número de eventos ($X_2$) aportan significativamente a explicar las donaciones ($Y$) en presencia de la otra variable.<br><br>

Los intervalos de confianza del $95\%$ para $\beta_1$ y $\beta_2$ están dados por:

$$
\begin{align*}
  \beta_1 &: \; 2.9924 \pm 2.5706(0.0956) \quad \Longrightarrow \quad 2.7465 < \beta_1 < 3.2382 \\
  \beta_2 &: \; 4.3130 \pm 2.5706(0.1960) \quad \Longrightarrow \quad 3.8091 < \beta_2 < 4.8169
\end{align*}
$$

Ninguno de los intervalos contiene al cero, lo cual es coherente con las pruebas de hipótesis individuales.<br><br>

<strong>2. Multicolinealidad ($VIF$) y verificación de supuestos en <code>R</code>:</strong><br>
Dado que hay $k=2$ variables explicativas, la correlación lineal entre $X_1$ y $X_2$ es $r_{12} = 0.8295$, por lo que $R^2_1 = R^2_2 = r_{12}^2 = 0.6881$. Así, el factor de inflación de la varianza para ambas variables es:

$$
\begin{align*}
  VIF_1 = VIF_2 = \frac{1}{1 - 0.6881} = 3.2061
\end{align*}
$$

Como $1 < VIF < 5$, se concluye que existe una multicolinealidad baja/moderada, dentro del rango aceptable, por lo que no compromete la estabilidad ni la confiabilidad de los coeficientes estimados.<br><br>

Para verificar los cinco supuestos completos en <code>R</code> se ejecutan las siguientes pruebas:

<pre><code class="language-r">library(lmtest)
library(car)

modelo &lt;- lm(y ~ x1 + x2)
summary(modelo)                # Significancia individual (t value y Pr(&gt;|t|))
confint(modelo, level = 0.95)  # Intervalos de confianza del 95%

resettest(modelo)              # 1. Linealidad (RESET de Ramsey)
shapiro.test(residuals(modelo))# 2. Normalidad de los residuales
bptest(modelo)                 # 3. Homocedasticidad (Breusch-Pagan)
dwtest(modelo)                 # 4. Independencia (Durbin-Watson)
vif(modelo)                    # 5. Multicolinealidad (VIF)
</code></pre>

Si en las pruebas de linealidad, normalidad, homocedasticidad e independencia se obtienen P-valores mayores al nivel de significancia $\alpha = 0.05$, no se rechazan las hipótesis nulas respectivas y se concluye que el modelo cumple con todos los supuestos clásicos de regresión.
</p>
</main>