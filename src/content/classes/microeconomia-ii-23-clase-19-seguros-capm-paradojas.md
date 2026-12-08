---
title: "Clase 19: Seguros, Administración del Riesgo, CAPM y Paradojas"
course: "microeconomia-ii"
order: 23
classType: "clase"
description: "Mercado de seguros justo y con carga, estrategias de administración del riesgo, frontera media-varianza, CAPM y paradojas de Allais y Ellsberg."
math: true
unit: "Unidad 5: Elección bajo Riesgo"
bloom: [entender, aplicar, evaluar]
conceptos: ["Seguro actuarialmente justo", "CAPM", "Paradoja de Allais"]
---

## El mercado de seguros: cobertura total frente a cobertura parcial

> **Conexión previa:** En la [Clase 18](/cursos/microeconomia-ii/microeconomia-ii-22-clase-18-diferenciacion-aversion-riesgo "Recorderis: Clase 18: Diferenciación Conceptual III (Arrow-Pratt y Prima)") definimos la prima de riesgo `$\Pi$` como lo máximo que un agente averso pagaría para evitar incertidumbre. Ahora analizamos el mercado donde se comercia esa transferencia: el seguro.

Consideremos un agente averso al riesgo `$(U'' < 0)$` con riqueza inicial `$W_0$` que enfrenta una pérdida potencial `$L$` con probabilidad `$p \in (0, 1)$`. Una aseguradora ofrece una póliza con cobertura `$q$` (monto indemnizado si ocurre el siniestro) cobrando una prima unitaria `$\pi$` por peso asegurado, de modo que el costo de la póliza es `$\pi q$`. Las riquezas contingentes en ambos estados son:

$$
\begin{aligned}
W_{\text{bueno}} &= W_0 - \pi q \\
W_{\text{malo}} &= W_0 - L + (1 - \pi) q
\end{aligned}
$$

El agente maximiza su utilidad esperada `$E[U] = (1-p) U(W_{\text{bueno}}) + p U(W_{\text{malo}})$` eligiendo `$q$`. Derivando respecto a `$q$` e igualando a cero:

$$
\begin{aligned}
\frac{d E[U]}{dq} = -(1-p)\pi U'(W_{\text{bueno}}) + p(1-\pi) U'(W_{\text{malo}}) &= 0 \\
\frac{U'(W_{\text{malo}})}{U'(W_{\text{bueno}})} &= \frac{(1-p)\pi}{p(1-\pi)}
\end{aligned}
$$

De aquí se sigue el teorema clásico del seguro:
1. **Seguro actuarialmente justo `$(\pi = p)$`:** El cociente del lado derecho vale exactamente `$1$`, lo que exige `$U'(W_{\text{malo}}) = U'(W_{\text{bueno}})$`. Como `$U$` es estrictamente cóncava (como `$U'$` es decreciente), esto implica `$W_{\text{malo}} = W_{\text{bueno}} \implies q^* = L$`. Un agente averso al riesgo **siempre compra cobertura total** cuando el seguro es justo.
2. **Seguro con carga administrativa `$(\pi > p)$`:** El cociente del lado derecho es mayor que `$1$`, por lo que `$U'(W_{\text{malo}}) > U'(W_{\text{bueno}})$`, implicando `$W_{\text{malo}} < W_{\text{bueno}} \implies q^* < L$`. El agente opta por **cobertura parcial** o deducible.

## Administración integral del riesgo y modelo Media-Varianza (CAPM)

Más allá de los seguros, las finanzas distinguen cuatro pilares para gestionar el riesgo: **retener** (autoaseguramiento para pérdidas pequeñas), **evitar** (no emprender actividades peligrosas), **prevenir** (reducir la probabilidad `$p$` o severidad `$L$`, respectivamente) y **transferir** mediante tres mecanismos: protección (seguros), cobertura (*forwards*, futuros y opciones) y **diversificación** (combinar activos imperfectamente correlacionados).

Cuando las preferencias dependen solo del rendimiento esperado `$\mu_p$` y la desviación estándar `$\sigma_p$` (como en distribuciones normales o utilidad cuadrática), los inversionistas combinan un activo libre de riesgo `$r_f$` con el portafolio de mercado tangente `$(r_m)$` a lo largo de la **Línea del Mercado de Capitales**. En equilibrio, el retorno exigido de cualquier activo individual `$i$` según el modelo **CAPM** depende únicamente de su riesgo sistemático no diversificable `$(\beta_i)$`:

$$
\begin{aligned}
E[r_i] = r_f + \beta_i \left( E[r_m] - r_f \right), \qquad \beta_i = \frac{\text{Cov}(r_i, r_m)}{\text{Var}(r_m)}
\end{aligned}
$$

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/seguros-capm-sml-light.svg" alt="Dos paneles: (a) cobertura total bajo prima actuarialmente justa y (b) Línea del Mercado de Valores (SML) del CAPM." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/seguros-capm-sml-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Dos paneles: (a) cobertura total bajo prima actuarialmente justa y (b) Línea del Mercado de Valores (SML) del CAPM.</figcaption>
</figure>

## Paradojas empíricas: Allais, Ellsberg y racionalidad limitada

Los experimentos de laboratorio han documentado violaciones sistemáticas del axioma de independencia de VNM:

- **Paradoja de Allais (1953):** Las personas sobrevaloran la certeza absoluta frente a ganancias casi seguras (como `$100\%$` frente a `$89\%$` vs `$11\%$` frente a `$10\%$`, respectivamente), invirtiendo sus elecciones de un modo que contradice la linealidad en probabilidades de VNM.
- **Paradoja de Ellsberg (1961):** Distingue el **riesgo** (probabilidades conocidas) de la **ambigüedad o incertidumbre** (probabilidades desconocidas). Los agentes muestran aversión a la ambigüedad prefiriendo apuestas con probabilidades objetivas aunque tengan menor esperanza aparente.
- **Racionalidad limitada y sesgos (Kahneman y Tversky):** El efecto marco, la ponderación no lineal de probabilidades extremas y la aversión a las pérdidas explican anomalías que la teoría estándar VNM (y extensiones como Machina) no capturan por completo.

> **Error común:** Creer que en el CAPM un activo con alta varianza propia (como `$\sigma_i$` grande) siempre exige mayor retorno esperado. Si ese riesgo es idiosincrático y puede eliminarse diversificando `$(\beta_i = 0)$`, su retorno de equilibrio en el CAPM es simplemente la tasa libre de riesgo `$r_f$`.

> **Siguiente paso:** En la [Clase 20](/cursos/microeconomia-ii/microeconomia-ii-24-clase-20-diferenciacion-asimetria-spence "Recorderis: Clase 20: Diferenciación Conceptual IV (Asimetría y Spence)") entramos a la Unidad 6 (Información Asimétrica), dedicando una clase de diferenciación conceptual a separar selección adversa de riesgo moral y analizar la señalización de Spence.

## Mini-glosario

**Equilibrio:** Demanda óptima de seguro `$(q^*)$` o tasa de retorno exigida en el mercado de capitales `$(E[r_i])$`.

**Diversificación:** Estrategia de combinar múltiples activos con correlación menor que uno para reducir el riesgo idiosincrático sin sacrificar retorno esperado.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
