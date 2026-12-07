---
title: "Clase 06: Piero Sraffa, Precios de Producción y Mercancía Patrón"
course: "economia-clasica"
order: 33
classType: "clase"
description: "Sistema sraffiano provisional y definitivo, matrices descomponibles, frontera salario-beneficio y construcción matricial de la MCP."
bloom: "entender, aplicar, analizar, evaluar"
prerequisites: "economia-clasica-5"
math: true
interactive: true
unit: "Módulo II: Formalización Matricial y Dinámica Clásica"
---

# Piero Sraffa, Precios de Producción y Mercancía Patrón

## Motivación y Puente Conceptual

> **Conexión previa:** En la **Clase 5** vimos que David Ricardo dejó dos problemas abiertos: cómo determinar simultáneamente los precios y la tasa de ganancia cuando las composiciones de capital difieren, y cómo construir una unidad invariable de medida. En 1960, **Piero Sraffa** resuelve ambos problemas de forma exacta en *Producción de mercancías por medio de mercancías* (Sraffa, 1960; Bolaños, 2012).

Sraffa reformula la norma clásica de distribución: en lugar de reducir el salario a una canasta fija de subsistencia adelantada como el petróleo de las máquinas, reconoce que los trabajadores participan en el reparto del excedente social. Así, tanto el salario como la tasa de ganancia se convierten en verdaderas variables distributivas que expresan el conflicto de clases sobre la renta nacional. A partir de esta formulación matricial simultánea, Sraffa demuestra la existencia de precios positivos únicos, clasifica los bienes en básicos y no básicos, y construye la mercancía compuesta patrón como unidad invariable de medida.

## Teoría Provisional y Teoría Definitiva de Sraffa

### Forma Intermedia Ricardo-Sraffa (Teoría Provisional)

Inicialmente, Sraffa divide el salario en dos partes: una subsistencia física adelantada —incluida en `$\mathbf{B}$`,  y una participación variable `$w^E$` pagada *post-factum* desde el excedente:

$$
\begin{align*}
\mathbf{B}\mathbf{p}(1 + r) + \mathbf{l}w^E &= \mathbf{p} \\tag{ec33-1}
\end{align*}
$$

Si `$w^E = 0$`, todo el excedente va a los capitalistas y el sistema (1) coincide con la forma ricardiana pura `$\mathbf{B}\mathbf{p}(1+r)=\mathbf{p}$`. Sin embargo, esta partición es arbitraria porque los hábitos históricos redefinen continuamente lo que se considera "subsistencia normal".

### Forma Sraffiana Pura (Teoría Definitiva)

Para evitar esa arbitrariedad, Sraffa trata **todo el salario como variable** `($w^E$)` pagado al final del período de producción. Formalmente, la matriz sociotécnica `$\mathbf{B}$` se reemplaza por la matriz técnica `$\mathbf{A}$` y se toma como numerario el **ingreso neto o renta nacional** `$\mathbf{y}(\mathbf{I}-\mathbf{A})\mathbf{p} = 1$`:

$$
\begin{align*}
\mathbf{A}\mathbf{p}(1 + r) + \mathbf{l}w^E &= \mathbf{p} \\
\mathbf{y}(\mathbf{I} - \mathbf{A})\mathbf{p} &= 1 \\tag{ec33-2}
\end{align*}
$$

El sistema (2) tiene `$n+1$` ecuaciones y `$n+2$` incógnitas,`$n$` precios, `$r$` y `$w^E$`, conservando **un grado de libertad**: al fijar exógenamente `$w^E$` (por ejemplo, mediante negociación sindical) o `$r$` (por ejemplo, mediante la tasa de interés monetaria), quedan determinados simultáneamente los precios relativos y la otra variable distributiva:

$$
\begin{align*}
\mathbf{p} = w^E [\mathbf{I} - (1 + r)\mathbf{A}]^{-1} \mathbf{l} \\tag{ec33-3}
\end{align*}
$$

## Bienes No Básicos y Matrices Descomponibles

Si la economía produce bienes básicos (trigo y hierro) y un bien no básico de lujo (diamantes, Ejemplo 10 de Sraffa-Bolaños), la matriz técnica `$\mathbf{A}$` es **descomponible** (triangular por bloques) porque los diamantes no entran como insumo en el trigo ni en el hierro:

$$
\begin{align*}
\mathbf{A} =
\begin{bmatrix}
\frac{64}{575} & \frac{6}{575} & 0 \\
\frac{12}{5} & \frac{3}{10} & 0 \\
\frac{17}{25} & \frac{2}{25} & 0
\end{bmatrix},
\qquad
\mathbf{l} =
\begin{bmatrix}
\frac{24}{575} \\
\frac{2}{5} \\
\frac{12}{25}
\end{bmatrix} \\tag{ec33-4}
\end{align*}
$$

Las dos primeras ecuaciones conforman un **subsistema autónomo e indescomponible** que determina simultáneamente `$p_{21}$` y `$r$` —si `$w_{l1}^E = 15$`, resulta `$p_{21} = 15.66$` y `$r = 36\%$`, . La tercera ecuación calcula el precio del bien no básico `$p_{31}$` de forma puramente pasiva `($p_{31} = 9.83$)` sin influir jamás sobre `$r$` ni sobre los precios básicos (Abraham-Frois & Berrebi, 1976; Bolaños, 2012).

> **Intuición económica:** Un impuesto o una innovación tecnológica en la industria de diamantes solo cambia el precio de los diamantes; en cambio, una mejora técnica en el trigo o el hierro altera toda la estructura de precios y la tasa de ganancia de la economía.

## La Frontera Salario-Beneficio `($w^E - r$)`

Para un sistema bisectorial con numerario bien 1, resolviendo (2) obtenemos la relación implícita entre `$w_{l1}^E$` y `$r$`:

$$
\begin{align*}
l_1 w_{l1}^E + \gamma w_{l1}^E (1 + r) + a_{22}(1 + r) &= 1, \qquad \gamma = a_{12} l_2 - a_{22} l_1 \\tag{ec33-5}
\end{align*}
$$

De (5) se derivan los extremos de la frontera: la tasa máxima de ganancia `$R = (1-a_{22})/a_{22}$`, cuando `$w_{l1}^E = 0$`,  y el salario máximo `$\hat{W}_{l1} = (1-a_{22})/(l_1+\gamma)$`,cuando `$r = 0$`, . Además, la primera derivada es estrictamente negativa `($dw_{l1}^E / dr < 0$)` y la segunda derivada tiene el signo de `$\gamma$`, lo que determina la concavidad o convexidad de la curva.

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-frontera-composiciones-light.svg" alt="Frontera salario-beneficio según el signo de gamma y límite de subsistencia del Ejemplo 11." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-frontera-composiciones-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: curvatura de la frontera w−r según γ (izquierda) y cota de subsistencia w_min = 13.23 que limita la tasa efectiva en r* = 55.5% (derecha).</figcaption>
</figure>

## Construcción Matricial de la Mercancía Compuesta Patrón (MCP)

Para eliminar el "efecto precio" que distorsiona la frontera `$w^E - r$` y resolver el enigma ricardiano de la **unidad invariable de medida**, Sraffa demuestra que todo sistema con excedente posee una canasta compuesta homotética: la **Mercancía Compuesta Patrón (MCP)** (Sraffa, 1960; Bolaños, 2012).

### Procedimiento de Autovalores y Autovectores

Buscamos un vector fila de multiplicadores sectoriales `$\mathbf{k} = [k_1, k_2, \dots, k_n] > \mathbf{0}$` tal que las producciones reescaladas `$\mathbf{k}$` y los medios de producción totales `$\mathbf{k}\mathbf{A}$` guarden exactamente la misma proporción física en todos los sectores. Esta condición equivale a resolver el problema de **vector propio a izquierda** asociado al valor propio dominante `$\alpha^*$` de la matriz `$\mathbf{A}$`:

$$
\begin{align*}
\mathbf{k}\mathbf{A} &= \alpha^* \mathbf{k} \iff \mathbf{k}(\alpha^* \mathbf{I} - \mathbf{A}) = \mathbf{0} \\tag{ec33-6}
\end{align*}
$$

Una vez hallado `$\alpha^* < 1$` (garantizado por Perron-Frobenius) y el vector propio `$\mathbf{k}$`, normalizado con la condición de trabajo total unitario `$\mathbf{k}\mathbf{l} = 1$` o manteniendo la jornada social, obtenemos la **razón patrón** `$R$`:

$$
\begin{align*}
R = \frac{1 - \alpha^*}{\alpha^*} \\tag{ec33-7}
\end{align*}
$$

### Aplicación Numérica Completa (Ejemplo 12 de Sraffa-Bolaños)

Para la matriz técnica básica de (4),`$\mathbf{A}_{2\times 2}$` del Ejemplo 9—:

$$
\begin{align*}
\mathbf{A} =
\begin{bmatrix}
\frac{64}{575} & \frac{6}{575} \\
\frac{12}{5} & \frac{3}{10}
\end{bmatrix}
\implies \det(\alpha \mathbf{I} - \mathbf{A}) = \left(\alpha - \frac{64}{575}\right)\left(\alpha - \frac{3}{10}\right) - \frac{72}{2875} = 0 \\tag{ec33-8}
\end{align*}
$$

El valor propio dominante es `$\alpha^* = 0.3899$`, lo que arroja la razón patrón `$R = (1 - 0.3899)/0.3899 = 1.565$`. Sustituyendo `$\alpha^*$` en `$\mathbf{k}\mathbf{A} = \alpha^*\mathbf{k}$`, se obtiene `$k_2 = 0.11609 k_1$` —proporción trigo/hierro igual a `$8.614$`, . Con trabajo total igual a `$32$`, la MCP resulta `$[362.93 \text{ trigo}, \; 42.129 \text{ hierro}]$`, sus insumos son `$[141.5053 \text{ trigo}, \; 16.4258 \text{ hierro}]$` y su **Producto Neto Patrón (PNP)** es `$[221.4247 \text{ trigo}, \; 25.7032 \text{ hierro}]$`.

<figure class="eco-figure">
  <img src="/assets/figures/clasica/m2-linealizacion-mcp-light.svg" alt="Recta patrón r = R(1 - omega) e invarianza del valor de la Mercancía Compuesta Patrón." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/clasica/m2-linealizacion-mcp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: linealización exacta r = R(1 − ω) al usar el Producto Neto Patrón como numerario (izquierda) e invarianza de P_MCP frente a variaciones en r (derecha).</figcaption>
</figure>

### La Relación Lineal Exacta `$r = R(1 - \omega)$`

Si normalizamos el sistema de precios usando el PNP como numerario `($\mathbf{k}(\mathbf{I}-\mathbf{A})\mathbf{p} = 1$)` y denotamos por `$\omega = w^E L$` la fracción del PNP destinada a salarios, la tasa de ganancia del sistema concreto obedece la célebre ecuación lineal sraffiana:

$$
\begin{align*}
r = \frac{\mathbf{k}(\mathbf{I} - \mathbf{A})\mathbf{p}}{\mathbf{k}\mathbf{A}\mathbf{p}}(1 - \omega) = \frac{1 - \alpha^*}{\alpha^*}(1 - \omega) = R(1 - \omega) \\tag{ec33-9}
\end{align*}
$$

> **Error común:** Pensar que la Mercancía Patrón elimina la interdependencia de los precios en el mundo real. Como advierte el propio Sraffa, el sistema patrón es una construcción analítica auxiliar: no cambia la economía real, sino que proporciona un lente libre de distorsiones de numerario para observar el conflicto distributivo puro entre `$\omega$` y `$r$` (sraffa1966).

### Cálculo de Precios de Producción y MCP en Python (`numpy`)

```python
import numpy as np

# Matriz técnica básica A (Ejemplo 10-12 de Sraffa-Bolaños) y trabajo directo l
A = np.array([[64/575, 6/575],
              [12/5,   3/10]])
l = np.array([[24/575],
              [2/5]])

# 1. Mercancía Compuesta Patrón: vector propio a izquierda k*A = alpha*k
vals, vecs_left = np.linalg.eig(A.T)
idx = np.argmax(np.real(vals))
alpha = np.real(vals[idx])
R = (1.0 - alpha) / alpha
k = np.real(vecs_left[:, idx])
k = k / (k @ l)  # Normalización kl = 1

print(f"Alpha* = {alpha:.4f}, Razón Patrón R = {R*100:.2f}%")
print("Multiplicadores MCP k:", np.round(k, 4))

# 2. Precios sraffianos para r = 0.36 y w^E = 15 (numerario bien 1)
r, wE = 0.36, 15.0
p = np.linalg.solve(np.eye(2) - (1 + r) * A, wE * l)
print("Vector de precios p:", np.round(p.flatten(), 4))
```

### Simulador Interactivo: Frontera Salario–Beneficio y Mercancía Patrón

Ajusta la participación salarial $\omega$ en el Producto Neto Patrón y los coeficientes técnicos $a_{12}, a_{22}$ para observar la curvatura de $w(r)$, la recta patrón $r = R(1 - \omega)$ y la invarianza de $P_{\text{MCP}}$:

<eco-lab model="sraffa-mcp-frontera" layout="3"></eco-lab>

## Mini-glosario

- **Forma sraffiana pura:** Sistema `$\mathbf{A}\mathbf{p}(1+r)+\mathbf{l}w^E = \mathbf{p}$` donde todo el salario es variable y se paga *post-factum* desde el excedente.
- **Matriz descomponible:** Matriz técnica en la que existe al menos un subconjunto de bienes (no básicos) que no entran como insumos en la producción de los bienes básicos.
- **Mercancía Compuesta Patrón (MCP):** Canasta de bienes básicos construida mediante el vector propio a izquierda de `$\mathbf{A}$` cuyo valor es invariante ante cambios en `$r$` o `$w^E$`.
- **Razón patrón `($R$)`:** Tasa física máxima de excedente del sistema patrón `($R = (1-\alpha^*)/\alpha^*$)`, independiente de los precios.

> **Siguiente paso:** Hasta aquí hemos explicado los precios de equilibrio de largo plazo. En la **Clase 7** abandonaremos el reposo del equilibrio para estudiar los **precios de mercado**, la metáfora de la **gravitación** de Cantillon y Smith y su demostración matemática en el **modelo de Boggio**.
