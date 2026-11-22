---
title: "Clase 13"
course: "estadistica-ii"
order: 16
classType: "clase"
description: "Prueba de hipótesis. - Componentes de una prueba de hipótesis. - Errores tipo I, II, potencia de la prueba y selección del nivel de significancia alfa."
conceptos: ["Prueba de hipótesis", "Error tipo I", "Error tipo II", "Nivel de significancia", "Potencia estadística"]
math: true
---

## Prueba de hipótesis

Una hipótesis estadística es una afirmación o conjetura que se realiza sobre una población o sobre los parámetros de la misma, donde el objetivo es decidir si dicha afirmación se encuentra apoyada por la evidencia empírica contenida en una muestra aleatoria de la población de interés.

Por ejemplo, un médico afirma que el peso ideal de las personas de cierta población sigue una distribución normal con peso promedio de `$73\text{ kg}$` y desviación estándar de `$3\text{ kg}$`.

## Componentes de una prueba de hipótesis

Para plantear formalmente una prueba de hipótesis se requieren cuatro elementos:

1. **Hipótesis nula (`$H_0$`)**
2. **Hipótesis alternativa (`$H_1$`)**
3. **Estadístico de prueba**
4. **Criterio de decisión** (mediante **Región Crítica** o **P-valor**)

### Hipótesis nula (`$H_0$`)

Sea `$\theta$` un parámetro poblacional desconocido y sea `$\theta_0$` un valor hipotético particular de `$\theta$`. La hipótesis nula **siempre contiene la igualdad** de la afirmación realizada:

- **Bilateral:** `$H_0: \theta = \theta_0$`
- **Unilateral izquierda:** `$H_0: \theta \geq \theta_0$`
- **Unilateral derecha:** `$H_0: \theta \leq \theta_0$`

> **Nota teórica:** Matemáticamente, las hipótesis `$H_0: \theta \geq \theta_0$` y `$H_0: \theta \leq \theta_0$` se evalúan en la frontera `$\theta = \theta_0$`, donde la probabilidad de cometer un error tipo I es máxima. Por ello, muchos textos escriben siempre `$H_0: \theta = \theta_0$` y dejan toda la direccionalidad de la prueba en la hipótesis alternativa.

### Hipótesis alternativa (`$H_1$`)

Es el complemento lógico de la hipótesis nula y representa la afirmación que el investigador busca respaldar con la muestra:

- **Bilateral:** `$H_1: \theta \neq \theta_0$`
- **Unilateral izquierda:** `$H_1: \theta < \theta_0$`
- **Unilateral derecha:** `$H_1: \theta > \theta_0$`

Esta hipótesis no contiene la igualdad, **salvo** cuando se especifica un valor puntual `$H_1: \theta = \theta_1$` con el propósito de calcular la probabilidad de Error Tipo II (`$\beta$`) y la potencia de la prueba.

### Estadístico de prueba

Es la variable aleatoria construida a partir de la muestra que permite decidir entre `$H_0$` y `$H_1$`. Su forma depende del parámetro de interés y de su distribución muestral bajo el supuesto de que `$H_0$` es cierta. Entre los estadísticos más utilizados se encuentran `$Z$`, `$t_\nu$`, `$\chi^2_\nu$` y `$F_{\nu_1,\nu_2}$`.

### Región crítica y P-valor

La **región crítica** (`$RC$`) o región de rechazo agrupa los valores del estadístico de prueba que conducen a rechazar `$H_0$`:

$$
\begin{align*}RC:\{\text{valores del estadístico de prueba que conducen a rechazar }H_0\}\end{align*}
$$

Por su parte, el **P-valor** es el nivel de significancia más bajo para el cual el valor observado del estadístico de prueba resulta significativo. Mide qué tan incompatible es la muestra observada con `$H_0$` suponiendo que `$H_0$` es verdadera:

$$
\begin{align*}\text{P-valor} < \alpha \implies \text{Rechazar } H_0\end{align*}
$$

Tanto la región crítica como el P-valor conducen exactamente a la misma decisión estadística porque ambos dependen del mismo nivel de significancia `$\alpha$`.

<figure class="eco-figure">
  <img src="/assets/figures/estadistica/pvalor-interpretacion-light.svg" alt="Distribución normal estándar bajo H0 comparando la región crítica definida por alfa igual a 0.05 con el estadístico observado Zc y su P-valor." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/estadistica/pvalor-interpretacion-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: comparación entre el umbral de la región crítica ($Z_\alpha = 1.645$) y el P-valor observado ($0.0158 &lt; 0.05$).</figcaption>
</figure>

## Errores Tipo I, Tipo II y Potencia de la Prueba

Al tomar una decisión basada en una muestra (y no en toda la población), existe incertidumbre. Al contrastar `$H_0$` frente a `$H_1$`, se presentan cuatro escenarios posibles:

| Decisión muestral \ Realidad poblacional | `$H_0$` es Verdadera | `$H_0$` es Falsa (`$H_1$` Verdadera) |
| :--- | :---: | :---: |
| **No rechazar `$H_0$`** | **Decisión correcta** (Nivel de confianza `$1-\alpha$`) | **Error Tipo II (`$\beta$`)** |
| **Rechazar `$H_0$`** | **Error Tipo I (`$\alpha$`)** | **Decisión correcta** (Potencia `$1-\beta$`) |

Formalmente, las probabilidades condicionales de ambos errores son:

$$
\begin{align*}
\alpha &= \mathbb{P}(\text{Error Tipo I}) = \mathbb{P}(\text{Rechazar } H_0 \mid H_0 \text{ es verdadera}) \\
\beta  &= \mathbb{P}(\text{Error Tipo II}) = \mathbb{P}(\text{No rechazar } H_0 \mid H_1 \text{ es verdadera})
\end{align*}
$$

La **potencia estadística** (`$1 - \beta$`) es la probabilidad de rechazar correctamente `$H_0$` cuando `$H_1: \theta = \theta_1$` es verdadera. Para calcular `$\beta$` y la potencia, es indispensable especificar un valor alternativo puntual `$\theta_1$`.

<figure class="eco-figure">
  <img src="/assets/figures/estadistica/hipotesis-curvas-light.svg" alt="Distribuciones superpuestas bajo H0 y H1 mostrando el punto crítico kc, el área de Error Tipo I alfa, el área de Error Tipo II beta y la potencia." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/estadistica/hipotesis-curvas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: geometría de las decisiones estadísticas bajo $H_0: \theta = \theta_0$ y $H_1: \theta = \theta_1$.</figcaption>
</figure>

### Propiedades clave de `$\alpha$` y `$\beta$`

1. **Relación inversa (trade-off) para `$n$` fijo:** Cuando se reduce `$\alpha$` haciendo más exigente la región crítica, aumenta inevitablemente `$\beta$`.
2. **Efecto del tamaño muestral (`$n$`):** Aumentar `$n$` reduce la varianza de los estimadores (`$\sigma/\sqrt{n}$`), estrechando ambas distribuciones y reduciendo `$\alpha$` y `$\beta$` simultáneamente.
3. **Distancia entre hipótesis:** Si `$H_0$` es falsa, `$\beta$` es mayor cuanto más cercano sea el valor verdadero `$\theta_1$` al valor hipotético `$\theta_0$`.

---

## ¿Cómo seleccionar `$\alpha$`? Más allá del dogma del 5%

En la práctica aplicada suele adoptarse `$\alpha = 0.05$` de manera automática. Esta convención proviene de las tablas manuales publicadas por Ronald Fisher en 1925 para experimentos agronómicos pequeños, donde un umbral de 1 en 20 parecía razonable. Sin embargo, en estadística moderna, **seleccionar `$\alpha$` es una decisión metodológica y económica**, no un dogma fijo.

### 1. Asimetría de costos y función de pérdidas

No todos los errores cuestan lo mismo. Si cometer un Error Tipo I tiene un costo `$c_1$` y cometer un Error Tipo II tiene un costo `$c_2$`, la pérdida esperada de una regla de decisión puede expresarse como:

$$
\begin{align*}
L(\alpha, \beta) = c_1 \cdot \alpha \cdot \mathbb{P}(H_0) + c_2 \cdot \beta \cdot \mathbb{P}(H_1)
\end{align*}
$$

- **Cuando `$c_1 \gg c_2$` (conviene `$\alpha$` pequeño, ej. `0.01` o `0.001`):** Aprobar un medicamento con efectos secundarios graves frente a no aprobarlo; condenar a una persona inocente en un juicio penal; o lanzar una política fiscal costosa sin evidencia sólida.
- **Cuando `$c_2 \gg c_1$` (conviene `$\alpha$` más flexible, ej. `0.10`):** Pruebas de tamizaje médico temprano donde no detectar una enfermedad a tiempo es mucho más grave que realizar un segundo examen confirmatorio; o auditorías preliminares de riesgo financiero.

<figure class="eco-figure">
  <img src="/assets/figures/estadistica/error-tradeoff-light.svg" alt="Frontera de compensación entre Error Tipo I alfa y Error Tipo II beta para n=20 y n=50, mostrando cómo aumentar n desplaza la curva hacia el origen." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/estadistica/error-tradeoff-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: compensación entre $\alpha$ y $\beta$ con $n$ fijo y desplazamiento favorable de la frontera al ampliar la muestra.</figcaption>
</figure>

### 2. El tamaño muestral `$n$` y la paradoja de Lindley-Jeffreys

Con muestras muy pequeñas (`$n < 30$`), exigir `$\alpha = 0.01$` puede dejar la potencia (`$1-\beta$`) tan baja que el estudio sea incapaz de detectar efectos reales. Por el contrario, en la era de los datos masivos (`$n = 50{,}000$` o `$n = 1{,}000{,}000$`), el error estándar tiende a cero (`$\sigma / \sqrt{n} \to 0$`).

En muestras gigantescas, **cualquier diferencia microscópica e irrelevante en la práctica** (por ejemplo, una variación salarial de `$0.01\%$` o una diferencia de `$0.2\text{ segundos}$`) produce estadísticos enormes y `$P\text{-valores} < 0.05$`. Para evitar rechazar `$H_0$` por diferencias triviales (paradoja de Lindley-Jeffreys), a medida que `$n$` crece debe reducirse `$\alpha$` (por ejemplo, a `$\alpha = 0.005$` o `$\alpha = 0.001$`) y reportar siempre el **tamaño del efecto** junto al P-valor.

<figure class="eco-figure">
  <img src="/assets/figures/estadistica/potencia-n-light.svg" alt="Curvas de función de potencia estadística frente al tamaño del efecto estandarizado delta para muestras de tamaño 20, 50, 150 y 500." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/estadistica/potencia-n-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: evolución de la potencia estadística ($1-\beta$) según el tamaño del efecto y el tamaño de muestra $n$ (con $\alpha = 0.05$).</figcaption>
</figure>

---

## Práctica Reproducible en R: Errores, Potencia y Selección de `$\alpha$`

El siguiente bloque en R ilustra cómo calcular exactamente la región crítica, el Error Tipo I (`$\alpha$`), el Error Tipo II (`$\beta$`) y la potencia (`$1-\beta$`), tanto de forma analítica como mediante simulación Monte Carlo.

```r
# ==============================================================================
# Ecoudea - Estadística II: Cálculo de alfa, beta y Potencia en R
# Caso: Proporción de días con congestión vehicular (> 315 vehículos/hora pico)
# ==============================================================================

set.seed(634634)
datos <- rpois(n = 83, lambda = 320)

# 1. Estadísticos muestrales
n     <- length(datos)
x     <- sum(datos > 315)
phat  <- x / n
p0    <- 0.70          # Valor bajo H0: p <= 0.70
alpha <- 0.06          # Nivel de significancia elegido

# 2. Estadístico de prueba y Región Crítica (RC)
Zc      <- (phat - p0) / sqrt(p0 * (1 - p0) / n)
z_crit  <- qnorm(alpha, lower.tail = FALSE)
p_valor <- pnorm(Zc, lower.tail = FALSE)

cat(sprintf("p_hat = %.4f | Z_c = %.3f | Z_crit = %.3f | P-valor = %.4f\n",
            phat, Zc, z_crit, p_valor))

# Decisión estadística
if (p_valor < alpha) {
  cat("Decisión: Rechazar H0 al nivel alpha =", alpha, "\n")
} else {
  cat("Decisión: No rechazar H0 al nivel alpha =", alpha, "\n")
}

# 3. Evaluación de Error Tipo II (beta) y Potencia bajo H1: p1 = 0.73
p1 <- 0.73
phat_crit <- p0 + z_crit * sqrt(p0 * (1 - p0) / n)

# Beta = P(p_hat <= phat_crit | p = p1)
z_beta   <- (phat_crit - p1) / sqrt(p1 * (1 - p1) / n)
beta     <- pnorm(z_beta, lower.tail = TRUE)
potencia <- 1 - beta

cat(sprintf("Umbral en p_hat = %.4f | Beta = %.4f | Potencia = %.4f\n",
            phat_crit, beta, potencia))

# 4. Comparación de diseño: ¿qué pasa si aumentamos n de 83 a 500?
n_grande    <- 500
phat_crit_g <- p0 + qnorm(0.01, lower.tail = FALSE) * sqrt(p0 * (1 - p0) / n_grande)
beta_g      <- pnorm((phat_crit_g - p1) / sqrt(p1 * (1 - p1) / n_grande))

cat(sprintf("Con n = 500 y alpha = 0.01 -> Beta = %.4f | Potencia = %.4f\n",
            beta_g, 1 - beta_g))
```

### Datasets de Práctica Disponibles

Para explorar pruebas de hipótesis y selección de `$\alpha$` con datos reales en tus propios scripts de R, puedes descargar los siguientes conjuntos de datos:

- [Descargar dataset de salarios de egresados (`student_placement_salary.csv`)](/assets/data/estadistica/student_placement_salary.csv)
- [Descargar dataset de consumo y producción energética (`energy_data.csv`)](/assets/data/estadistica/energy_data.csv)