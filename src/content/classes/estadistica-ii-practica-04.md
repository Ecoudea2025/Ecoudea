---
title: "Práctica 04"
course: "estadistica-ii"
order: 25
classType: "practica"
description: "Práctica de Regresión Lineal Simple y Múltiple: estimación MCO, pruebas de hipótesis, intervalos de confianza, tabla ANOVA, R² ajustado, predicción y verificación de supuestos en R con CSV largo."
math: true
---

## Mapa de conocimiento

Esta práctica integra todo el bloque de **Análisis de Regresión**. Si necesitas repasar algún concepto puntual mientras resuelves los ejercicios, haz clic en los enlaces de *Recorderis*:

- **Estimación en Regresión Lineal Simple (RLS):** fórmulas de MCO, máxima verosimilitud y cálculo de $\hat{\beta}_0, \hat{\beta}_1, \hat{\sigma}^2_e$ en [Clase 17](/cursos/estadistica-ii/estadistica-ii-clase-17 "Estimación MCO y MV en regresión lineal simple").
- **Regresión Lineal Múltiple (RLM) y matrices:** matriz de diseño $\mathbf{X}$, $(\mathbf{X}^\top\mathbf{X})^{-1}$ e interpretación *ceteris paribus* en [Clase 18](/cursos/estadistica-ii/estadistica-ii-clase-18 "Notación matricial y regresión lineal múltiple").
- **Inferencia y los 5 supuestos:** pruebas $t$, intervalos de confianza, RESET de Ramsey, Shapiro-Wilk, Breusch-Pagan, Durbin-Watson y VIF en [Clase 19](/cursos/estadistica-ii/estadistica-ii-clase-19 "Pruebas de hipótesis, intervalos de confianza y 5 supuestos") (y pruebas de normalidad en [Clase 16](/cursos/estadistica-ii/estadistica-ii-clase-16 "Pruebas de bondad de ajuste normal: Shapiro-Wilk y Anderson-Darling")).
- **ANOVA, $R^2_{adj}$ y predicción:** descomposición $SCT = SCR + SCE$, prueba $F$ global, bandas de confianza e intervalos de predicción en [Clase 20](/cursos/estadistica-ii/estadistica-ii-clase-20 "Tabla ANOVA, R² ajustado e intervalos de predicción").

---

## Explorador Dinámico: Regresión Lineal, Bandas IC/IP y Residuales

Antes de pasar a los cálculos, interactúa con los controles para observar cómo cambian en tiempo real la recta ajustada por MCO, la diferencia entre el **intervalo de confianza de la respuesta media** (banda continua) y el **intervalo de predicción** (banda punteada), los **residuales** $e_i$ y el coeficiente de determinación $R^2$.

<eco-lab model="regresion-lineal" layout="3"></eco-lab>

---

## Parte I: Ejercicios estilo parcial

1. **Estimación e inferencia en Regresión Lineal Simple:** En un estudio sobre rendimiento de flota de transporte urbano se registraron durante $n = 20$ días la velocidad promedio de circulación ($X$, en km/h) y el consumo de combustible ($Y$, en litros/100 km), obteniendo las siguientes sumatorias:

   $$
   \begin{align*}
     \sum_{i=1}^{20} x_i = 600, \qquad \sum_{i=1}^{20} y_i = 340, \qquad \sum_{i=1}^{20} x_i^2 = 18800, \qquad \sum_{i=1}^{20} y_i^2 = 6060, \qquad \sum_{i=1}^{20} x_i y_i = 9800
   \end{align*}
   $$

   Con base en esta información y usando un nivel de confianza del $94\%$ ($\alpha = 0.06$, $t_{0.03, 18} = 2.0042$):
   <ol type="a">
   <li>Calcule los estimadores de mínimos cuadrados $\hat{\beta}_1$, $\hat{\beta}_0$ y el estimador insesgado $\hat{\sigma}^2_e$.</li>
   <li>Pruebe si la velocidad promedio tiene una relación lineal significativa con el consumo ($H_0: \beta_1 = 0$ vs. $H_1: \beta_1 \neq 0$).</li>
   <li>Construya el intervalo de confianza del $94\%$ para $\beta_1$ y prediga puntualmente el consumo cuando $x_0 = 32$ km/h.</li>
   </ol>

<button id="Show1" class="btn btn-secondary">
Mostrar Solución
</button>
<button id="Hide1" class="btn btn-info">
Ocultar Solución
</button>
<main id="botoncito1">
<h3 data-toc-skip>
Solución Ejercicio 1
</h3>
<p>

<strong>a) Estimadores de mínimos cuadrados:</strong><br>
Calculamos las medias muestrales y las sumas de cuadrados ($n=20$):

$$
\begin{align*}
  \bar{X} &= \frac{600}{20} = 30, \qquad \bar{Y} = \frac{340}{20} = 17 \\
  S_{xx} &= \sum x_i^2 - n\bar{X}^2 = 18800 - 20(30)^2 = 800 \\
  S_{xy} &= \sum x_i y_i - n\bar{X}\bar{Y} = 9800 - 20(30)(17) = -400 \\
  S_{yy} &= \sum y_i^2 - n\bar{Y}^2 = 6060 - 20(17)^2 = 280
\end{align*}
$$

Luego:

$$
\begin{align*}
  \hat{\beta}_1 &= \frac{S_{xy}}{S_{xx}} = \frac{-400}{800} = -0.50 \\
  \hat{\beta}_0 &= \bar{Y} - \hat{\beta}_1 \bar{X} = 17 - (-0.50)(30) = 32.00 \\
  SCE &= S_{yy} - \hat{\beta}_1 S_{xy} = 280 - (-0.50)(-400) = 80 \\
  \hat{\sigma}^2_e &= \frac{SCE}{n-2} = \frac{80}{18} = 4.4444
\end{align*}
$$

<strong>b) Prueba de hipótesis para $\beta_1$:</strong><br>
El estadístico de prueba es:

$$
\begin{align*}
  t_{\hat{\beta}_1} = \frac{\hat{\beta}_1 - 0}{\sqrt{\frac{\hat{\sigma}^2_e}{S_{xx}}}} = \frac{-0.50}{\sqrt{\frac{4.4444}{800}}} = \frac{-0.50}{0.07454} = -6.7082
\end{align*}
$$

La región crítica al $6\%$ de significancia es $RC: \{t \mid t < -2.0042 \text{ o } t > 2.0042\}$. Como $-6.7082 \in RC$, se rechaza $H_0$: la velocidad promedio explica significativamente el consumo.<br><br>

<strong>c) Intervalo de confianza del $94\%$ y predicción:</strong>

$$
\begin{align*}
  -0.50 \pm 2.0042(0.07454) \quad \Longrightarrow \quad -0.6494 < \beta_1 < -0.3506
\end{align*}
$$

Para $x_0 = 32$ km/h, la predicción puntual es $\hat{y}(32) = 32.00 - 0.50(32) = 16.0$ litros/100 km.
</p>
</main>

2. **Reconstrucción de Tabla ANOVA y salida de `R`:** Al ajustar un modelo de regresión lineal múltiple con $n = 28$ observaciones y $k = 3$ variables explicativas, se obtuvo la siguiente tabla ANOVA incompleta:

   <table class="table table-striped" style="width: auto !important; margin-left: auto; margin-right: auto;">
   <thead>
   <tr><th>Fuente</th><th>g.l.</th><th>Suma de cuadrados</th><th>Cuadrado medio</th><th>Estadístico $F$</th></tr>
   </thead>
   <tbody>
   <tr><td>Regresión</td><td>[ ___ (g.l.) ]</td><td>540.0</td><td>[ ___ (CMR) ]</td><td>[ ___ (Fc) ]</td></tr>
   <tr><td>Error</td><td>[ ___ (g.l.) ]</td><td>[ ___ (SCE) ]</td><td>15.0</td><td></td></tr>
   <tr><td>Total</td><td>[ ___ (g.l.) ]</td><td>[ ___ (SCT) ]</td><td></td><td></td></tr>
   </tbody>
   </table>

   Complete la tabla ANOVA, calcule $R^2$ y $R^2_{adj}$, y determine si el modelo es globalmente significativo con $\alpha = 0.05$ ($F_{0.05, 3, 24} = 3.0088$).

<button id="Show2" class="btn btn-secondary">
Mostrar Solución
</button>
<button id="Hide2" class="btn btn-info">
Ocultar Solución
</button>
<main id="botoncito2">
<h3 data-toc-skip>
Solución Ejercicio 2
</h3>
<p>

Con $n = 28$ y $k = 3$:
<ul>
<li>Grados de libertad de la Regresión: $k = 3$.</li>
<li>Grados de libertad del Error: $n - k - 1 = 28 - 3 - 1 = 24$.</li>
<li>Grados de libertad Totales: $n - 1 = 27$.</li>
<li>Suma de cuadrados del Error: $SCE = CME \times (n-k-1) = 15.0 \times 24 = 360.0$.</li>
<li>Suma de cuadrados Total: $SCT = SCR + SCE = 540.0 + 360.0 = 900.0$.</li>
<li>Cuadrado medio de Regresión: $CMR = \frac{SCR}{k} = \frac{540.0}{3} = 180.0$.</li>
<li>Estadístico $F_c = \frac{CMR}{CME} = \frac{180.0}{15.0} = 12.0$.</li>
</ul>

Los coeficientes de determinación son:

$$
\begin{align*}
  R^2 &= \frac{SCR}{SCT} = \frac{540}{900} = 0.6000 \quad (60.0\%) \\
  R^2_{adj} &= 1 - (1 - R^2)\frac{n-1}{n-k-1} = 1 - (0.40)\frac{27}{24} = 0.5500 \quad (55.0\%)
\end{align*}
$$

Como $F_c = 12.0 > F_{0.05, 3, 24} = 3.0088$, se rechaza $H_0: \beta_1 = \beta_2 = \beta_3 = 0$ y se concluye que el modelo es globalmente significativo (al menos una de las tres variables aporta a explicar $Y$).
</p>
</main>

3. **Diagnóstico de los 5 supuestos en `R`:** Al evaluar un modelo `mod <- lm(y ~ x1 + x2 + x3, data = BD)` con $n = 150$ observaciones, se obtuvieron los siguientes resultados en `R`:

   - `resettest(mod)` $\rightarrow$ P-valor $= 0.412$
   - `shapiro.test(residuals(mod))` $\rightarrow$ P-valor $= 0.003$
   - `bptest(mod)` $\rightarrow$ P-valor $= 0.685$
   - `dwtest(mod)` $\rightarrow$ P-valor $= 0.291$
   - `vif(mod)` $\rightarrow$ `x1 = 1.42`, `x2 = 11.85`, `x3 = 12.10`

   Con $\alpha = 0.05$, indique qué supuestos se cumplen y cuáles fallan, y qué consecuencias tiene cada falla sobre las inferencias del modelo.

<button id="Show3" class="btn btn-secondary">
Mostrar Solución
</button>
<button id="Hide3" class="btn btn-info">
Ocultar Solución
</button>
<main id="botoncito3">
<h3 data-toc-skip>
Solución Ejercicio 3
</h3>
<p>

<ul>
<li><strong>Linealidad (RESET):</strong> P-valor $= 0.412 > 0.05 \Rightarrow$ No se rechaza $H_0$. La especificación lineal es adecuada.</li>
<li><strong>Normalidad (Shapiro-Wilk):</strong> P-valor $= 0.003 < 0.05 \Rightarrow$ Se rechaza $H_0$. Los residuales <strong>no</strong> siguen una distribución normal, lo que afecta la validez exacta de las pruebas $t$, $F$ e intervalos de predicción (aunque con $n=150$ los intervalos sobre coeficientes conservan aproximación asintótica).</li>
<li><strong>Homocedasticidad (Breusch-Pagan):</strong> P-valor $= 0.685 > 0.05 \Rightarrow$ No se rechaza $H_0$. Varianza constante cumplida.</li>
<li><strong>Independencia (Durbin-Watson):</strong> P-valor $= 0.291 > 0.05 \Rightarrow$ No se rechaza $H_0$. No hay evidencia de autocorrelación.</li>
<li><strong>Multicolinealidad (VIF):</strong> Tanto `x2` ($11.85 \geq 10$) como `x3` ($12.10 \geq 10$) presentan <strong>multicolinealidad grave</strong>, lo que infla sus errores estándar y puede ocultar su significancia individual en `summary(mod)`.</li>
</ul>
</p>
</main>

---

## Parte II: Taller Computacional en R con CSV Largo (Estilo Examen)

En los exámenes y talleres prácticos es habitual recibir una base de datos extensa en formato `.csv` con múltiples variables numéricas, categóricas y columnas de control. Descarga el archivo de datos de entrenamiento atlético ($n = 420$ registros):

- [Descargar dataset del taller (`regresion_atletismo_parcial.csv`)](/assets/data/estadistica/regresion_atletismo_parcial.csv)

El archivo contiene las siguientes variables:
- `id_atleta`: identificador del registro.
- `jornada`: `"manana"`, `"tarde"`, `"noche"`.
- `lluvia`: `"No"`, `"Si"`, `"No_se"`.
- `velocidad`: velocidad promedio del atleta (en km/h).
- `tiempo_ultima_comida`: minutos transcurridos desde la última comida.
- `frecuencia_cardiaca`: pulsaciones por minuto promedio.
- `calzado_nuevo`: indicador binario (`0` o `1`).
- `velocidad_sensor2`: lectura redundante de velocidad de un segundo sensor.
- `tiempo_vuelta`: **variable respuesta** $Y$ (tiempo en segundos).

**Instrucciones del taller en `R`:**

1. Cargue el archivo `regresion_atletismo_parcial.csv` en `R` y filtre únicamente las observaciones donde **no hubo lluvia** (`lluvia == "No"`).
2. Ajuste un **modelo de regresión lineal simple (`mod_rls`)** de `tiempo_vuelta` en función de `velocidad`. Obtenga el `summary(mod_rls)` y los intervalos de confianza del **$94\%$** (`confint(..., level = 0.94)`).
3. Ajuste un **modelo de regresión lineal múltiple (`mod_rlm`)** de `tiempo_vuelta` en función de `velocidad`, `tiempo_ultima_comida` y `frecuencia_cardiaca`. Compare `R²` y `R²_adj` respecto a `mod_rls`.
4. Para un atleta con `velocidad = 10.5`, `tiempo_ultima_comida = 30` y `frecuencia_cardiaca = 142`, calcule el intervalo de confianza del $95\%$ para la **respuesta media** y el intervalo de **predicción** del $95\%$ para una nueva observación.
5. Verifique los **5 supuestos** sobre `mod_rlm` usando las librerías `lmtest` y `car` (`resettest`, `shapiro.test`, `bptest`, `dwtest`, `vif`). Luego ajuste `mod_vif <- lm(tiempo_vuelta ~ velocidad + velocidad_sensor2, data = BD_sin_lluvia)` y observe qué ocurre con `vif(mod_vif)`.

<button id="Show4" class="btn btn-secondary">
Mostrar Solución en R
</button>
<button id="Hide4" class="btn btn-info">
Ocultar Solución en R
</button>
<main id="botoncito4">
<h3 data-toc-skip>
Script y Resultados Verificados en R
</h3>
<p>

<pre><code class="language-r"># ==============================================================================
# Ecoudea - Estadística II (Práctica 04): Regresión Lineal con CSV Largo
# ==============================================================================

# 1. Cargar datos y filtrar submuestra sin lluvia (n = 307 de 420)
BD &lt;- read.csv("regresion_atletismo_parcial.csv")
BD_sin_lluvia &lt;- subset(BD, lluvia == "No")
nrow(BD_sin_lluvia)
# [1] 307

# 2. Regresión Lineal Simple (RLS) e IC del 94%
mod_rls &lt;- lm(tiempo_vuelta ~ velocidad, data = BD_sin_lluvia)
summary(mod_rls)
# Intercepto = 92.6813 (t = 109.514), velocidad = -3.0079 (t = -35.756)
# Residual standard error: 1.7022 | Multiple R-squared: 0.8074 | F = 1278.53

confint(mod_rls, level = 0.94)

# 3. Regresión Lineal Múltiple (RLM)
mod_rlm &lt;- lm(tiempo_vuelta ~ velocidad + tiempo_ultima_comida + frecuencia_cardiaca,
              data = BD_sin_lluvia)
summary(mod_rlm)
# Coeficientes:
#   (Intercept)          = 84.7664  (SE = 1.2470, t =  67.976, p &lt; 2e-16)
#   velocidad            = -3.2343  (SE = 0.0735, t = -44.029, p &lt; 2e-16)
#   tiempo_ultima_comida =  0.0736  (SE = 0.0041, t =  18.112, p &lt; 2e-16)
#   frecuencia_cardiaca  =  0.0555  (SE = 0.0112, t =   4.958, p &lt; 1e-06)
# Residual standard error: 1.1552
# Multiple R-squared: 0.9119 | Adjusted R-squared: 0.9110
# F-statistic: 1045.14 on 3 and 303 DF

anova(mod_rlm)

# 4. Respuesta media vs. Predicción de nueva observación
nuevo_atleta &lt;- data.frame(
  velocidad = 10.5,
  tiempo_ultima_comida = 30,
  frecuencia_cardiaca = 142
)
predict(mod_rlm, newdata = nuevo_atleta, interval = "confidence", level = 0.95)
predict(mod_rlm, newdata = nuevo_atleta, interval = "prediction", level = 0.95)
# Observe que ambos comparten la misma estimación puntual (60.896 s),
# pero el intervalo de predicción es mucho más amplio que el de confianza.

# 5. Verificación de los 5 supuestos
library(lmtest)
library(car)

resettest(mod_rlm)                 # Linealidad (RESET de Ramsey)
shapiro.test(residuals(mod_rlm))   # Normalidad de residuales
bptest(mod_rlm)                    # Homocedasticidad (Breusch-Pagan)
dwtest(mod_rlm)                    # Independencia (Durbin-Watson)
vif(mod_rlm)
# velocidad: 1.6557 | tiempo_ultima_comida: 1.0012 | frecuencia_cardiaca: 1.6568
# Todos en rango 1 &lt; VIF &lt; 5 (multicolinealidad baja/aceptable).

# Caso de multicolinealidad grave (incluyendo sensor redundante)
mod_vif &lt;- lm(tiempo_vuelta ~ velocidad + velocidad_sensor2, data = BD_sin_lluvia)
vif(mod_vif)
# velocidad: 50.82 | velocidad_sensor2: 50.82  (&gt;= 10 -&gt; Multicolinealidad grave)
</code></pre>
</p>
</main>
