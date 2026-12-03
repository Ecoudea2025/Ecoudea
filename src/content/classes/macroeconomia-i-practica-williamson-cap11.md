---
title: "Práctica Especial: Modelo Intertemporal Real con Inversión (Williamson, Cap. 11)"
course: "macroeconomia-i"
order: 28
classType: "practica"
unit: "Práctica y Ejercicios"
description: "Compendio completo y solucionario riguroso de los 14 problemas del Capítulo 11 de Stephen D. Williamson con fórmulas específicas por enunciado, figuras duales y enlaces directos con recordatorios a las clases de Ecoudea."
math: true
---

## Guía de Enlaces por Tema en Ecoudea

Para repasar la teoría detrás de cada bloque antes de resolver los ejercicios, pasa el cursor (o toca en móvil) sobre cualquier enlace azul para ver un **recorderis** rápido, o haz clic para ir directamente a la clase:

- **Inversión óptima, depreciación y costo de uso del capital:** [Clase 11 — Teoría de la Inversión y Costos de Ajuste](/cursos/macroeconomia-i/macroeconomia-i-clase-11 "La firma iguala el producto marginal neto del capital con la tasa real: MP_K' - d = r") y [Clase 12 — Tasa Real y Costo de Uso](/cursos/macroeconomia-i/macroeconomia-i-clase-12 "Ecuación de Fisher (1+i)=(1+r)(1+π) y costo de uso del capital r + d").
- **Estática comparativa de la inversión y $q$ de Tobin:** [Clase 13 — Estática Comparativa de la Inversión](/cursos/macroeconomia-i/macroeconomia-i-clase-13 "Desplazamientos de I^d ante cambios en z', K, d y políticas tributarias") y [Clase 14 — Teoría q de Tobin](/cursos/macroeconomia-i/macroeconomia-i-clase-14 "q = valor de mercado / costo de reposición; invertir si q > 1").
- **Equivalencia Ricardiana y restricción fiscal:** [Clase 17 — Sostenibilidad Fiscal y Equivalencia Ricardiana](/cursos/macroeconomia-i/macroeconomia-i-clase-17 "Con mercados perfectos, recortar T hoy subiendo T' futuro deja intacta la riqueza intertemporal").
- **Oferta laboral $(N^s)$, firmas $(N^d, I^d)$ y derivación de $Y^s$ y $Y^d$:** [Clase 19 — Oferta de Trabajo](/cursos/macroeconomia-i/macroeconomia-i-clase-19 "Al subir r, sube el costo de oportunidad del ocio hoy y N^s se desplaza a la derecha"), [Clase 20 — Firmas y Equilibrio Laboral](/cursos/macroeconomia-i/macroeconomia-i-clase-20 "N^d viene de MP_N = w; choques de z o K desplazan N^d y la función de producción") y [Clase 21 — Derivación de Ys y Yd](/cursos/macroeconomia-i/macroeconomia-i-clase-21 "Y^s(r) tiene pendiente positiva por sustitución intertemporal; Y^d(r) pendiente negativa").
- **Choques en Equilibrio General (RBC, capital, gasto y expectativas):** [Clase 22 — Estática Comparativa en Equilibrio General](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Cruce Y^s = Y^d y mercado laboral (N, w) ante choques de G, K, z y expectativas").

---

## Lista de ejercicios (Problemas 1–14, Williamson Cap. 11)

1. **Efecto de la tasa de depreciación $(d)$ sobre la inversión:**
   ¿Cuál es el efecto de un aumento en $d$ (la tasa de depreciación) sobre la decisión de inversión de la firma representativa y sobre su curva de inversión óptima $(I^d)$? Explique sus resultados cuidadosamente.
   - **Fórmulas a usar:**
     $$
     K' = (1 - d)K + I, \qquad MP_K'(K') - d = r
     $$
   - **Repaso:** [Clase 11](/cursos/macroeconomia-i/macroeconomia-i-clase-11 "MP_K'(K') - d = r y acumulación K' = (1-d)K + I") · [Clase 20](/cursos/macroeconomia-i/macroeconomia-i-clase-20 "Problema intertemporal de la firma e inversión óptima").

2. **La isla de los cocos de Tom (Optimización numérica de la inversión):**
   Tom vive en una isla y tiene $K = 20$ cocoteros en el período presente, los cuales producen actualmente $Y = 180$ cocos. Tom puede prestar y pedir prestado cocos con islas vecinas: un préstamo de $1$ coco hoy se paga con $2$ cocos en el período futuro. Cada período los árboles producen y luego muere el $10\%$ $(d = 0.1)$. Plantar $1$ coco hoy produce $1$ árbol productivo mañana, y al final del período futuro Tom puede <Def title="Liquidar" text="Vender o convertir un activo físico (como árboles o capital remanente) en efectivo o bienes de consumo al cierre del horizonte.">liquidar</Def> los árboles sobrevivientes a $1$ coco por árbol. La producción futura $(Y')$ según el número de árboles en el futuro $(K')$ es:
   - $K' = 15 \to Y' = 155$; $16 \to 162$; $17 \to 168$; $18 \to 173$; $19 \to 177$; $20 \to 180$; $21 \to 182$; $22 \to 183.8$; $23 \to 184.8$; $24 \to 185.2$; $25 \to 185.4$.
   - **a.** Grafique $Y'$ frente a $K'$.
   - **b.** Grafique $MP_K'$ frente a $K'$.
   - **c.** Calcule el valor presente de los beneficios $(V)$ para cada $K'$.
   - **d.** Calcule el producto marginal neto del capital $(MP_K' - d)$ para cada $K'$.
   - **e.** Determine la cantidad óptima de inversión de Tom $(I^*)$ y explique sus resultados.
   - **Fórmulas a usar:**
     $$
     I = K' - (1-d)K, \qquad V = (Y - I) + \frac{Y' + (1-d)K'}{1+r}, \qquad MP_K' = \Delta Y'
     $$
   - **Repaso:** [Clase 11](/cursos/macroeconomia-i/macroeconomia-i-clase-11 "Regla marginal de inversión óptima") · [Clase 20](/cursos/macroeconomia-i/macroeconomia-i-clase-20 "Maximización del valor presente V de la firma").

3. **Subsidio a la producción vs. crédito tributario a la inversión:**
   El gobierno desea aumentar el gasto de inversión corriente y evalúa dos políticas: (i) otorgar un subsidio de $t$ por unidad de producto corriente producido $(Y)$, pensando que las firmas usarán ese flujo para invertir; (ii) otorgar un crédito tributario a la inversión de $s$ por unidad de inversión corriente $(I)$. Determine qué política es más efectiva para elevar $I$ y explique con rigor.
   - **Fórmulas a usar:**
     $$
     V_{\text{Política 1}} = (1+t)Y - wN - I + \frac{Y' - w'N' + (1-d)K'}{1+r}
     $$
     $$
     V_{\text{Política 2}} = Y - wN - (1-s)I + \frac{Y' - w'N' + (1-d)K'}{1+r}
     $$
   - **Repaso:** [Clase 13](/cursos/macroeconomia-i/macroeconomia-i-clase-13 "Estática comparativa de I^d frente a incentivos y costos") · [Clase 14](/cursos/macroeconomia-i/macroeconomia-i-clase-14 "Costo marginal de invertir y q de Tobin").

4. **Precio de liquidación del capital $(p_K')$ y mercado accionario:**
   Suponga que el capital remanente al final del período futuro se vende al precio relativo $p_K'$ (en lugar de 1).
   - **a.** Determine cómo cambia la regla óptima de inversión de la firma.
   - **b.** Si interpretamos $p_K'$ como el precio de las acciones de la firma, ¿qué efecto tiene un aumento de $p_K'$ sobre la curva de inversión óptima y qué implica sobre la relación entre inversión y bolsa?
   - **Fórmulas a usar:**
     $$
     \Pi' = Y' - w'N' + p_K'(1-d)K', \qquad MB(I) = MC(I)
     $$
   - **Repaso:** [Clase 14](/cursos/macroeconomia-i/macroeconomia-i-clase-14 "Teoría q de Tobin: relación entre valor bursátil e inversión").

5. **Determinantes de la pendiente de la curva de demanda agregada $(Y^d)$:**
   Determine cómo afectan los siguientes cambios la pendiente de $Y^d$ en el plano $(Y, r)$ y explique sus resultados:
   - **a.** Aumenta la propensión marginal a consumir $(MPC)$.
   - **b.** Aumenta el efecto de sustitución intertemporal de la tasa de interés real sobre el consumo presente.
   - **c.** La demanda de inversión se vuelve menos sensible a la tasa de interés real.
   - **Fórmulas a usar:**
     $$
     Y = C^d(Y, r) + I^d(r) + G \implies \left.\frac{dr}{dY}\right|_{Y^d} = \frac{1 - MPC}{\frac{\partial C^d}{\partial r} + \frac{\partial I^d}{\partial r}}
     $$
   - **Repaso:** [Clase 21](/cursos/macroeconomia-i/macroeconomia-i-clase-21 "Construcción de la curva de demanda agregada Y^d(r)").

6. **Recorte de impuestos corrientes $(\nabla T < 0)$: Equivalencia Ricardiana vs. fricciones de crédito:**
   El gobierno reduce los impuestos presentes $(\Delta T < 0)$ manteniendo constantes $G$ y $G'$.
   - **a.** Mediante diagramas, determine los efectos de equilibrio sobre $C, I, r, Y, N$ y $w$. ¿Cuál es el multiplicador tributario y en qué difiere del multiplicador del gasto público?
   - **b.** Repita el análisis suponiendo imperfecciones en el mercado de crédito al consumo (información asimétrica) y explique las diferencias.
   - **Fórmulas a usar:**
     $$
     G + \frac{G'}{1+r} = T + \frac{T'}{1+r}, \qquad Y^d = C^d(r) + I^d(r) + G
     $$
   - **Repaso:** [Clase 17](/cursos/macroeconomia-i/macroeconomia-i-clase-17 "Equivalencia Ricardiana y restricciones de liquidez") · [Clase 21](/cursos/macroeconomia-i/macroeconomia-i-clase-21 "Efecto de G y T en Y^d").

7. **Determinantes de la pendiente de la curva de oferta agregada $(Y^s)$:**
   Determine cómo afectan los siguientes factores la pendiente de $Y^s$ en el plano $(Y, r)$ y explique:
   - **a.** El producto marginal del trabajo $(MP_N)$ decrece a un ritmo más rápido conforme aumenta $N$.
   - **b.** Disminuye el efecto de sustitución intertemporal de la tasa de interés real sobre el ocio presente.
   - **Fórmulas a usar:**
     $$
     Y^s(r) = z F(K, N^*(r)), \qquad MP_N(N^*) = w^*, \qquad N^s(w^*, r) = N^d(w^*)
     $$
   - **Repaso:** [Clase 19](/cursos/macroeconomia-i/macroeconomia-i-clase-19 "Sensibilidad de N^s a la tasa de interés real r") · [Clase 21](/cursos/macroeconomia-i/macroeconomia-i-clase-21 "Derivación de Y^s(r) desde el mercado laboral").

8. **Choque de preferencias (menos ocio presente, más consumo presente):**
   Suponga un cambio en las preferencias del consumidor representativo: dado $r$, ahora prefiere consumir menos ocio presente y más bienes de consumo presentes.
   - **a.** Determine los efectos sobre $Y^*, N^*, w^*, C^*$ e $I^*$.
   - **b.** Explique sus resultados e indique qué podría causar un cambio así en las preferencias.
   - **Fórmulas a usar:**
     $$
     MRS_{l, C} = w, \qquad Y^d = C^d(r) + I^d(r) + G, \qquad Y^s = zF(K, N^*(r))
     $$
   - **Repaso:** [Clase 19](/cursos/macroeconomia-i/macroeconomia-i-clase-19 "Elección óptima ocio-consumo: RMS_{l,C} = w") · [Clase 22](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Equilibrio general y choques simultáneos en Y^s y Y^d").

9. **Aumento permanente de la Productividad Total de los Factores (PTF):**
   Suponga un aumento **permanente** en la PTF ($\Delta z > 0$ y $\Delta z' > 0$). Determine las implicaciones sobre las variables macroeconómicas presentes y muestre en qué difiere del caso transitorio ($\Delta z > 0$ con $z'$ fijo).
   - **Fórmulas a usar:**
     $$
     Y = zF(K, N), \qquad MP_K'(K', N', z') - d = r, \qquad Y^d = C^d(r) + I^d(r) + G
     $$
   - **Repaso:** [Clase 22](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Choque tecnológico transitorio vs. permanente en el modelo RBC").

10. **Crecimiento simultáneo de $z'$ y $K$ y constancia de la tasa de interés real:**
    Suponga que $z'$ y $K$ aumentan al mismo tiempo. Muestre que es posible que la tasa de interés real $r^*$ permanezca constante. ¿Qué dice esto sobre la capacidad del modelo para explicar diferencias entre países ricos y pobres y el crecimiento económico de largo plazo?
    - **Fórmulas a usar:**
      $$
      MP_K'\big((1-d)K + I, N', z'\big) - d = r, \qquad Y^s = zF(K, N^*(r))
      $$
    - **Repaso:** [Clase 20](/cursos/macroeconomia-i/macroeconomia-i-clase-20 "Rendimientos marginales decrecientes de K y efecto de z") · [Clase 22](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Equilibrio general ante cambios en K y z'").

11. **Aumento temporal del precio de la energía y rol del $MPC$:**
    Hay un aumento temporal en el precio relativo de la energía (modelado como un choque negativo temporal de PTF, $\nabla z < 0$). Determine cómo depende la respuesta de $Y^*$ de la propensión marginal a consumir $(MPC)$ y explique por qué.
    - **Fórmulas a usar:**
      $$
      \left.\frac{dr}{dY}\right|_{Y^d} = \frac{1 - MPC}{\frac{\partial C^d}{\partial r} + \frac{\partial I^d}{\partial r}}, \qquad Y = zF(K, N)
      $$
    - **Repaso:** [Clase 21](/cursos/macroeconomia-i/macroeconomia-i-clase-21 "Pendiente de Y^d y multiplicador") · [Clase 22](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Choque negativo de oferta Y^s").

12. **Destrucción de capital cuando $K$ actúa como colateral:**
    Un país sufre destrucción parcial de su capital $(\nabla K < 0)$, y además el capital sirve de <Def title="Colateral" text="Activo que el prestatario entrega o compromete como garantía para respaldar un préstamo; si su valor cae, se restringe el crédito.">colateral</Def> en los contratos de crédito, de modo que su destrucción agrava las fricciones crediticias.
    - **a.** Determine cómo difieren los efectos netos frente al caso estándar sin colateral (Figura 11.23 de Williamson).
    - **b.** ¿Existe una política gubernamental que pueda mitigar estos efectos? Explique cuál es y cómo opera.
    - **Fórmulas a usar:**
      $$
      MP_K' - d - x = r, \qquad G + \frac{G'}{1+r} = T + \frac{T'}{1+r}
      $$
    - **Repaso:** [Clase 17](/cursos/macroeconomia-i/macroeconomia-i-clase-17 "Ruptura de la Equivalencia Ricardiana con fricciones de crédito") · [Clase 22](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Choque de destrucción de capital en equilibrio general").

13. **Guerra transitoria de un año y elasticidad intertemporal del ocio:**
    Estalla una guerra que se espera dure exactamente un año ($\Delta G > 0$ transitorio). Muestre cómo el efecto sobre $Y^*$ depende del tamaño del efecto de sustitución intertemporal de $r$ sobre el ocio presente y explique con cuidado.
    - **Fórmulas a usar:**
      $$
      MRS_{l, l'} = \frac{w(1+r)}{w'}, \qquad \Delta Y^d = \Delta G \text{ (multiplicador de demanda } m_d = 1\text{)}
      $$
    - **Repaso:** [Clase 19](/cursos/macroeconomia-i/macroeconomia-i-clase-19 "Sustitución intertemporal del ocio ante cambios en r") · [Clase 22](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Choque transitorio de gasto público G").

14. **Choque sectorial (*mismatch*) y respuesta con gasto público:**
    Un macroeconomista propone aumentar el gasto público $(\Delta G > 0)$ porque $Y$ y $N$ cayeron debido a un **choque sectorial** (<Def title="Cuña (wedge)" text="Brecha entre el salario que recibe el trabajador y el costo efectivo que paga la firma debido a fricciones de búsqueda, reubicación o impuestos.">cuñas</Def> $a_s$ y $a_d$ por desajuste laboral).
    - **a.** Determine mediante diagramas los efectos netos sobre $Y, N, C, I, r$ y $w$ al combinar el choque sectorial con el alza en $G$.
    - **b.** ¿Considera apropiada dicha política? Justifique su respuesta.
    - **Fórmulas a usar:**
      $$
      w_{\text{efectivo trabajador}} = w - a_s, \qquad w_{\text{efectivo firma}} = w + a_d
      $$
    - **Repaso:** [Clase 20](/cursos/macroeconomia-i/macroeconomia-i-clase-20 "Equilibrio del mercado laboral (N, w)") · [Clase 22](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Política fiscal frente a choques de oferta").

---

## Solucionario y Guía Analítica Paso a Paso

### Solución Problema 1: Efecto de la tasa de depreciación $(d)$

Un aumento en $d$ genera **dos fuerzas opuestas** sobre la inversión óptima $I$ y la posición de la curva $I^d$ en el plano $(I, r)$ (ver [teoría de inversión](/cursos/macroeconomia-i/macroeconomia-i-clase-11 "K' = (1-d)K + I y regla MP_K' - d = r")):
1. **Efecto rentabilidad neta (desplaza $I^d$ a la izquierda):** En la regla $MP_K'(K') - d = r$, un mayor $d$ reduce el producto marginal neto de cada unidad futura de capital. Para restaurar la igualdad con $r$, la firma desea un menor stock futuro $K'^*$ (lo cual exige menor inversión $I$).
2. **Efecto reposición de capital (desplaza $I^d$ a la derecha):** De $K' = (1-d)K + I$, un mayor $d$ destruye una mayor fracción del capital inicial $K$. Para alcanzar cualquier $K'$ dado, la firma debe invertir más $(\Delta d \cdot K)$.

**Conclusión:** El efecto neto sobre $I$ y sobre el desplazamiento de $I^d$ es **ambiguo**: si la caída en $K'^*$ deseado es mayor que $\Delta d \cdot K$, la inversión cae ($I^d$ a la izquierda); si $MP_K'$ es muy empinada (poca caída en $K'^*$ deseado), predomina la reposición y $I^d$ se desplaza a la derecha.

---

### Solución Problema 2: El huerto de cocos de Tom

Con $K = 20$, $Y = 180$, $d = 0.1$ $((1-d)K = 18)$ y $1 + r = 2 \implies r = 1.0$ $(100\%)$, calculamos $I = K' - 18$, $\Pi = 180 - I$, $\Pi' = Y' + 0.9 K'$ y $V = \Pi + \frac{\Pi'}{2}$:

| $K'$ | $I$ | $Y'$ | $\Pi$ | $\Pi'$ | $V$ | $MP_K'$ | $MP_K' - d$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 15 | -3.0 | 155.0 | 183.0 | 168.5 | 267.25 | — | — |
| 16 | -2.0 | 162.0 | 182.0 | 176.4 | 270.20 | 7.0 | 6.9 |
| 17 | -1.0 | 168.0 | 181.0 | 183.3 | 272.65 | 6.0 | 5.9 |
| 18 | 0.0 | 173.0 | 180.0 | 189.2 | 274.60 | 5.0 | 4.9 |
| 19 | 1.0 | 177.0 | 179.0 | 194.1 | 276.05 | 4.0 | 3.9 |
| 20 | 2.0 | 180.0 | 178.0 | 198.0 | 277.00 | 3.0 | 2.9 |
| 21 | 3.0 | 182.0 | 177.0 | 200.9 | 277.45 | 2.0 | 1.9 |
| **22** | **4.0** | **183.8** | **176.0** | **203.6** | **277.80** | **1.8** | **1.7** |
| 23 | 5.0 | 184.8 | 175.0 | 205.5 | 277.75 | 1.0 | 0.9 |
| 24 | 6.0 | 185.2 | 174.0 | 206.8 | 277.40 | 0.4 | 0.3 |
| 25 | 7.0 | 185.4 | 173.0 | 207.9 | 276.95 | 0.2 | 0.1 |

- **a y b (Gráficas):** $Y'(K')$ es creciente y cóncava (pendiente decreciente); $MP_K'(K')$ es estrictamente decreciente ($7.0$ hasta $0.2$).
- **e (Óptimo):** El valor presente $V$ se maximiza en **$K'^* = 22$ árboles**, es decir, **$I^* = 4$ cocos** $(V = 277.80)$. Se cumple la regla marginal: hasta $K' = 22$, $MP_K' - d = 1.7 > r = 1.0$, mientras que pasar a $K' = 23$ rinde $MP_K' - d = 0.9 < 1.0$, destruyendo valor.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/williamson-tom-cocos-light.svg" alt="Panel superior: función de producción Y'(K') cóncava de Tom con óptimo en K'=22, Y'=183.8. Panel inferior: producto marginal neto MP_K'-d decreciente cruzando por debajo de r=1.0 entre K'=22 y K'=23." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/williamson-tom-cocos-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura 1 (Problema 2): función de producción $Y'(K')$ y regla marginal $MP_K' - d > r$ en el huerto de cocos de Tom.</figcaption>
</figure>

---

### Solución Problema 3: Subsidio al producto vs. crédito a la inversión

- **Política 1 (Subsidio $t$ por unidad de $Y$):** Al derivar $V_{\text{Política 1}}$ respecto a $I$, el término $(1+t)Y$ no depende de $I$ (solo de $K$ y $N$). Por lo tanto, $MC(I) = 1$ y $MB(I) = \frac{MP_K' + 1 - d}{1+r}$, manteniendo intacta la regla **$MP_K' - d = r$** *(a lo sumo induce un alza menor en $N$ si $t$ eleva la contratación hoy, pero no subsidia directamente el margen de capital)*. La firma reparte el subsidio como mayores dividendos al hogar en lugar de invertirlo.
- **Política 2 (Crédito tributario $s$ por unidad de $I$):** Reduce el costo marginal de invertir a **$MC(I) = 1 - s$** (ver [estática comparativa de la inversión](/cursos/macroeconomia-i/macroeconomia-i-clase-13 "Un crédito s reduce MC(I) a 1-s y desplaza I^d a la derecha")). Igualando $MB(I) = MC(I)$:
  $$
  \frac{MP_K' + 1 - d}{1+r} = 1 - s \implies MP_K' - d = r - s(1 + r) < r
  $$
  Al caer el costo efectivo del capital por debajo de $r$, la firma **aumenta directamente su inversión** hasta que el retorno neto caiga al nuevo umbral. **La Política 2 es estrictamente más efectiva.**

---

### Solución Problema 4: Precio de liquidación $p_K'$ y bolsa de valores

- **a. Nueva regla óptima:** El beneficio marginal de invertir es $\frac{MP_K' + p_K'(1-d)}{1+r}$. Igualando a $MC(I) = 1$:
  $$
  MP_K' + p_K'(1 - d) = 1 + r \implies MP_K' - \left[ 1 - p_K'(1 - d) \right] = r
  $$
- **b. Relación con el mercado accionario:** Un aumento en $p_K'$ eleva el valor de liquidación futuro del capital, incrementando $MB(I)$ para cada nivel de $I$. La curva óptima de inversión $I^d$ se **desplaza hacia la derecha**, generando una **correlación positiva** entre los precios de las acciones y el gasto de inversión agregada (en línea con la [teoría $q$ de Tobin](/cursos/macroeconomia-i/macroeconomia-i-clase-14 "q = valor bursátil del capital / costo de reposición; mayor q estimula la inversión")).

---

### Solución Problema 5: Pendiente de $Y^d$

A partir de $\left.\frac{dr}{dY}\right|_{Y^d} = \frac{1 - MPC}{\frac{\partial C^d}{\partial r} + \frac{\partial I^d}{\partial r}} < 0$ (derivada en [demanda agregada $Y^d$](/cursos/macroeconomia-i/macroeconomia-i-clase-21 "Y^d(r) = C^d(Y,r) + I^d(r) + G")):
- **a. Sube $MPC$:** Disminuye $1 - MPC$ (numerador más pequeño), por lo que la pendiente es menor en valor absoluto: **$Y^d$ se vuelve más plana** (una variación de $r$ genera un efecto multiplicador más grande sobre $Y$).
- **b. Mayor sustitución intertemporal en consumo:** Aumenta $|\frac{\partial C^d}{\partial r}|$ en el denominador, haciendo **$Y^d$ más plana**.
- **c. Inversión menos sensible a $r$:** Disminuye $|\frac{\partial I^d}{\partial r}|$ en el denominador, haciendo **$Y^d$ más empinada**.

---

### Solución Problema 6: Recorte de impuestos $(\nabla T < 0)$

- **a. Sin fricciones ([Equivalencia Ricardiana](/cursos/macroeconomia-i/macroeconomia-i-clase-17 "Los hogares ahorran el recorte tributario hoy para pagar los impuestos futuros ΔT' = -(1+r)ΔT")):** Por la R.P.I. del gobierno, un recorte $\Delta T < 0$ hoy con $G, G'$ constantes obliga a subir impuestos futuros en $\Delta T' = -(1+r)\Delta T > 0$. El valor presente de los impuestos y la riqueza intertemporal del hogar no cambian. Por tanto, $C^d$ y $N^s$ permanecen inmóviles: **$Y^d$ y $Y^s$ no se desplazan**, ninguna variable endógena cambia $(\Delta C = \Delta I = \Delta r = \Delta Y = \Delta N = \Delta w = 0)$ y el **multiplicador tributario es $0$** (a diferencia del multiplicador de $G$, que está entre 0 y 1).
- **b. Con imperfecciones crediticias en hogares:** Los hogares restringidos al crédito no pueden endeudarse libremente (o enfrentan una prima $r^l > r$). Un recorte tributario hoy les entrega liquidez inmediata que gastan en consumo: **$C^d$ sube y $Y^d$ se desplaza a la derecha** (y $N^s$ puede caer levemente si relaja la necesidad de trabajar hoy). En equilibrio: **$Y^*$, $r^*$ y $N^*$ suben, $w^*$ cae, $C^*$ sube e $I^*$ cae** por el alza en $r^*$.

---

### Solución Problema 7: Pendiente de $Y^s$

- **a. $MP_N$ decrece más rápido:** La curva $N^d$ es más empinada en $(N, w)$. Cuando sube $r$ y $N^s(r)$ se desplaza a la derecha, el empleo $N^*$ y el producto $Y^*$ aumentan menos que antes: **$Y^s$ se vuelve más empinada**.
- **b. Menor [sustitución intertemporal del ocio](/cursos/macroeconomia-i/macroeconomia-i-clase-19 "Sensibilidad de N^s a la tasa de interés real r"):** Ante un mismo aumento en $r$, $N^s(r)$ se desplaza menos a la derecha, generando un menor incremento de $N^*$ y $Y^*$: **$Y^s$ se vuelve más empinada**.

---

### Solución Problema 8: Cambio de preferencias (menos ocio, más consumo hoy)

- **a. Efectos de equilibrio:** Menos ocio presente desplaza $N^s$ a la derecha ($Y^s$ a la derecha); más consumo presente eleva $C^d$ ($Y^d$ a la derecha). En el nuevo equilibrio, **$Y^*$ sube y $N^*$ sube** con certeza; **$C^*$ sube** (tanto por el choque directo como por mayor ingreso). El efecto sobre **$r^*$ e $I^*$ es ambiguo** (depende de qué curva se desplace más: si $Y^d$ domina, $r^*$ sube e $I^*$ cae; si $Y^s$ domina, $r^*$ cae e $I^*$ sube), mientras **$w^*$ cae** por la expansión de $N^s$ frente a $N^d$ fija.
- **b. Causas posibles:** Expectativa de eventos futuros (cambios demográficos, incertidumbre sanitaria o estacionalidad como festividades) que aumentan la utilidad marginal presente del consumo frente al ocio.

---

### Solución Problema 9: Aumento permanente de la PTF $(\Delta z, \Delta z' > 0)$

- A diferencia del choque transitorio (donde solo $Y^s$ y $N^d$ van a la derecha, haciendo que $r^*$ caiga con certeza; ver [estática comparativa RBC](/cursos/macroeconomia-i/macroeconomia-i-clase-22 "Choque transitorio vs. permanente en el modelo intertemporal real")), en un choque **permanente** también sube $z'$.
- Esto aumenta $MP_K'$ (impulsando $I^d$) y eleva el ingreso futuro esperado $Y'$ (impulsando $C^d$), desplazando **$Y^d$ hacia la derecha** simultáneamente con $Y^s$.
- **Resultado:** **$Y^*$ aumenta más** que en el choque transitorio, **$I^*$ y $C^*$ suben**, pero el efecto sobre **$r^*$ es ambiguo** ($+/-$, pues $Y^s$ empuja $r$ abajo y $Y^d$ lo empuja arriba). En el mercado laboral, $N^d$ va a la derecha y $w^*$ sube, mientras $N^*$ sube salvo un alza extrema de $r$ o un fuerte efecto riqueza negativo sobre $N^s$.

---

### Solución Problema 10: Crecimiento simultáneo de $z'$ y $K$

Un mayor $K$ reduce $MP_K'$ (desplazando $I^d$ y $Y^d$ a la izquierda) y expande $Y^s$ (hacia la derecha), presionando $r^*$ a la baja. Simultáneamente, un mayor $z'$ eleva $MP_K'$ (desplazando $I^d$ y $Y^d$ a la derecha), presionando $r^*$ al alza. Si el impulso tecnológico futuro $\Delta z'$ compensa exactamente el rendimiento decreciente de acumular más capital $\Delta K$, la tasa de interés real **$r^*$ permanece constante**. Esto explica por qué países ricos (con alto $K$ y alto $z, z'$) y países en crecimiento sostenido mantienen tasas de interés reales estables a lo largo del tiempo (hecho estilizado de Kaldor), mientras que las diferencias de PIB per cápita responden a brechas en $z$ y $K$.

---

### Solución Problema 11: Choque de energía $(\nabla z < 0)$ y rol del $MPC$

Un alza temporal del precio de la energía actúa como un choque negativo de PTF $(\nabla z < 0)$: $N^d$ va a la izquierda y **$Y^s$ se desplaza a la izquierda** sobre una $Y^d$ fija, haciendo que $Y^*$ caiga y $r^*$ suba. Por el Problema 5(a), a **mayor $MPC$**, la curva $Y^d$ es **más plana**: el alza de $r^*$ induce una caída inicial en $C$ e $I$ que se amplifica a través de un multiplicador de demanda más grande $(\frac{1}{1-MPC})$, provocando una **contracción mayor de $Y^*$** (y un alza menor en $r^*$ que con $Y^d$ empinada).

---

### Solución Problema 12: Destrucción de capital como colateral

- **a. Diferencias frente al caso estándar (Fig. 11.23):** En el caso estándar, $\nabla K$ mueve $Y^s$ a la izquierda y $Y^d$ a la derecha (por reposición), subiendo $r^*$ con efecto ambiguo en $Y^*$. Cuando $K$ es colateral, su destrucción dispara las fricciones crediticias (sube la prima $x$ en $MP_K' - d - x = r$ y se restringe el crédito al consumo): esto desplaza **$Y^d$ hacia la izquierda** (neutralizando o revirtiendo el impulso inversor) y empuja **$N^s$ y $Y^s$ hacia la derecha** para suavizar el consumo. En neto, **$Y^*$ cae con mucha mayor severidad** y **$r^*$ sube menos o incluso cae**.
- **b. Política mitigadora:** Un **recorte de impuestos corrientes $(\Delta T < 0)$** manteniendo $G, G'$ constantes. Como las fricciones crediticias rompen la [Equivalencia Ricardiana](/cursos/macroeconomia-i/macroeconomia-i-clase-17 "Con fricciones crediticias, ΔT < 0 inyecta liquidez y eleva C^d"), emitir deuda pública inyecta activos seguros y liquidez al sector privado, aliviando la restricción crediticia y desplazando $Y^d$ de vuelta a la derecha.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/williamson-colateral-k-light.svg" alt="Panel izquierdo (N, w): contracción de Nd1 a Nd2 por destrucción de capital y desplazamiento de Ns1 a Ns2 por fricción crediticia. Panel derecho (Y, r): desplazamiento a la izquierda de Ys y de Yd, causando caída severa de Y* y menor tasa r*." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/williamson-colateral-k-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura 2 (Problema 12): destrucción de capital $K$ con fricciones de colateral en $(N, w)$ y $(Y, r)$.</figcaption>
</figure>

---

### Solución Problema 13: Guerra de un año y sustitución intertemporal del ocio

Una guerra esperada de un año equivale a un alza transitoria del gasto público $(\Delta G > 0)$, que desplaza $Y^d$ a la derecha en $\Delta G$ y $Y^s$ ligeramente a la derecha por el pequeño efecto riqueza negativo. La magnitud del aumento en $Y^*$ depende directamente de la **pendiente de $Y^s$**:
- Si la **sustitución intertemporal del ocio es grande**, los trabajadores están muy dispuestos a trabajar más hoy cuando sube $r$: **$Y^s$ es plana**, por lo que $r^*$ sube poco, hay poco *crowding out* de $C$ e $I$, y **$Y^*$ aumenta casi tanto como $\Delta G$** (multiplicador cercano a 1).
- Si la **sustitución intertemporal es pequeña**, **$Y^s$ es empinada**: casi todo el estímulo se disipa en un alza fuerte de $r^*$ y *crowding out* privado, con un aumento mínimo en $Y^*$.

---

### Solución Problema 14: Choque sectorial (*mismatch*) y política de gasto público

- **a. Efectos netos combinados:** El choque sectorial introduce las cuñas $a_s$ y $a_d$, desplazando $N^d$ y $N^s$ a la izquierda y contrayendo **$Y^s$ a la izquierda** ($Y$ cae, $r$ sube). Al aplicar $\Delta G > 0$, **$Y^d$ se desplaza a la derecha** y $N^s$ / $Y^s$ se mueven levemente a la derecha. Resultado neto: **$r^*$ sube doblemente**, $Y^*$ y $N^*$ recuperan parte de la caída inicial, pero **$C^*$ e $I^*$ sufren una caída severa** (doble *crowding out* por menor producto y mayor $r^*$) y $w^*$ tiende a caer por el desplazamiento adicional de $N^s$.
- **b. Evaluación de la política:** **No es apropiada.** El origen de la recesión es una fricción estructural de emparejamiento entre sectores en declive y sectores en expansión $(a_s + a_d)$, no insuficiencia de demanda agregada. Aumentar $G$ no resuelve el desajuste de habilidades ni los costos de reubicación, y en cambio destruye inversión privada (reduciendo el capital futuro) y recorta el consumo y el ocio de las familias.

<figure class="eco-figure">
  <img src="/assets/figures/macroeconomia/williamson-choque-sectorial-light.svg" alt="Panel izquierdo (N, w): desplazamiento a la izquierda de Nd y Ns por choque sectorial, seguido de desplazamiento a la derecha de Ns a Ns3 tras aumento en G. Panel derecho (Y, r): contracción de Ys1 a Ys2 y expansión de Yd1 a Yd2 (+G), elevando escalonadamente la tasa de interés de r1* a r2* y r3*." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/macroeconomia/williamson-choque-sectorial-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura 3 (Problema 14): choque sectorial combinado con expansión del gasto público $(\Delta G > 0)$.</figcaption>
</figure>
