# Taxonomía Profunda y Catálogo de Patrones Gráficos para Ecoudea

Esta referencia ayuda a un autor o modelo de IA a **descubrir qué gráfica merece crearse a partir de un archivo `.md`**, qué propiedades matemáticas debe respetar obligatoriamente y cómo elegir la geometría que revele la intuición económica profunda (en lugar de dibujar curvas genéricas o decorativas).

---

## 1. Matriz de Decisión: Del Concepto en el `.md` al Tipo de Gráfica

| Si la clase `.md` desarrolla… | Categoría Recomendada | Qué debe revelar la gráfica | Invariante Analítico Obligatorio |
| :--- | :--- | :--- | :--- |
| **Condición de convergencia / estabilidad** (ej. deuda/PIB $\frac{1+r}{1+g} < 1$ vs $>1$, descuento $\beta^t$, Solow $\dot{k}=0$) | **1. Dinámica y Regímenes Críticos** | Cómo un parámetro umbral separa trayectorias que convergen a un estado estacionario de trayectorias lineales o explosivas. | Mismo punto inicial ($b_0, D_0=1$); asíntota/estado estacionario ($\bar{b}, k^*$) explícito; separación clara ($\ge 30\%$ del lienzo). |
| **Elección óptima y estática comparativa** (ej. consumidor intertemporal, alza en $r$, oferta y demanda, costos) | **2. Optimización y Tangencias** | La condición de primer orden ($RMS = 1+r$) y cómo rota o se desplaza el equilibrio alrededor de un pivote ($W$). | Tangencia calculada analíticamente (intersección + igualdad de pendientes), nunca "a ojo". Restricción de eje a eje. |
| **Restricciones de esquina o quiebres** (ej. restricción cuantitativa en $Y_1$, prima de riesgo al endeudarse) | **2. Optimización con Quiebres** | Por qué el óptimo interior ($E^*$) se vuelve inalcanzable y el agente queda en $W$ o en un *Second Best* ($E^{**}$). | Curvas de indiferencia de la **misma familia** (prohibido que se crucen). Quiebre exacto en la dotación $W$. |
| **Concavidad, riesgo y desigualdades** (ej. Jensen, aversión al riesgo CRRA, exclusión crediticia en $p^*$, $q$ de Tobin) | **3. Curvatura, Riesgo y Umbrales** | La brecha entre el valor de la esperanza y la esperanza del valor, o la partición en zonas de régimen ($q>1$ vs $q<1$). | Cuerda recta entre extremos + segmento vertical con `gap_caps()`. Zonas sombreadas con `shade()`/`span()` y `TINTS` sólidos. |
| **Interacción bilateral o producción agregada** (ej. Edgeworth, FPP conjunta, frontera $w$-$r$ clásica) | **4. Equilibrio General y Clásica** | El lente de mejoras paretianas, la curva de contrato o el trade-off distributivo salario-beneficio. | En cajas de Edgeworth, activar marco completo (`spines['top']` y `spines['right']` visibles) y marcar ambos orígenes ($O_1, O_2$). |
| **Secuencia temporal, circuito o datos reales** (ej. flujos de ahorro, matriz insumo-producto, series macro) | **5. Flujos Conceptuales / Empíricos** | Dirección causal de flujos entre períodos/sectores, o evolución histórica con fuente y escala honesta. | En flujos: flechas rectas (`flow()`) con una sola cabeza por historia. En datos: fuente obligatoria y normalización base 100 si hay escalas distintas. |

---

## 2. Catálogo Detallado por Categoría

### Categoría 1: Dinámica, Convergencia y Regímenes Críticos

Ideal cuando el `.md` deduce una ecuación en diferencias o diferencial y pregunta: *¿qué pasa en el largo plazo cuando cambia un parámetro?*

#### Patrón 1A: Convergencia vs. Divergencia en Ecuaciones en Diferencias (Ejemplo: Deuda/PIB)
- **Contexto económico:** La razón deuda/PIB evoluciona según $b_{t+1} = \rho b_t - s$, donde $\rho = \frac{1+r}{1+g}$.
  - Si $\rho < 1$ (la economía crece más rápido que la tasa real, $g > r$): el proceso converge geométricamente al estado estacionario $\bar{b}$.
  - Si $\rho = 1$ ($r = g$): crecimiento lineal si hay déficit o constancia si $s=0$.
  - Si $\rho > 1$ ($r > g$): trayectoria explosiva / insostenible.
- **Diseño visual:**
  - Todas las trayectorias parten exactamente del **mismo punto inicial** $(0, b_0)$ destacado con marcador en `accent(theme)`.
  - Línea horizontal punteada en $\bar{b}$ para anclar la asíntota de convergencia.
  - Etiquetas de régimen junto a su curva (`ρ < 1`, `ρ = 1`, `ρ > 1`) usando `label()` o `end_label(..., ha="left")`.
  - Referencia real en el repo: [`figures/macro_deuda_dinamica.py`](file:///D:/Ecoudea-master/figures/macro_deuda_dinamica.py).

#### Patrón 1B: Descuento Intertemporal y Ponderación del Futuro ($D_t = \beta^t$)
- **Contexto económico:** $\beta = \frac{1}{1+\rho}$ con tasas subjetivas de impaciencia $\rho_1 > \rho_2 > \rho_3$.
- **Propiedades verificables:**
  1. Todas nacen en $D_0 = 1.0$ (cero descuento en el presente).
  2. Monotonía decreciente y convexidad estricta.
  3. Mayor $\rho$ implica caída más rápida; $\rho \to 0 \implies \beta \to 1$ (curva casi plana).
- **Diseño visual:** Ticks numéricos claros en ambos ejes con `pure_axes([0, 5, 10, 15, 20], ..., [0, 0.5, 1.0], ...)`, marcador en $(0, 1.0)$ y etiquetas directas con $\rho$ y $\beta$ explícitos.
- Referencia real: [`figures/macro_factor_descuento.py`](file:///D:/Ecoudea-master/figures/macro_factor_descuento.py).

#### Patrón 1C: Perfiles Temporales Discretos (Optimización CES en $T$ Períodos)
- **Contexto económico:** Dado $r > 0$, la elasticidad de sustitución intertemporal $\sigma = \frac{1}{1-\rho}$ determina la pendiente de la senda de consumo óptima $(C_1^*, C_2^*, C_3^*)$.
- **Diseño visual:** Comparar $\sigma < 1$ (suavización fuerte), $\sigma = 1$ (Cobb-Douglas) y $\sigma > 1$ (postergación agresiva) con marcadores en $t \in \{1, 2, 3\}$, línea horizontal de dotación plana $Y_t$ y etiquetas terminales con `end_label(..., ha="left")`.
- Referencia real: [`figures/macro_ces_tres_periodos.py`](file:///D:/Ecoudea-master/figures/macro_ces_tres_periodos.py).

---

### Categoría 2: Optimización, Tangencias y Estática Comparativa

#### Patrón 2A: Equilibrio con Tangencia Analítica Exacta
- **Regla de oro:** Nunca ajustar una curva de indiferencia "a ojo" para que parezca tocar la recta presupuestaria. Calcular el punto de tangencia $(C_1^*, C_2^*)$ donde la pendiente de la curva iguala exactamente la pendiente de la restricción ($-(1+r)$), y verificar la cuenta en un comentario del script.
- **Ejes:** Puros (`pure_axes`), rotulando únicamente `C₁*`, `C₂*` mediante `project(ax, x, y, theme)`.
- Referencia real: [`figures/macro_equilibrio.py`](file:///D:/Ecoudea-master/figures/macro_equilibrio.py).

#### Patrón 2B: Rotación alrededor de la Dotación ($W$) y Desplazamientos
- **Regla de oro:** La restricción inicial va tenue y discontinua (`t["muted"]`, `linestyle=(0, (5, 4))`); la nueva restricción va sólida y gruesa (`lw=2.8`, `ROLES["budget"]`).
- **Movimiento:** Una sola flecha (`ax.annotate` o `flow()`) mostrando el sentido de rotación alrededor de $W$, y transición clara $E_0 \to E_1$.
- Referencia real: [`figures/macro_alza_r.py`](file:///D:/Ecoudea-master/figures/macro_alza_r.py).

#### Patrón 2C: Estructura de Costos Coherente ($CT, CMg, CMeT, CVMe$)
- **Invariante estricto:** Si se ilustran curvas de costos de corto plazo, deben derivarse de una función cúbica consistente $CT(q) = a q^3 - b q^2 + c q + F$ ($a,b,c,F > 0, \; b^2 < 3ac$):
  - $CMg(q) = 3a q^2 - 2b q + c$
  - $CVMe(q) = a q^2 - b q + c$ (mínimo analítico en $q = \frac{b}{2a}$)
  - $CMeT(q) = a q^2 - b q + c + \frac{F}{q}$ (mínimo analítico en la raíz real de $2a q^3 - b q^2 - F = 0$)
  - Esto garantiza matemáticamente que $CMg$ corte a $CVMe$ y $CMeT$ **exactamente** en sus respectivos mínimos.

#### Patrón 2D: Restricciones No Lineales / Quebradas
- **Regla de oro:** Cuando dos curvas de indiferencia ($I_1$ First Best y $I_2$ Second Best) comparten el gráfico, deben pertenecer a la **misma familia funcional** para que nunca se crucen ni parezcan cruzarse. Ubicar la dotación $W$ a la izquierda del óptimo irrestricto para maximizar la separación visual.
- Referencias reales: [`figures/macro_restriccion_cuantitativa.py`](file:///D:/Ecoudea-master/figures/macro_restriccion_cuantitativa.py), [`figures/macro_restriccion_precios.py`](file:///D:/Ecoudea-master/figures/macro_restriccion_precios.py).

---

### Categoría 3: Curvatura, Riesgo, Concavidad y Umbrales

#### Patrón 3A: Convexidad de Preferencias (Suavización del Consumo)
- **Cómo demostrarlo:** Trazar dos consumos extremos $A$ y $B$ sobre la misma curva inferior $u^1$, unirlos con una cuerda recta discontinua y marcar el punto medio $M = 0.5A + 0.5B$ sobre una curva superior $u^2 > u^1$.
- Referencia real: [`figures/macro_curvas_indiferencia.py`](file:///D:/Ecoudea-master/figures/macro_curvas_indiferencia.py).

#### Patrón 3B: Concavidad y Desigualdad de Jensen ($u(\bar{C}) > \bar{u}$)
- **Cómo demostrarlo:** Función cóncava ($u(C) = \ln C$ o $\sqrt{C}$), cuerda entre $(C_1, u(C_1))$ y $(C_2, u(C_2))$, línea vertical punteada en $\bar{C} = \lambda C_1 + (1-\lambda)C_2$ destacando la brecha entre la cuerda ($\bar{u}$) y la curva ($u(\bar{C})$).
- Referencia real: [`figures/macro_jensen_lambda.py`](file:///D:/Ecoudea-master/figures/macro_jensen_lambda.py).

#### Patrón 3C: Zonas de Régimen y Asíntotas
- **Cómo demostrarlo:** Si hay un dominio prohibido o zona de exclusión (ej. $p > p^*$ donde $r(p) = \frac{r^*}{1-p} > \bar{r}$), recortar el muestreo antes de la singularidad (`np.linspace(0, 0.985, 300)`), trazar la asíntota vertical punteada y rellenar la zona con `span(ax, ps, 1.0, theme, "excl")`.
- Referencia real: [`figures/macro_tasa_riesgo.py`](file:///D:/Ecoudea-master/figures/macro_tasa_riesgo.py).

---

### Categoría 4: Equilibrio General y Economía Clásica

- **Cajas de Edgeworth:** Mantener visibles las 4 espinas (`ax.spines['top'].set_visible(True)` y `right`), rotular claramente $O_1$ (esquina inferior izquierda) y $O_2$ (esquina superior derecha), y sombrear el lente de intercambio mutuamente beneficioso con `shade()`.
- **Fronteras $w$-$r$ y circuitos clásicos:** Resaltar intercepts máximos ($R$, $w_{\max}$) con `pure_axes()` y mostrar la curvatura o linealidad según composición orgánica del capital.

---

### Categoría 5: Esquemas Conceptuales y Datos Empíricos

- **Esquemas conceptuales / Líneas de tiempo:** Ocultar ejes innecesarios (`ax.axis("off")`), usar `flow()` con líneas rectas y nodos claros.
- **Datos empíricos:**
  - Cita obligatoria de fuente al pie (`Fuente: ...`).
  - Unidades explícitas en ejes o subtítulo.
  - Si se comparan variables con unidades distintas, normalizar a índice base 100 ($I_{t_0} = 100$) en lugar de usar doble eje arbitrario.
  - En gráficos empíricos con $>4$ series, se permite una leyenda ordenada según el valor final de cada serie (en lugar de forzar etiquetas directas amontonadas).
